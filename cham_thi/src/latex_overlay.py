# -*- coding: utf-8 -*-
"""
latex_overlay.py
----------------
Module tạo và biên dịch bài thi học sinh bằng LaTeX Overlay (XeLaTeX + TikZ + tcolorbox)
kết hợp siêu tốc độ xử lý trang của PyMuPDF.

Mô hình kiềng 3 chân:
1. Gemini API: Chấm điểm, nhận diện chữ viết tay, đề xuất lời phê sư phạm.
2. PyMuPDF: Cắt trang scan, xuất ảnh nền HD, gộp file tổng hợp cả lớp.
3. LaTeX (XeLaTeX): Dập điểm, huy hiệu toán học vector lề phải, hộp tcolorbox sư phạm đáy trang.
"""

import os
import re
import shutil
import subprocess
import pymupdf
from src.pdf_processor import check_mcq_answer_match


def escape_latex(text: str) -> str:
    """Thoát các ký tự đặc biệt trong LaTeX nhưng giữ nguyên công thức toán kẹp giữa $...$."""
    if not text:
        return ""
    
    # Chuẩn hóa các ký hiệu toán Unicode mà font viết tay (Patrick Hand) không hỗ trợ
    text = text.replace("∈", "thuộc ").replace("∉", "không thuộc ")
    text = text.replace("ℕ*", "N*").replace("ℕ", "N")
    text = text.replace("ℤ", "Z").replace("ℚ", "Q").replace("ℝ", "R")
    
    parts = re.split(r'(\$[^\$]*\$)', text)
    escaped_parts = []
    
    for p in parts:
        if p.startswith("$") and p.endswith("$") and len(p) >= 2:
            escaped_parts.append(p)
        else:
            s = p
            s = s.replace('\\', r'\textbackslash{}')
            s = s.replace('&', r'\&')
            s = s.replace('%', r'\%')
            s = s.replace('#', r'\#')
            s = s.replace('_', r'\_')
            s = s.replace('{', r'\{')
            s = s.replace('}', r'\}')
            s = s.replace('~', r'\textasciitilde{}')
            s = s.replace('^', r'\textasciicircum{}')
            s = s.replace(r'\textbackslash{}', r'\textbackslash ')
            escaped_parts.append(s)
            
    return "".join(escaped_parts)


class LaTeXOverlayEngine:
    def __init__(self):
        self.xelatex_bin = shutil.which("xelatex")
        self.pdflatex_bin = shutil.which("pdflatex")

    def is_available(self) -> bool:
        """Kiểm tra xem hệ thống đã cài đặt XeLaTeX hoặc pdfLaTeX chưa."""
        return bool(self.xelatex_bin or self.pdflatex_bin)

    def _refine_badge_position_cv(
        self,
        img_path: str,
        x_pos: float,
        y_pos: float,
        badge_w: float,
        badge_h: float,
        c_xmin: float,
        c_xmax: float,
        c_ymin: float,
        c_ymax: float
    ) -> tuple:
        """
        Dùng Computer Vision (OpenCV) kiểm tra mật độ nét mực viết tay / in tại vị trí dập tem.
        Nếu phát hiện đè lên nét mực (> 2.5% pixel tối), tự động trượt hộp xuống (hoặc sang bên)
        để tìm khoảng giấy trắng sạch nhất tuyệt đối không chạm chữ học sinh.
        """
        if not img_path or not os.path.exists(img_path):
            return x_pos, y_pos
        try:
            import cv2
            import numpy as np

            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                return x_pos, y_pos

            h, w = img.shape
            def to_px(x_cm, y_cm):
                return int((x_cm / 21.0) * w), int((y_cm / 29.7) * h)

            def get_ink_density(curr_x, curr_y):
                x0, y0 = to_px(curr_x - badge_w, curr_y - badge_h / 2.0)
                x1, y1 = to_px(curr_x, curr_y + badge_h / 2.0)
                x0, y0 = max(0, x0), max(0, y0)
                x1, y1 = min(w, x1), min(h, y1)
                patch = img[y0:y1, x0:x1]
                if patch.size == 0:
                    return 1.0
                return float(np.sum(patch < 185)) / patch.size

            initial_ink = get_ink_density(x_pos, y_pos)
            if initial_ink <= 0.025:
                return x_pos, y_pos

            best_x, best_y = x_pos, y_pos
            best_ink = initial_ink

            # 1. Thử trượt xuống dưới (vùng trắng đáy câu / đáy trang)
            max_down = c_ymax - badge_h / 2.0
            if max_down > y_pos:
                step_val = 0.25
                for cand_y in np.arange(y_pos + step_val, max_down + 0.05, step_val):
                    dens = get_ink_density(x_pos, cand_y)
                    if dens < best_ink:
                        best_ink = dens
                        best_y = cand_y
                        if best_ink <= 0.01:
                            return x_pos, best_y

            # 2. Nếu trượt xuống vẫn chưa sạch, thử trượt lên trên (nếu còn khoảng trống phía trên)
            min_up = c_ymin + badge_h / 2.0
            if min_up < y_pos:
                step_val = 0.25
                for cand_y in np.arange(y_pos - step_val, min_up - 0.05, -step_val):
                    dens = get_ink_density(x_pos, cand_y)
                    if dens < best_ink:
                        best_ink = dens
                        best_y = cand_y
                        if best_ink <= 0.01:
                            return x_pos, best_y

            return best_x, best_y
        except Exception:
            return x_pos, y_pos

    def generate_student_tex(
        self,
        name: str,
        ma_de: str,
        score: float,
        comment: str,
        mcq_student: dict,
        mcq_rubric: dict,
        essay_data: dict,
        front_bg_path: str,
        back_bg_path: str,
        out_tex_path: str,
        mcq_positions: dict = None,
        layout_cfg: dict = None
    ) -> str:
        tex_dir = os.path.dirname(out_tex_path)
        try:
            front_bg_clean = os.path.relpath(front_bg_path, tex_dir).replace("\\", "/")
        except Exception:
            front_bg_clean = front_bg_path.replace("\\", "/")
        try:
            back_bg_clean = os.path.relpath(back_bg_path, tex_dir).replace("\\", "/")
        except Exception:
            back_bg_clean = back_bg_path.replace("\\", "/")

        score_val = float(score)
        score_str = f"{score_val:.2f}".rstrip('0').rstrip('.') if '.' in f"{score_val:.2f}" else str(int(score_val))

        # Tọa độ ô điểm số và nhận xét trang 1
        # Cấu trúc mới (Tuần 06 trở đi): Đã bỏ khung họ tên ở đầu, bảng Điểm / Nhận xét được đẩy lên trên cùng
        # Tọa độ: y từ 2.07cm đến 4.02cm. Tâm ô điểm: x = 2.45cm, y = 3.05cm.
        # Ô nhận xét: x = 4.40cm, y = 2.20cm, rộng 15.60cm.
        # Cấu trúc cũ (Tuần 01-05): Có khung họ tên ở trên, bảng Điểm / Nhận xét nằm ở y từ 4.25cm đến 6.05cm.
        is_ren_luyen = (
            str(ma_de).startswith(("RL_", "CB_")) or 
            any(k.lower().startswith(("bài_1", "bài_2", "bai_1", "bai_2")) for k in essay_data.keys())
        )
        is_shortans = bool(mcq_positions and mcq_positions.get("type") in ["shortans", "table"])
        is_table = bool(mcq_positions and mcq_positions.get("type") == "table")
        is_new_layout = is_shortans or is_ren_luyen
        if layout_cfg and "score_box" in layout_cfg and layout_cfg["score_box"].get("rect"):
            s_rect = layout_cfg["score_box"]["rect"]
            if s_rect[1] < 80.0:
                is_new_layout = True
        elif mcq_positions:
            for qk in ["1", 1]:
                if qk in mcq_positions and isinstance(mcq_positions[qk], dict):
                    if mcq_positions[qk].get("y0", 999.0) < 6.0:
                        is_new_layout = True
                    break

        if is_table:
            max_tbl_y = max((v.get("y1", 0.0) for k, v in mcq_positions.items() if isinstance(v, dict)), default=0.0)
            if max_tbl_y > 6.5:
                # Phiếu bảng 6 cột x 4 dòng (Đề thi thử 02 trở đi)
                score_x = 18.00
                score_y = 1.15
                comment_x = 1.50
                comment_y = 28.45
                comment_w = 18.00
            else:
                score_x = 18.50
                score_y = 1.15
                comment_x = 1.50
                comment_y = 1.82
                comment_w = 14.50
        elif is_new_layout:
            score_x = 2.85
            score_y = 3.70
            comment_x = 4.80
            comment_y = 2.95
            comment_w = 15.00
        else:
            score_x = 2.45
            score_y = 5.15
            comment_x = 4.40
            comment_y = 4.50
            comment_w = 15.50

        mcq_nodes = []
        if is_shortans and mcq_rubric and not is_ren_luyen:
            all_q_keys = sorted([k for k in mcq_positions.keys() if k != "type"], key=lambda x: int(x) if x.isdigit() else 999)
            for q_str in all_q_keys:
                b_pos = mcq_positions.get(q_str, {})
                st_ans = str(mcq_student.get(q_str) or "").strip()
                rb_raw = mcq_rubric.get(q_str)
                if rb_raw is None:
                    continue
                if isinstance(rb_raw, (list, tuple, set)):
                    rb_ans = list(rb_raw)
                    rb_disp = str(rb_raw[0]).strip()
                else:
                    rb_ans = str(rb_raw or "").strip()
                    if "|" in rb_ans:
                        rb_disp = rb_ans.split("|")[0].strip()
                    else:
                        rb_disp = rb_ans
                x0, y0 = b_pos.get("x0", 0.0), b_pos.get("y0", 0.0)
                x1, y1 = b_pos.get("x1", 0.0), b_pos.get("y1", 0.0)
                if not (x1 > 0 and y1 > 0):
                    continue

                is_correct = check_mcq_answer_match(st_ans, rb_ans)
                if is_table:
                    if is_correct:
                        mcq_nodes.append(
                            f"  \\node[anchor=north east, inner sep=0pt] at ([xshift={x1 - 0.05:.2f}cm, yshift=-{y0 + 0.04:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{7.5}}{{8.5}}\\selectfont\\bfseries\\color{{green!60!black}}(Đ)}};"
                        )
                    else:
                        raw_ds = rb_disp.strip()
                        if "|" in raw_ds:
                            raw_ds = raw_ds.split("|")[0].strip()
                        raw_ds = raw_ds.replace("$", "").strip()
                        has_complex_math = any(m in raw_ds for m in ['\\sqrt', '\\frac', '\\dfrac', '\\pm', '\\cdot', '\\times', '\\pi', '\\alpha', '\\beta', '\\approx', '\\le', '\\ge', '\\ne', '_'])
                        if has_complex_math:
                            clean_rb = f"${raw_ds}$"
                        else:
                            clean_rb = re.sub(r'\\text\{([^}]+)\}', r'\1', raw_ds)
                            clean_rb = re.sub(r'\^\{?\\circ\}?', '°', clean_rb)
                            clean_rb = re.sub(r'\\circ', '°', clean_rb)
                            clean_rb = clean_rb.replace("%", "\\%").replace("_", "\\_").strip()
                            clean_rb = clean_rb.replace("^2", "²").replace("^3", "³")
                            clean_rb = clean_rb.replace("^", "\\textasciicircum{}")
                            if clean_rb == "<":
                                clean_rb = "$<$"
                            elif clean_rb == ">":
                                clean_rb = "$>$"
                        mcq_nodes.append(
                            f"  \\node[anchor=north east, inner sep=0pt] at ([xshift={x1 - 0.05:.2f}cm, yshift=-{y0 + 0.04:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{7.5}}{{8.5}}\\selectfont\\bfseries\\color{{red!75!black}}(S)}};"
                        )
                        mcq_nodes.append(
                            f"  \\node[anchor=south, inner sep=0pt] at ([xshift={(x0 + x1)/2.0:.2f}cm, yshift=-{y1 - 0.02:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{6.5}}{{7.5}}\\selectfont\\bfseries\\color{{red!85!black}}[{clean_rb}]}};"
                        )
                elif is_correct:
                    # Học sinh làm ĐÚNG -> Dập tem (Đ) xanh lá
                    if x0 < 10.0:
                        mcq_nodes.append(
                            f"  \\node[anchor=west, inner sep=0pt] at ([xshift={x1 + 0.15:.2f}cm, yshift=-{(y0 + y1)/2.0:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{9}}{{10}}\\selectfont\\bfseries\\color{{green!60!black}}(Đ)}};"
                        )
                    else:
                        mcq_nodes.append(
                            f"  \\node[anchor=south east, inner sep=0pt] at ([xshift={x1:.2f}cm, yshift=-{y0 - 0.05:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{8.5}}{{9.5}}\\selectfont\\bfseries\\color{{green!60!black}}(Đ)}};"
                        )
                else:
                    # Học sinh làm SAI hoặc BỎ TRỐNG -> Dập tem (S) đỏ kèm đáp số đúng chuẩn
                    raw_ds = rb_disp.strip()
                    if "|" in raw_ds:
                        raw_ds = raw_ds.split("|")[0].strip()
                    raw_ds = raw_ds.replace("$", "").strip()
                    has_complex_math = any(m in raw_ds for m in ['\\sqrt', '\\frac', '\\dfrac', '\\pm', '\\cdot', '\\times', '\\pi', '\\alpha', '\\beta', '\\approx', '\\le', '\\ge', '\\ne', '_'])
                    if has_complex_math:
                        clean_rb = f"${raw_ds}$"
                    else:
                        clean_rb = re.sub(r'\\text\{([^}]+)\}', r'\1', raw_ds)
                        clean_rb = re.sub(r'\^\{?\\circ\}?', '°', clean_rb)
                        clean_rb = re.sub(r'\\circ', '°', clean_rb)
                        clean_rb = clean_rb.replace("%", "\\%").replace("_", "\\_").strip()
                        clean_rb = clean_rb.replace("^2", "²").replace("^3", "³")
                        clean_rb = clean_rb.replace("^", "\\textasciicircum{}")
                        if clean_rb == "<":
                            clean_rb = "$<$"
                        elif clean_rb == ">":
                            clean_rb = "$>$"
                    if x0 < 10.0:
                        mcq_nodes.append(
                            f"  \\node[anchor=west, inner sep=0pt] at ([xshift={x1 + 0.15:.2f}cm, yshift=-{(y0 + y1)/2.0:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{8.5}}{{9.5}}\\selectfont\\bfseries\\color{{red!75!black}}(S) [ĐS: {clean_rb}]}};"
                        )
                    else:
                        # 1. Dập tem (S) màu đỏ ở góc trên phải như (Đ)
                        mcq_nodes.append(
                            f"  \\node[anchor=south east, inner sep=0pt] at ([xshift={x1:.2f}cm, yshift=-{y0 - 0.05:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{8.5}}{{9.5}}\\selectfont\\bfseries\\color{{red!75!black}}(S)}};"
                        )
                        # 2. Dập đáp số chuẩn [ĐS: ...] ở khoảng trống lề trước 'KQ:', căn giữa theo dòng câu hỏi
                        mcq_nodes.append(
                            f"  \\node[anchor=east, inner sep=0pt] at ([xshift={x0 - 1.60:.2f}cm, yshift=-{(y0 + y1)/2.0:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{7.5}}{{8.5}}\\selectfont\\bfseries\\color{{red!80!black}}[ĐS: {clean_rb}]}};"
                        )
        elif mcq_positions and mcq_rubric:
            for q_idx in range(1, 6):
                q_str = str(q_idx)
                st_ans = str(mcq_student.get(q_str) or "").strip().upper()
                rb_ans = str(mcq_rubric.get(q_str) or "").strip().upper()
                q_pos_map = mcq_positions.get(q_str, {})

                if st_ans and rb_ans:
                    if st_ans == rb_ans:
                        # Học sinh làm ĐÚNG -> Tích (Đ) xanh lá ngay trên chỗ khoanh của học sinh
                        if st_ans in q_pos_map:
                            x_st, y_st = q_pos_map[st_ans]
                            mcq_nodes.append(
                                f"  \\node[anchor=south west, inner sep=0pt] at ([xshift={x_st + 0.25:.2f}cm, yshift=-{y_st - 0.25:.2f}cm]current page.north west) "
                                f"{{\\fontsize{{9}}{{10}}\\selectfont\\bfseries\\color{{green!60!black}}(Đ)}};"
                            )
                    else:
                        # Học sinh làm SAI
                        # 1. Tích (S) đỏ ngay trên chỗ học sinh khoanh sai
                        if st_ans in q_pos_map:
                            x_st, y_st = q_pos_map[st_ans]
                            mcq_nodes.append(
                                f"  \\node[anchor=south west, inner sep=0pt] at ([xshift={x_st + 0.25:.2f}cm, yshift=-{y_st - 0.25:.2f}cm]current page.north west) "
                                f"{{\\fontsize{{9}}{{10}}\\selectfont\\bfseries\\color{{red!75!black}}(S)}};"
                            )
                        # 2. Khoanh tròn đỏ đáp án đúng và ghi (Đúng)
                        if rb_ans in q_pos_map:
                            x_rb, y_rb = q_pos_map[rb_ans]
                            mcq_nodes.append(
                                f"  \\node[draw=red!75!black, circle, line width=0.9pt, inner sep=2.5pt] at ([xshift={x_rb:.2f}cm, yshift=-{y_rb:.2f}cm]current page.north west) {{}};"
                            )
                            mcq_nodes.append(
                                f"  \\node[anchor=south west, inner sep=0pt] at ([xshift={x_rb + 0.25:.2f}cm, yshift=-{y_rb - 0.25:.2f}cm]current page.north west) "
                                f"{{\\fontsize{{7.5}}{{9}}\\selectfont\\bfseries\\color{{red!75!black}}(Đúng)}};"
                            )
                elif rb_ans and not st_ans:
                    # Học sinh bỏ trống -> Khoanh đỏ đáp án đúng
                    if rb_ans in q_pos_map:
                        x_rb, y_rb = q_pos_map[rb_ans]
                        mcq_nodes.append(
                            f"  \\node[draw=red!75!black, circle, line width=0.9pt, inner sep=2.5pt] at ([xshift={x_rb:.2f}cm, yshift=-{y_rb:.2f}cm]current page.north west) {{}};"
                        )
                        mcq_nodes.append(
                            f"  \\node[anchor=south west, inner sep=0pt] at ([xshift={x_rb + 0.25:.2f}cm, yshift=-{y_rb - 0.25:.2f}cm]current page.north west) "
                            f"{{\\fontsize{{7.5}}{{9}}\\selectfont\\bfseries\\color{{red!75!black}}(Đúng)}};"
                        )
        else:
            mcq_cols_x = [6.0, 8.9, 11.8, 14.7, 17.6]
            for q_idx in range(1, 6):
                q_str = str(q_idx)
                st_ans = str(mcq_student.get(q_str) or "").strip().upper()
                rb_ans = str(mcq_rubric.get(q_str) or "").strip().upper()
                x_pos = mcq_cols_x[q_idx - 1]
                if st_ans and rb_ans:
                    if st_ans == rb_ans:
                        mcq_nodes.append(
                            f"  \\node[anchor=center] at ([xshift={x_pos:.1f}cm, yshift=-6.7cm]current page.north west) "
                            f"{{\\scriptsize\\color{{green!60!black}}\\bfseries (Đ)}};"
                        )
                    else:
                        mcq_nodes.append(
                            f"  \\node[anchor=center] at ([xshift={x_pos:.1f}cm, yshift=-6.7cm]current page.north west) "
                            f"{{\\scriptsize\\color{{red!75!black}}\\bfseries (S)}};"
                        )

        page1_badges = []
        page2_badges = []
        placed_badges = {1: [], 2: []}

        # -------------------------------------------------------------
        # PASS 1: PHÂN TÍCH TOÀN CỤC CÁC VÙNG CÂU HỎI (QUESTION SLOTS)
        # Giúp nhận diện chính xác toàn bộ khoảng trống khả dụng ở đáy/phải
        # mà không bị co cụm theo nét chữ học sinh
        # -------------------------------------------------------------
        q_meta = {}
        for q_key, q_info in essay_data.items():
            q_page = int(q_info.get("trang", 1) or 1)
            if q_page not in (1, 2):
                q_page = 1

            bl_raw = q_info.get("box_bai_lam")
            vt_raw = q_info.get("box_vung_trong") or q_info.get("box")

            bl_x0 = bl_x1 = bl_y0 = bl_y1 = None
            if isinstance(bl_raw, (list, tuple)) and len(bl_raw) == 4:
                bl_y0 = max(0.0, min(29.7, (float(bl_raw[0]) / 1000.0) * 29.7))
                bl_x0 = max(0.0, min(21.0, (float(bl_raw[1]) / 1000.0) * 21.0))
                bl_y1 = max(0.0, min(29.7, (float(bl_raw[2]) / 1000.0) * 29.7))
                bl_x1 = max(0.0, min(21.0, (float(bl_raw[3]) / 1000.0) * 21.0))
                if bl_y0 > bl_y1:
                    bl_y0, bl_y1 = bl_y1, bl_y0
                if bl_x0 > bl_x1:
                    bl_x0, bl_x1 = bl_x1, bl_x0

            vt_x0 = vt_x1 = vt_y0 = vt_y1 = None
            if isinstance(vt_raw, (list, tuple)) and len(vt_raw) == 4:
                vt_y0 = max(0.0, min(29.7, (float(vt_raw[0]) / 1000.0) * 29.7))
                vt_x0 = max(0.0, min(21.0, (float(vt_raw[1]) / 1000.0) * 21.0))
                vt_y1 = max(0.0, min(29.7, (float(vt_raw[2]) / 1000.0) * 29.7))
                vt_x1 = max(0.0, min(21.0, (float(vt_raw[3]) / 1000.0) * 21.0))
                if vt_y0 > vt_y1:
                    vt_y0, vt_y1 = vt_y1, vt_y0
                if vt_x0 > vt_x1:
                    vt_x0, vt_x1 = vt_x1, vt_x0

            all_x_max = [x for x in [bl_x1, vt_x1] if x is not None]
            all_x_min = [x for x in [bl_x0, vt_x0] if x is not None]

            is_left_col = False
            is_right_col = False
            q_lower = q_key.lower()
            is_full_width_named = any(k in q_lower for k in [
                'câu_3', 'câu_4', 'câu_5', 'câu_6',
                'câu_13', 'câu_14', 'câu_15', 'câu_16',
                'cau_3', 'cau_4', 'cau_5', 'cau_6',
                'cau_13', 'cau_14', 'cau_15', 'cau_16',
                'thuc_te', 'hinh'
            ])
            is_named_left = any(q_lower.endswith(s) for s in ['_a', '_c', '_e', '_g', '_i', 'a', 'c', 'e', 'g', 'i'])
            is_named_right = any(q_lower.endswith(s) for s in ['_b', '_d', '_f', '_h', '_j', 'b', 'd', 'f', 'h', 'j'])

            if is_full_width_named:
                is_left_col = False
                is_right_col = False
            elif is_ren_luyen:
                if is_named_left:
                    is_left_col = True
                elif is_named_right:
                    is_right_col = True
                elif all_x_max and max(all_x_max) <= 11.2:
                    is_left_col = True
                elif all_x_min and min(all_x_min) >= 9.8:
                    is_right_col = True
            elif all_x_max and max(all_x_max) <= 11.2:
                is_left_col = True
            elif all_x_min and min(all_x_min) >= 9.8:
                is_right_col = True
            elif all_x_max or all_x_min:
                is_left_col = False
                is_right_col = False
            else:
                if is_named_left:
                    is_left_col = True
                elif is_named_right:
                    is_right_col = True

            c_xmin, c_xmax = (0.61, 10.50) if is_left_col else ((10.50, 20.39) if is_right_col else (0.61, 20.39))
            col_type = 'left' if is_left_col else ('right' if is_right_col else 'full')

            q_meta[q_key] = {
                "q_page": q_page,
                "col_type": col_type,
                "c_xmin": c_xmin,
                "c_xmax": c_xmax,
                "bl_x0": bl_x0, "bl_x1": bl_x1,
                "bl_y0": bl_y0, "bl_y1": bl_y1,
                "vt_x0": vt_x0, "vt_x1": vt_x1,
                "vt_y0": vt_y0, "vt_y1": vt_y1,
                "q_info": q_info,
                "q_lower": q_lower
            }

        page_bot = 28.8
        for p in (1, 2):
            if is_ren_luyen:
                page_top = 4.0 if p == 1 else 1.8
            else:
                page_top = 15.0 if p == 1 else 2.0

            p_qs = [k for k, v in q_meta.items() if v["q_page"] == p]
            def sort_key(k):
                y = q_meta[k]["bl_y0"]
                return y if y is not None else 999.0

            cols = {
                "left": sorted([k for k in p_qs if q_meta[k]["col_type"] == "left"], key=sort_key),
                "right": sorted([k for k in p_qs if q_meta[k]["col_type"] == "right"], key=sort_key),
                "full": sorted([k for k in p_qs if q_meta[k]["col_type"] == "full"], key=sort_key),
            }

            for col_name in ["left", "right", "full"]:
                c_list = cols[col_name]
                for idx, k in enumerate(c_list):
                    if idx == 0:
                        s_top = page_top
                    else:
                        prev_k = c_list[idx - 1]
                        prev_y1 = q_meta[prev_k]["bl_y1"]
                        s_top = prev_y1 if prev_y1 is not None else page_top

                    if idx < len(c_list) - 1:
                        next_k = c_list[idx + 1]
                        next_y0 = q_meta[next_k]["bl_y0"]
                        s_bot = next_y0 if next_y0 is not None else page_bot
                    else:
                        s_bot = page_bot
                        if col_name in ("left", "right") and cols["full"]:
                            curr_y1 = q_meta[k]["bl_y1"] or s_top
                            full_below = [q_meta[fk]["bl_y0"] for fk in cols["full"] if q_meta[fk]["bl_y0"] and q_meta[fk]["bl_y0"] > curr_y1]
                            if full_below:
                                s_bot = min(full_below)

                    q_meta[k]["slot_top"] = max(page_top, s_top)
                    q_meta[k]["slot_bottom"] = min(page_bot, max(s_bot, q_meta[k]["slot_top"] + 2.0))

        # -------------------------------------------------------------
        # PASS 2: TÍNH TOÁN & DẬP HUY HIỆU VÀO VỊ TRÍ TỐI ƯU
        # -------------------------------------------------------------
        for q_key, m in q_meta.items():
            q_info = m["q_info"]
            q_score = float(q_info.get("diem", 0.0) or 0.0)
            q_note = str(q_info.get("ghi_chu_in_bai") or q_info.get("nhan_xet") or "")
            q_state = q_info.get("trang_thai", "")
            q_page = m["q_page"]

            c_xmin, c_xmax = m["c_xmin"], m["c_xmax"]
            slot_top, slot_bottom = m["slot_top"], m["slot_bottom"]
            bl_x0, bl_x1 = m["bl_x0"], m["bl_x1"]
            bl_y0, bl_y1 = m["bl_y0"], m["bl_y1"]
            vt_x0, vt_x1 = m["vt_x0"], m["vt_x1"]
            vt_y0, vt_y1 = m["vt_y0"], m["vt_y1"]

            c_ymin = max(slot_top, (bl_y0 - 0.2) if bl_y0 is not None else slot_top)
            c_ymax = slot_bottom

            eff_bl_x1 = bl_x1 if bl_x1 is not None else (c_xmin + c_xmax) / 2.0
            eff_bl_y0 = bl_y0 if bl_y0 is not None else c_ymin
            eff_bl_y1 = bl_y1 if bl_y1 is not None else (c_ymin + c_ymax) / 2.0

            w_right = max(0.0, c_xmax - eff_bl_x1)
            h_bottom = max(0.0, c_ymax - eff_bl_y1)

            score_tag = f"+{q_score:g}đ" if q_score > 0 else "0đ"
            is_full_score = (
                q_state == "dung_hoan_toan" or 
                (q_score > 0 and not any(w in q_note.lower() for w in ["sai", "chưa", "thiếu", "nhầm", "lỗi", "chép", "0đ"]))
            )

            curr_bg_path = front_bg_path if q_page == 1 else back_bg_path

            if is_full_score:
                # NẾU ĐÚNG HOÀN TOÀN: Dập số điểm xanh lá nhỏ gọn (+...đ) vào mép phải ô câu hỏi
                badge_w = 1.35
                badge_h = 0.50
                x_pos = c_xmax - 0.15
                target_y = (eff_bl_y0 + eff_bl_y1) / 2.0 if (bl_y0 is not None and bl_y1 is not None) else (c_ymin + c_ymax) / 2.0
                y_pos = min(c_ymax - badge_h / 2.0, max(c_ymin + badge_h / 2.0, target_y))

                # Kiểm tra & tinh chỉnh chống đè nét mực bằng OpenCV
                x_pos, y_pos = self._refine_badge_position_cv(
                    curr_bg_path, x_pos, y_pos, badge_w, badge_h, c_xmin, c_xmax, c_ymin, c_ymax
                )

                badge_tikz = (
                    f"  \\node[draw=green!60!black, fill=white, fill opacity=0.92, text opacity=1.0, "
                    f"rounded corners=2pt, anchor=east, line width=0.5pt, inner sep=2.0pt] \n"
                    f"    at ([xshift={x_pos:.2f}cm, yshift=-{y_pos:.2f}cm]current page.north west) \n"
                    f"    {{\\fontsize{{9.0}}{{11}}\\selectfont\\color{{green!60!black}}\\bfseries {score_tag}}};\n"
                )
            else:
                # NẾU LÀM SAI HOẶC ĐÚNG 1 PHẦN: Hộp lỗi màu đỏ có giải thích
                clean_note = escape_latex(q_note.strip())
                if not clean_note:
                    clean_note = f"Sai bước biến đổi ({score_tag})" if q_score > 0 else "Chưa đúng (0đ)"

                note_len = len(clean_note)
                if w_right >= 2.0:
                    avail_w = min(4.2, max(2.0, w_right - 0.3))
                    x_pos = c_xmax - 0.15
                    est_lines = max(1, int((note_len * 0.18) // avail_w + 1))
                    badge_h = 0.35 + est_lines * 0.35
                    badge_w = avail_w
                    if vt_y0 is not None and vt_y1 is not None:
                        target_y = (vt_y0 + vt_y1) / 2.0
                    elif bl_y0 is not None and bl_y1 is not None:
                        target_y = (eff_bl_y0 + eff_bl_y1) / 2.0
                    else:
                        target_y = (c_ymin + c_ymax) / 2.0
                    y_pos = min(c_ymax - badge_h / 2.0, max(c_ymin + badge_h / 2.0, target_y))
                elif h_bottom >= 1.2:
                    avail_w = min(c_xmax - c_xmin - 0.6, 7.5)
                    x_pos = c_xmax - 0.25
                    est_lines = max(1, int((note_len * 0.18) // avail_w + 1))
                    badge_h = 0.35 + est_lines * 0.35
                    badge_w = avail_w
                    y_pos = min(c_ymax - badge_h / 2.0, max(eff_bl_y1 + badge_h / 2.0 + 0.15, (eff_bl_y1 + c_ymax) / 2.0))
                else:
                    w_vt = (vt_x1 - vt_x0) if (vt_x1 is not None and vt_x0 is not None) else 2.5
                    avail_w = max(1.8, min(4.2, w_vt))
                    badge_w = avail_w
                    target_x = vt_x1 if vt_x1 is not None else c_xmax - 0.15
                    x_pos = min(c_xmax - 0.15, max(c_xmin + avail_w + 0.2, target_x))
                    est_lines = max(1, int((note_len * 0.18) // avail_w + 1))
                    badge_h = 0.35 + est_lines * 0.35
                    target_y = (vt_y0 + vt_y1) / 2.0 if (vt_y0 is not None and vt_y1 is not None) else (c_ymin + c_ymax) / 2.0
                    y_pos = min(c_ymax - badge_h / 2.0, max(c_ymin + badge_h / 2.0, target_y))

                # Kiểm tra & tinh chỉnh chống đè nét mực bằng OpenCV
                x_pos, y_pos = self._refine_badge_position_cv(
                    curr_bg_path, x_pos, y_pos, badge_w, badge_h, c_xmin, c_xmax, c_ymin, c_ymax
                )

                badge_tikz = (
                    f"  \\node[draw=red!80!black, fill=white, fill opacity=0.92, text opacity=1.0, "
                    f"rounded corners=2pt, anchor=east, line width=0.5pt, inner sep=2.0pt, text width={avail_w:.2f}cm, align=left] \n"
                    f"    at ([xshift={x_pos:.2f}cm, yshift=-{y_pos:.2f}cm]current page.north west) \n"
                    f"    {{\\fontsize{{7.5}}{{9.0}}\\selectfont\\color{{red!80!black}}\\bfseries {clean_note}}};\n"
                )

            # 5. CHỐNG VA CHẠM / ĐÈ CHỒNG HUY HIỆU (ANTI-COLLISION SYSTEM):
            placed = placed_badges.setdefault(q_page, [])
            for prev in placed:
                h_overlap = not (x_pos < prev["x_left"] or (x_pos - badge_w) > prev["x_right"])
                if h_overlap:
                    min_dist = (badge_h + prev["badge_h"]) / 2.0 + 0.20
                    if abs(y_pos - prev["y_pos"]) < min_dist:
                        if prev["y_pos"] + min_dist + badge_h / 2.0 <= page_bot:
                            y_pos = prev["y_pos"] + min_dist
                        elif prev["y_pos"] - min_dist - badge_h / 2.0 >= page_top:
                            y_pos = prev["y_pos"] - min_dist

            placed.append({
                "x_right": x_pos,
                "x_left": x_pos - badge_w,
                "y_pos": y_pos,
                "y_top": y_pos - badge_h / 2.0,
                "y_bottom": y_pos + badge_h / 2.0,
                "badge_h": badge_h
            })

            # Cập nhật lại tọa độ y_pos thực tế vào TikZ node
            badge_tikz = re.sub(r'yshift=-[\d\.]+cm', f'yshift=-{y_pos:.2f}cm', badge_tikz)

            if q_page == 1:
                page1_badges.append(badge_tikz)
            else:
                page2_badges.append(badge_tikz)

        # Chuẩn hóa nhận xét trên đầu trang 1
        clean_comment_p1 = comment if comment else ""
        clean_comment_p1 = re.sub(
            r'^(đạt|điểm|tổng\s*điểm)?\s*[\d\.\,]+\s*(/\s*10)?\s*(điểm|đ)?\s*[\.\:\;\-]?\s*',
            '',
            clean_comment_p1.strip(),
            flags=re.IGNORECASE
        ).strip()
        for praise_w in ["xuất sắc", "làm rất tốt", "đáng khen", "khen ngợi", "chúc mừng"]:
            clean_comment_p1 = re.sub(re.escape(praise_w), "", clean_comment_p1, flags=re.IGNORECASE)
        clean_comment_p1 = clean_comment_p1.strip()
        if len(clean_comment_p1) > 220:
            truncated = clean_comment_p1[:215]
            last_space = truncated.rfind(" ")
            if last_space > 150:
                clean_comment_p1 = truncated[:last_space] + "..."
            else:
                clean_comment_p1 = truncated + "..."

        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        font_candidate = os.path.join(repo_root, "assets", "fonts", "PatrickHand-Regular.ttf")
        if os.path.exists(font_candidate):
            font_dir = os.path.dirname(font_candidate).replace("\\", "/") + "/"
            font_setup = f"""\\setmainfont{{PatrickHand-Regular}}[
  Path = {{{font_dir}}},
  Extension = .ttf,
  BoldFont = PatrickHand-Regular,
  BoldFeatures = {{FakeBold=2}}
]"""
        else:
            font_setup = "\\setmainfont{Arial}"

        if is_table:
            score_node_tex = f"""  % 2. Ô điểm số lớn trang 1 (Con dấu đỏ ở góc phải)
  \\node[anchor=center, draw=red!85!black, circle, line width=1.3pt, inner sep=2.5pt] at ([xshift={score_x:.2f}cm, yshift=-{score_y:.2f}cm]current page.north west) {{
    {{\\fontsize{{19}}{{22}}\\selectfont\\bfseries\\color{{red!85!black}} {score_str}}}
  }};

  % 3. Lời nhận xét trên đầu trang 1
  \\node[anchor=north west, text width={comment_w:.2f}cm] at ([xshift={comment_x:.2f}cm, yshift=-{comment_y:.2f}cm]current page.north west) {{
    {{\\fontsize{{7.5}}{{9.5}}\\selectfont\\color{{blue!80!black}}\\bfseries {escape_latex(clean_comment_p1)}}}
  }};"""
        else:
            score_node_tex = f"""  % 2. Ô điểm số lớn trang 1
  \\node[anchor=center] at ([xshift={score_x:.2f}cm, yshift=-{score_y:.2f}cm]current page.north west) {{
    {{\\fontsize{{26}}{{30}}\\selectfont\\bfseries\\color{{red!85!black}} {score_str}}}
  }};

  % 3. Lời nhận xét trên đầu trang 1
  \\node[anchor=north west, text width={comment_w:.2f}cm] at ([xshift={comment_x:.2f}cm, yshift=-{comment_y:.2f}cm]current page.north west) {{
    {{\\fontsize{{9.0}}{{11.5}}\\selectfont\\color{{blue!80!black}}\\bfseries {escape_latex(clean_comment_p1)}}}
  }};"""

        tex_content = f"""\\documentclass[a4paper]{{article}}
\\usepackage[margin=0pt,paperwidth=210mm,paperheight=297mm]{{geometry}}
\\usepackage{{tikz}}
\\usepackage{{graphicx}}
\\usepackage[most]{{tcolorbox}}
\\usepackage{{amsmath,amssymb}}
\\usepackage{{fontspec}}
{font_setup}


\\pagestyle{{empty}}

\\begin{{document}}

% ==================== TRANG 1 ====================
\\begin{{tikzpicture}}[remember picture, overlay]
  % 1. Nền ảnh scan trang 1
  \\node[anchor=center, inner sep=0] at (current page.center) {{
    \\includegraphics[width=\\paperwidth, height=\\paperheight]{{{front_bg_clean}}}
  }};

{score_node_tex}

  % 4. Huy hiệu chấm trắc nghiệm
{chr(10).join(mcq_nodes)}

  % 5. Dập điểm và lời ghi chú tự luận trang 1 (Xanh lá điểm cộng / Bút đỏ chỉ lỗi)
{chr(10).join(page1_badges)}
\\end{{tikzpicture}}

\\newpage

% ==================== TRANG 2 ====================
\\begin{{tikzpicture}}[remember picture, overlay]
  % 1. Nền ảnh scan trang 2
  \\node[anchor=center, inner sep=0] at (current page.center) {{
    \\includegraphics[width=\\paperwidth, height=\\paperheight]{{{back_bg_clean}}}
  }};

  % 2. Dập điểm và lời ghi chú tự luận trang 2 (Xanh lá điểm cộng / Bút đỏ chỉ lỗi)
{chr(10).join(page2_badges)}
\\end{{tikzpicture}}

\\end{{document}}
"""
        with open(out_tex_path, "w", encoding="utf-8") as f:
            f.write(tex_content)

        return out_tex_path

    def compile_tex(self, tex_path: str, out_pdf_path: str) -> bool:
        """Biên dịch file .tex thành file .pdf bằng XeLaTeX."""
        tex_dir = os.path.dirname(tex_path)
        base_name = os.path.splitext(os.path.basename(tex_path))[0]
        compiler = self.xelatex_bin or "xelatex"

        cmd = [
            compiler,
            "-interaction=nonstopmode",
            f"-output-directory={tex_dir}",
            tex_path
        ]

        try:
            # Chạy 2 lượt để TikZ remember picture đồng bộ tọa độ trang chính xác qua file .aux
            for _ in range(2):
                res = subprocess.run(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    encoding="utf-8",
                    errors="replace",
                    timeout=40
                )
            gen_pdf = os.path.join(tex_dir, f"{base_name}.pdf")
            if os.path.exists(gen_pdf):
                # Kiểm tra số trang: Nếu file tex có \newpage (2 trang) mà PDF sinh ra < 2 trang thì coi là lỗi biên dịch
                try:
                    with open(tex_path, "r", encoding="utf-8", errors="ignore") as tf:
                        has_page2 = "\\newpage" in tf.read()
                    if has_page2:
                        p_check = pymupdf.open(gen_pdf)
                        p_cnt = len(p_check)
                        p_check.close()
                        if p_cnt < 2:
                            print(f"[!] Cảnh báo: File {os.path.basename(gen_pdf)} chỉ có {p_cnt}/2 trang do lỗi cú pháp LaTeX.")
                            return False
                except Exception:
                    pass

                if gen_pdf != out_pdf_path:
                    shutil.move(gen_pdf, out_pdf_path)
                
                # Dọn dẹp file rác .aux, .log sau khi compile
                for ext in [".aux", ".log"]:
                    tmp_f = os.path.join(tex_dir, f"{base_name}{ext}")
                    if os.path.exists(tmp_f):
                        try:
                            os.remove(tmp_f)
                        except OSError:
                            pass
                return True
            else:
                return False
        except Exception as e:
            print(f"[!] Lỗi khi biên dịch LaTeX cho {os.path.basename(tex_path)}: {e}")
            return False

    def merge_pdfs(self, pdf_list: list, out_combined_pdf: str) -> bool:
        """Sử dụng PyMuPDF ghép danh sách PDF học sinh thành 1 file tổng hợp duy nhất."""
        if not pdf_list:
            return False
        try:
            combined_doc = pymupdf.open()
            for p in pdf_list:
                if os.path.exists(p):
                    sub_doc = pymupdf.open(p)
                    combined_doc.insert_pdf(sub_doc)
                    sub_doc.close()
            combined_doc.save(out_combined_pdf, garbage=4, deflate=True, clean=True)
            combined_doc.close()
            return True
        except Exception as e:
            print(f"[!] Lỗi khi gộp file PDF bằng PyMuPDF: {e}")
            return False
