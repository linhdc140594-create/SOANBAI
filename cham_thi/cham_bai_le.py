import os
import sys
import re
import json
import time
import shutil
import argparse
import threading
import subprocess
import concurrent.futures
import pymupdf
from PIL import Image
from dotenv import load_dotenv
from openai import OpenAI

if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src.pdf_processor import ExamPDFProcessor, check_mcq_answer_match, compute_mcq_score
from src.gemini_grader import GeminiExamGrader
from src.latex_overlay import escape_latex


def detect_code_for_file(fname: str, front_img: Image.Image, scoring_matrix: dict, client: OpenAI, model: str) -> str:
    codes = list(scoring_matrix.keys())
    # 1. Check filename first
    for c in sorted(codes, key=len, reverse=True):
        if re.search(rf"(?<!\d){re.escape(c)}(?!\d)", fname):
            return c
    if len(codes) == 1:
        return codes[0]
    # 2. Ask vision model using top 50% of page 1 (handles clipped header corners by matching Q1-Q4/Bài 1!)
    w, h = front_img.size
    crop = front_img.crop((0, 0, w, int(h * 0.55)))
    b64 = GeminiExamGrader._prepare_base64(crop, max_dim=1024)
    # Build concise signature of each code (Q1 + Q7 + Bài 1a)
    sigs = {}
    for c in codes:
        b1a = scoring_matrix[c].get("essay", {}).get("bài_1a", {}).get("description", "")[:90]
        b1b = scoring_matrix[c].get("essay", {}).get("bài_1b", {}).get("description", "")[:90]
        sigs[c] = f"Bài 1a: {b1a} | Bài 1b: {b1b}"
    prompt = (
        f"Xác định MÃ ĐỀ của bài thi trong ảnh từ danh sách {codes}. "
        f"Nếu góc trên phải bị che khuất mã đề, hãy đối chiếu đề Câu 1 và Bài 1a, 1b với chữ ký từng mã đề sau:\n"
        f"{json.dumps(sigs, ensure_ascii=False)}\n"
        f"Trả về duy nhất JSON: {{\"ma_de\": \"...\"}}."
    )
    try:
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": [
                {"type": "image_url", "image_url": {"url": b64}},
                {"type": "text", "text": prompt}
            ]}],
            temperature=0.0,
            timeout=45.0
        )
        txt = (resp.choices[0].message.content or "").strip()
        m = re.search(r'"ma_de"\s*:\s*"([^"]+)"', txt)
        if m and m.group(1).strip() in scoring_matrix:
            return m.group(1).strip()
    except Exception as e:
        print(f" [!] Cảnh báo nhận diện mã đề cho {fname}: {e}", flush=True)
    return codes[0]


def grade_single_paper(
    fname: str,
    front_img: Image.Image,
    back_img: Image.Image,
    ma_de: str,
    code_rubric: dict,
    client: OpenAI,
    model: str,
    max_retries: int = 4
) -> dict:
    b1 = GeminiExamGrader._prepare_base64(front_img, max_dim=1850)
    b2 = GeminiExamGrader._prepare_base64(back_img, max_dim=1850)

    prompt = f"""Bạn là Giám khảo chấm thi môn Toán tận tâm, công tâm và CỰC KỲ CHÍNH XÁC.
Dưới đây là 2 trang bài làm thực tế của học sinh (Trang 1 và Trang 2) cho **MÃ ĐỀ {ma_de}** cùng Ma trận & Barem chấm thi chính thức.

BAREM MÃ ĐỀ {ma_de}:
{json.dumps(code_rubric, ensure_ascii=False, separators=(',', ':'))}

QUY TẮC CHẤM THI BẮT BUỘC:
1. THÔNG TIN & TỌA ĐỘ TRÊN TRANG 1 (chuẩn hóa thang 0-1000 [ymin, xmin, ymax, xmax]):
   - "ho_va_ten": Họ và tên viết tay trên giấy (nếu học sinh bỏ trống thì để chuỗi rỗng "").
   - "ma_de": "{ma_de}".
   - "box_diem": Tọa độ ô trống nằm ngay dưới chữ "ĐIỂM SỐ" ở đầu trang 1.
   - "box_loi_phe": Tọa độ ô trống nằm ngay dưới chữ "LỜI NHẬN XÉT CỦA THẦY CÔ" ở đầu trang 1.
   - "box_bang_tn": Tọa độ dải 12 ô trống của hàng "Đáp án" trong "BẢNG ĐIỀN ĐÁP ÁN TRẮC NGHIỆM" (từ mép trái ô Câu 1 đến mép phải ô Câu 12; ymin là mép trên hàng "Đáp án", ymax là mép dưới hàng "Đáp án"). Nếu đề KHÔNG có bảng điền đáp án trắc nghiệm riêng (học sinh khoanh trực tiếp vào từng câu 1..12), hãy đặt "box_bang_tn": [].

2. PHẦN I - TRẮC NGHIỆM 12 CÂU ("trac_nghiem"):
   - Quan sát thật kỹ chữ cái A, B, C hoặc D mà học sinh KHOANH TRÒN ở từng câu từ Câu 1 đến Câu 12 trên trang 1 (hoặc ghi trong bảng).
   - Điền chính xác chữ cái in hoa "A", "B", "C", "D" (hoặc "" nếu bỏ trống) vào "dap_an": {{"1": "...", ..., "12": "..."}}.

3. PHẦN II - TỰ LUẬN ("tu_luan"):
   - Chấm đủ TẤT CẢ các mục trong barem essay ({list(code_rubric.get("essay", {}).keys())}).
   - Đặt tính rồi tính (Bài 1a..1h): Kiểm tra kỹ từng chữ số kết quả cuối cùng AND các phép tính trung gian (số dư, số nhớ, đặt tính thẳng cột). Nếu kết quả cuối sai dù 1 chữ số -> 0đ (chỉ rõ sai chữ số nào / số dư nào). Nếu đặt tính và tính đúng hoàn toàn -> trọn 0.25đ.
   - Tìm x (Bài 2a..2f): Kiểm tra phép tính chuyển vế và kết quả cuối cùng.
   - Đổi đơn vị đo (Bài 3 - 1.0đ): Kiểm tra từng ý từ 1) đến 12) so với barem. Đúng 12/12 -> 1.0đ; sai k ý -> trừ 0.1*k (tối thiểu 0đ), liệt kê rõ trong "ghi_chu_in_bai" các ý sai (VD: "Sai ý 3 (720), ý 9 (805) (+0.8đ)").
   - Bài 4a, 4b, 5a, 5b: Kiểm tra lời giải, phép tính, đơn vị đo và đáp số. Nếu sai đơn vị (VD ghi m^2 thay vì cm^2) trừ 0.125đ và ghi rõ.
   - QUY TẮC "ghi_chu_in_bai":
     + ĐÚNG HOÀN TOÀN: CHỈ ghi duy nhất "+<điểm>đ" (VD: "+0.25đ", "+0.75đ", "+1đ"). KHÔNG ghi chữ thừa, KHÔNG khen ngợi!
     + SAI / ĐÚNG 1 PHẦN: Ghi cực kỳ ngắn gọn lỗi sai KÈM ĐÁP ÁN ĐÚNG + điểm đạt được (VD: "Sai: 114,04 -> đúng 113,04 (0đ)", "Sai đơn vị cm² (+0.75đ)", "Chưa xong x=10 (+0.125đ)").
     + BỎ TRỐNG: "Chưa làm (0đ)".
   - TỌA ĐỘ ("trang": 1 hoặc 2, "box_vung_trong": [ymin, xmin, ymax, xmax] thang 0-1000): BẮT BUỘC chọn vùng giấy TRẮNG HOÀN TOÀN ở góc dưới-phải hoặc mép phải trống của ĐÚNG ô câu đó — TUYỆT ĐỐI KHÔNG đặt đè lên chữ viết tay của học sinh và không lấn sang ô khác.

4. LỜI PHÊ SƯ PHẠM ("loi_phe_su_pham"):
   - TUYỆT ĐỐI KHÔNG khen ngợi sáo rỗng, KHÔNG ghi điểm số vào lời phê.
   - Ngắn gọn (1-2 câu tối đa 150 ký tự), chỉ rõ mảng kiến thức vững và lỗi cụ thể cần khắc phục.

TRẢ VỀ DUY NHẤT JSON HỢP LỆ (không giải thích ngoài):
{{
  "ho_va_ten": "",
  "ma_de": "{ma_de}",
  "toa_do_khung_tong": {{
    "box_diem": [155, 55, 195, 200],
    "box_loi_phe": [155, 205, 195, 935],
    "box_bang_tn": [228, 128, 250, 935]
  }},
  "trac_nghiem": {{
    "dap_an": {{"1": "D", "2": "B", "3": "A", "4": "B", "5": "B", "6": "A", "7": "B", "8": "A", "9": "B", "10": "C", "11": "B", "12": "A"}}
  }},
  "tu_luan": {{
    "bài_1a": {{"diem": 0.25, "trang_thai": "dung_hoan_toan", "ghi_chu_in_bai": "+0.25đ", "nhan_xet": "Đặt tính và tính đúng", "trang": 1, "box_vung_trong": [690, 210, 725, 290]}}
  }},
  "loi_phe_su_pham": "..."
}}"""

    last_err = None
    for attempt in range(max_retries):
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": [
                    {"type": "image_url", "image_url": {"url": b1}},
                    {"type": "image_url", "image_url": {"url": b2}},
                    {"type": "text", "text": prompt}
                ]}],
                temperature=0.0,
                timeout=90.0
            )
            raw = (resp.choices[0].message.content or "").strip()
            m = re.search(r"(\{[\s\S]*\})", raw)
            if not m:
                raise ValueError("Không tìm thấy JSON trong phản hồi")
            raw_j = m.group(1)
            try:
                parsed = json.loads(raw_j, strict=False)
            except Exception:
                cleaned = re.sub(r",\s*([\]}])", r"\1", raw_j)
                sanitized = re.sub(r'\\(?![/"\\bfnrtu])', r"\\\\", cleaned)
                parsed = json.loads(sanitized, strict=False)

            # Recompute deterministic scores
            mcq_ans = (parsed.get("trac_nghiem") or {}).get("dap_an") or {}
            mcq_score = compute_mcq_score(mcq_ans, code_rubric.get("mcq", {}))
            essay_rub = code_rubric.get("essay", {})
            essay_st = parsed.get("tu_luan") or {}
            essay_score = 0.0
            for ek, erub in essay_rub.items():
                ev = essay_st.get(ek)
                if isinstance(ev, dict):
                    raw_d = float(ev.get("diem", 0.0) or 0.0)
                    max_s = float(erub.get("max_score", 0.25))
                    clamped = round(min(max(0.0, raw_d), max_s), 4)
                    ev["diem"] = clamped
                    essay_score += clamped
            essay_score = round(essay_score, 4)
            total_score = round(mcq_score + essay_score, 4)
            parsed["ma_de"] = ma_de
            parsed["trac_nghiem"] = {"dap_an": mcq_ans, "diem": mcq_score}
            parsed["tong_diem_tu_luan"] = essay_score
            parsed["tong_diem"] = total_score
            return parsed
        except Exception as e:
            last_err = e
            print(f" [!] Thử lại {attempt+1}/{max_retries} cho {fname}: {e}", flush=True)
            time.sleep(2 + attempt * 2)
    raise RuntimeError(f"Chấm thất bại {fname}: {last_err}")


def _extract_circled_mcq_cm(pdf_path: str) -> dict:
    """Trích xuất tọa độ tâm (cm) của A./B./C./D. cho 12 câu trắc nghiệm theo từng mã đề."""
    if not pdf_path or not os.path.exists(pdf_path):
        return {}
    doc = pymupdf.open(pdf_path)
    if len(doc) == 0:
        doc.close()
        return {}
    k = 72.0 / 2.54
    by_code = {}
    for pg in doc:
        page_txt = pg.get_text() or ""
        if "Câu" not in page_txt or "A." not in page_txt:
            continue
        m_code = re.search(r"(?:MÃ\s*ĐỀ\s*[:\-]?\s*(\d{3,4})|\b(\d{3,4})\s*-\s*1\b)", page_txt, re.IGNORECASE)
        code = (m_code.group(1) or m_code.group(2)) if m_code else None
        words = pg.get_text("words")
        pos = {}
        cur_q = None
        for w in words:
            txt = w[4].strip()
            if txt == "Câu" and cur_q is None:
                cur_q = 1
            elif txt == "Câu":
                cur_q = (cur_q or 0) + 1
            elif txt in ("A.", "B.", "C.", "D.") and cur_q and 1 <= cur_q <= 12:
                opt = txt[0]
                cx = ((w[0] + w[2]) / 2.0) / k
                cy = ((w[1] + w[3]) / 2.0) / k
                pos.setdefault(str(cur_q), {})[opt] = (cx, cy)
        if pos:
            if code and code not in by_code:
                by_code[code] = pos
            if "__default__" not in by_code:
                by_code["__default__"] = pos
    doc.close()
    return by_code


def stamp_loose_pdf_latex(
    front_img: Image.Image,
    back_img: Image.Image,
    g_res: dict,
    code_rubric: dict,
    out_pdf_path: str,
    work_dir: str,
    base_id: str,
    mcq_circled_pos: dict = None
) -> bool:
    os.makedirs(work_dir, exist_ok=True)
    # Save optimized crisp JPEG backgrounds (max dim 1800px)
    def save_bg(im: Image.Image, path: str):
        w, h = im.size
        if max(w, h) > 1800:
            s = 1800.0 / max(w, h)
            im = im.resize((int(w * s), int(h * s)), Image.Resampling.LANCZOS)
        im.convert("RGB").save(path, format="JPEG", quality=88, optimize=True)

    p1_jpg = os.path.join(work_dir, f"{base_id}_p1.jpg")
    p2_jpg = os.path.join(work_dir, f"{base_id}_p2.jpg")
    save_bg(front_img, p1_jpg)
    save_bg(back_img, p2_jpg)

    p1_rel = os.path.basename(p1_jpg)
    p2_rel = os.path.basename(p2_jpg)

    score_val = float(g_res.get("tong_diem", 0.0))
    score_str = str(int(score_val)) if score_val == int(score_val) else f"{score_val:g}"

    khung = g_res.get("toa_do_khung_tong") or {}
    box_diem = khung.get("box_diem") or [140, 60, 185, 200]
    box_lp = khung.get("box_loi_phe") or [140, 210, 185, 920]
    box_tn = khung["box_bang_tn"] if "box_bang_tn" in khung else [220, 130, 245, 920]

    def norm_to_cm(box):
        ymin, xmin, ymax, xmax = [float(x) for x in box]
        return (xmin / 1000.0 * 21.0, ymin / 1000.0 * 29.7, xmax / 1000.0 * 21.0, ymax / 1000.0 * 29.7)

    dx0, dy0, dx1, dy1 = norm_to_cm(box_diem)
    score_cx = (dx0 + dx1) / 2.0
    score_cy = (dy0 + dy1) / 2.0

    lx0, ly0, lx1, ly1 = norm_to_cm(box_lp)
    comment_x = lx0 + 0.15
    comment_y = ly0 + 0.12
    comment_w = max(6.0, (lx1 - lx0) - 0.30)

    clean_comment = str(g_res.get("loi_phe_su_pham") or "").strip()
    clean_comment = re.sub(
        r"^(đạt|điểm|tổng\s*điểm)?\s*[\d\.\,]+\s*(/\s*10)?\s*(điểm|đ)?\s*[\.\:\;\-]?\s*",
        "", clean_comment, flags=re.IGNORECASE
    ).strip()
    for pw in ["xuất sắc", "làm rất tốt", "đáng khen", "khen ngợi", "chúc mừng"]:
        clean_comment = re.sub(re.escape(pw), "", clean_comment, flags=re.IGNORECASE)
    if len(clean_comment) > 210:
        clean_comment = clean_comment[:205].rsplit(" ", 1)[0] + "..."

    # Stamp 12 MCQ answers either in Bảng trắc nghiệm (if present) or directly on circled A/B/C/D options
    mcq_st = (g_res.get("trac_nghiem") or {}).get("dap_an") or {}
    mcq_rub = (code_rubric.get("mcq") or {}).get("answers") or {}
    mcq_nodes = []
    if box_tn and len(box_tn) == 4 and box_tn[3] > box_tn[1] and box_tn[2] > box_tn[0]:
        tx0, ty0, tx1, ty1 = norm_to_cm(box_tn)
        cell_w = (tx1 - tx0) / 12.0
        cell_cy = (ty0 + ty1) / 2.0
        for i in range(1, 13):
            qk = str(i)
            st_a = str(mcq_st.get(qk) or "").strip().upper()
            rb_a = str(mcq_rub.get(qk) or "").strip().upper()
            cx = tx0 + (i - 0.5) * cell_w
            if st_a and rb_a and check_mcq_answer_match(st_a, rb_a):
                mcq_nodes.append(
                    f"  \\node[anchor=center, inner sep=0pt] at ([xshift={cx:.2f}cm, yshift=-{cell_cy:.2f}cm]current page.north west) "
                    f"{{\\fontsize{{8.5}}{{9.5}}\\selectfont\\bfseries\\color{{green!55!black}}{st_a} (Đ)}};"
                )
            else:
                st_disp = st_a if st_a else "-"
                mcq_nodes.append(
                    f"  \\node[anchor=center, inner sep=0pt] at ([xshift={cx:.2f}cm, yshift=-{cell_cy:.2f}cm]current page.north west) "
                    f"{{\\fontsize{{7.2}}{{8.2}}\\selectfont\\bfseries\\color{{red!80!black}}{st_disp} (S) [{rb_a}]}};"
                )
    elif mcq_circled_pos:
        ma_de_str = str(g_res.get("ma_de") or "")
        circled_map = mcq_circled_pos.get(ma_de_str) or mcq_circled_pos.get("__default__") or mcq_circled_pos
        for i in range(1, 13):
            qk = str(i)
            q_map = circled_map.get(qk) or {}
            st_a = str(mcq_st.get(qk) or "").strip().upper()
            rb_a = str(mcq_rub.get(qk) or "").strip().upper()
            if st_a and rb_a and check_mcq_answer_match(st_a, rb_a):
                if st_a in q_map:
                    mx, my = q_map[st_a]
                    mcq_nodes.append(
                        f"  \\node[anchor=south west, inner sep=0pt] at ([xshift={mx + 0.25:.2f}cm, yshift=-{my - 0.10:.2f}cm]current page.north west) "
                        f"{{\\fontsize{{8.0}}{{9.0}}\\selectfont\\bfseries\\color{{green!55!black}}(Đ)}};"
                    )
            else:
                if st_a and st_a in q_map:
                    mx, my = q_map[st_a]
                    mcq_nodes.append(
                        f"  \\node[anchor=south west, inner sep=0pt] at ([xshift={mx + 0.25:.2f}cm, yshift=-{my - 0.10:.2f}cm]current page.north west) "
                        f"{{\\fontsize{{8.0}}{{9.0}}\\selectfont\\bfseries\\color{{red!80!black}}(S)}};"
                    )
                if rb_a and rb_a in q_map:
                    rx, ry = q_map[rb_a]
                    mcq_nodes.append(
                        f"  \\node[draw=red!80!black, circle, line width=0.9pt, inner sep=2.3pt] at ([xshift={rx:.2f}cm, yshift=-{ry:.2f}cm]current page.north west) {{}};"
                    )

    # Stamp essay badges on page 1 and page 2
    p1_nodes = []
    p2_nodes = []
    placed = {1: [], 2: []}
    essay_st = g_res.get("tu_luan") or {}
    essay_rub = code_rubric.get("essay") or {}

    for ek, ev in essay_st.items():
        if not isinstance(ev, dict):
            continue
        q_page = 1 if int(ev.get("trang", 1) or 1) == 1 else 2
        diem = float(ev.get("diem", 0.0) or 0.0)
        max_s = float((essay_rub.get(ek) or {}).get("max_score", 0.25))
        note = str(ev.get("ghi_chu_in_bai") or "").strip()
        is_full = (diem >= max_s - 1e-4) and (max_s > 0)

        box_v = ev.get("box_vung_trong") or ev.get("box") or ev.get("box_bai_lam")
        if not box_v or len(box_v) != 4:
            continue
        vx0, vy0, vx1, vy1 = norm_to_cm(box_v)
        # Anchor near top-right of the available box inside the cell
        ax = min(max(vx1, 2.0), 20.2)
        ay = min(max((vy0 + vy1) / 2.0, 1.2), 28.5)

        # Simple anti-overlap nudge on same page
        for px, py in placed[q_page]:
            if abs(px - ax) < 2.2 and abs(py - ay) < 0.75:
                ay = min(28.6, py + 0.80)
        placed[q_page].append((ax, ay))

        if is_full:
            d_str = f"{diem:g}"
            node = (
                f"  \\node[draw=green!60!black, fill=white, fill opacity=0.90, text opacity=1.0, rounded corners=1.5pt, "
                f"anchor=east, line width=0.5pt, inner sep=1.6pt] at ([xshift={ax:.2f}cm, yshift=-{ay:.2f}cm]current page.north west) "
                f"{{\\fontsize{{8.2}}{{9.5}}\\selectfont\\color{{green!55!black}}\\bfseries +{d_str}đ}};"
            )
        else:
            if not note:
                note = f"Sai (+{diem:g}đ)" if diem > 0 else "Sai (0đ)"
            if len(note) > 65:
                note = note[:62] + "..."
            note = note.replace("^2", "²").replace("^3", "³")
            max_w = min(4.2, max(2.2, (vx1 - vx0) + 0.5)) if ek.startswith(("bài_1", "bài_2")) else min(6.0, max(2.8, (vx1 - vx0) + 1.2))
            node = (
                f"  \\node[draw=red!80!black, fill=white, fill opacity=0.92, text opacity=1.0, rounded corners=1.5pt, "
                f"anchor=east, line width=0.55pt, inner sep=1.6pt, align=left, text width={max_w:.2f}cm] "
                f"at ([xshift={ax:.2f}cm, yshift=-{ay:.2f}cm]current page.north west) "
                f"{{\\fontsize{{7.0}}{{8.2}}\\selectfont\\color{{red!80!black}}\\bfseries {escape_latex(note)}}};"
            )
        if q_page == 1:
            p1_nodes.append(node)
        else:
            p2_nodes.append(node)

    repo_root = os.path.dirname(os.path.abspath(__file__))
    font_cand = os.path.join(repo_root, "assets", "fonts", "PatrickHand-Regular.ttf")
    if os.path.exists(font_cand):
        fdir = os.path.dirname(font_cand).replace("\\", "/") + "/"
        font_setup = (
            f"\\setmainfont{{PatrickHand-Regular}}[\n"
            f"  Path = {{{fdir}}},\n"
            f"  Extension = .ttf,\n"
            f"  BoldFont = PatrickHand-Regular,\n"
            f"  BoldFeatures = {{FakeBold=2}}\n]"
        )
    else:
        font_setup = "\\setmainfont{Arial}"

    tex_content = f"""\\documentclass[a4paper]{{article}}
\\usepackage[margin=0pt,paperwidth=210mm,paperheight=297mm]{{geometry}}
\\usepackage{{tikz}}
\\usepackage{{graphicx}}
\\usepackage{{amsmath,amssymb}}
\\usepackage{{fontspec}}
{font_setup}
\\pagestyle{{empty}}
\\begin{{document}}
\\begin{{tikzpicture}}[remember picture, overlay]
  \\node[anchor=center, inner sep=0] at (current page.center) {{
    \\includegraphics[width=\\paperwidth, height=\\paperheight]{{{p1_rel}}}
  }};
  \\node[anchor=center] at ([xshift={score_cx:.2f}cm, yshift=-{score_cy:.2f}cm]current page.north west) {{
    {{\\fontsize{{24}}{{28}}\\selectfont\\bfseries\\color{{red!85!black}} {score_str}}}
  }};
  \\node[anchor=north west, text width={comment_w:.2f}cm] at ([xshift={comment_x:.2f}cm, yshift=-{comment_y:.2f}cm]current page.north west) {{
    {{\\fontsize{{8.8}}{{10.8}}\\selectfont\\color{{blue!80!black}}\\bfseries {escape_latex(clean_comment)}}}
  }};
{chr(10).join(mcq_nodes)}
{chr(10).join(p1_nodes)}
\\end{{tikzpicture}}
\\newpage
\\begin{{tikzpicture}}[remember picture, overlay]
  \\node[anchor=center, inner sep=0] at (current page.center) {{
    \\includegraphics[width=\\paperwidth, height=\\paperheight]{{{p2_rel}}}
  }};
{chr(10).join(p2_nodes)}
\\end{{tikzpicture}}
\\end{{document}}
"""
    tex_path = os.path.join(work_dir, f"{base_id}.tex")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)

    # TikZ remember picture + overlay yêu cầu biên dịch 2 lượt để tọa độ current page khớp tuyệt đối
    for _ in range(2):
        subprocess.run(
            ["xelatex", "-interaction=nonstopmode", f"{base_id}.tex"],
            cwd=work_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=90
        )
    compiled_pdf = os.path.join(work_dir, f"{base_id}.pdf")
    if os.path.exists(compiled_pdf):
        d = pymupdf.open(compiled_pdf)
        n_pages = len(d)
        d.close()
        if n_pages == 2:
            shutil.copy2(compiled_pdf, out_pdf_path)
            return True
    return False


def main():
    parser = argparse.ArgumentParser(description="Chấm trực tiếp các file PDF bài làm lẻ trong thư mục")
    parser.add_argument("--input-dir", required=True, help="Thư mục chứa các file PDF gốc")
    parser.add_argument("--output-dir", required=True, help="Thư mục xuất các file PDF đã dập điểm")
    parser.add_argument("--matrix", required=True, help="Đường dẫn file ma trận barem JSON")
    parser.add_argument("--report-dir", required=True, help="Thư mục lưu BANG_DIEM.md và cache JSON")
    parser.add_argument("--workers", type=int, default=4, help="Số luồng chấm song song")
    parser.add_argument("--overwrite-name", action="store_true", help="Giữ nguyên tên file gốc thay vì nối thêm _DIEM")
    parser.add_argument("--keep-local", action="store_true", help="Giữ lại các file PDF cục bộ sau khi đồng bộ Google Drive (mặc định tự động xóa)")
    args = parser.parse_args()

    _base = os.path.dirname(os.path.abspath(__file__))
    for _env_cand in (os.path.join(_base, ".env"), os.path.join(os.path.dirname(_base), ".env")):
        if os.path.exists(_env_cand):
            load_dotenv(_env_cand, override=True)
            break
    else:
        load_dotenv(override=True)
    client = OpenAI(base_url=os.getenv("OPENAI_BASE_URL", "https://apivn.vn/v1"), api_key=os.getenv("OPENAI_API_KEY"), timeout=120.0)
    model = os.getenv("OPENAI_MODEL", "gemini-3.8-flash")

    mat = json.load(open(args.matrix, encoding="utf-8"))
    scoring_matrix = mat["scoring_matrix"]
    exam_info = mat.get("exam_info", {})
    mcq_circled_pos = {}
    tpl_pdf = exam_info.get("template_file")
    if tpl_pdf:
        tpl_cand = os.path.join(os.path.dirname(os.path.abspath(args.matrix)), tpl_pdf)
        if os.path.exists(tpl_cand):
            mcq_circled_pos = _extract_circled_mcq_cm(tpl_cand)

    os.makedirs(args.output_dir, exist_ok=True)
    os.makedirs(args.report_dir, exist_ok=True)
    work_dir = os.path.join(args.report_dir, "_latex_tmp")
    os.makedirs(work_dir, exist_ok=True)

    cache_path = os.path.join(args.report_dir, "gemini_cache_bai_le.json")
    cache = json.load(open(cache_path, encoding="utf-8")) if os.path.exists(cache_path) else {}
    cache_lock = threading.Lock()

    pdf_files = sorted([f for f in os.listdir(args.input_dir) if f.lower().endswith(".pdf")])
    print(f"[*] Tìm thấy {len(pdf_files)} file PDF lẻ cần chấm trong: {args.input_dir}", flush=True)

    # Render images on main thread (PyMuPDF safety)
    tasks = []
    proc = ExamPDFProcessor(dpi=200)
    for idx, fname in enumerate(pdf_files):
        fpath = os.path.join(args.input_dir, fname)
        doc = pymupdf.open(fpath)
        img1 = proc.render_page(doc[0])
        img2 = proc.render_page(doc[1]) if len(doc) > 1 else Image.new("RGB", img1.size, "white")
        doc.close()
        tasks.append({"idx": idx, "fname": fname, "img1": img1, "img2": img2})

    results = []
    def worker(t):
        fname = t["fname"]
        stem = os.path.splitext(fname)[0]
        with cache_lock:
            cached = cache.get(fname)
        if cached:
            g_res = cached
            ma_de = g_res["ma_de"]
            print(f" -> [Cache] {fname} | Mã {ma_de} | {g_res['tong_diem']}đ", flush=True)
        else:
            ma_de = detect_code_for_file(fname, t["img1"], scoring_matrix, client, model)
            print(f" -> Đang chấm: {fname} (Mã đề {ma_de})...", flush=True)
            g_res = grade_single_paper(fname, t["img1"], t["img2"], ma_de, scoring_matrix[ma_de], client, model)
            with cache_lock:
                cache[fname] = g_res
                json.dump(cache, open(cache_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print(f" -> [Xong AI] {fname} | Mã {ma_de} | TN: {g_res['trac_nghiem']['diem']}đ + TL: {g_res['tong_diem_tu_luan']}đ = {g_res['tong_diem']}đ", flush=True)

        score_val = float(g_res["tong_diem"])
        score_part = str(int(score_val)) if score_val == int(score_val) else f"{score_val:g}"
        out_name = fname if args.overwrite_name else f"{stem}_{score_part}.pdf"
        out_pdf = os.path.join(args.output_dir, out_name)
        base_id = f"job_{t['idx']:02d}"
        ok = stamp_loose_pdf_latex(t["img1"], t["img2"], g_res, scoring_matrix[ma_de], out_pdf, work_dir, base_id, mcq_circled_pos=mcq_circled_pos)
        if not ok:
            raise RuntimeError(f"XeLaTeX biên dịch lỗi cho {fname}!")
        print(f"    [V] Đã dập điểm XeLaTeX: {out_name}", flush=True)
        return {
            "idx": t["idx"],
            "orig": fname,
            "out_name": out_name,
            "out_pdf": os.path.abspath(out_pdf),
            "name": g_res.get("ho_va_ten") or stem,
            "ma_de": ma_de,
            "mcq": g_res["trac_nghiem"]["diem"],
            "essay": g_res["tong_diem_tu_luan"],
            "score": score_val
        }

    t0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(args.workers, len(tasks))) as ex:
        futs = [ex.submit(worker, t) for t in tasks]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda r: r["idx"])
    # Clean temporary latex work dir
    shutil.rmtree(work_dir, ignore_errors=True)

    # Write BANG_DIEM.md
    bd_path = os.path.join(args.report_dir, "BANG_DIEM.md")
    lines = [
        f"# BẢNG ĐIỂM CHI TIẾT - {exam_info.get('subject', 'Toán')} - {exam_info.get('period', '')}",
        f"- **Thư mục PDF đã dập điểm:** `{os.path.abspath(args.output_dir)}`",
        "",
        "| STT | File gốc | Họ và Tên | Mã đề | TN | TL | Tổng điểm | File PDF đã chấm |",
        "| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |"
    ]
    for i, r in enumerate(results, start=1):
        uri = "file:///" + r["out_pdf"].replace("\\", "/").replace(" ", "%20")
        lines.append(
            f"| {i} | `{r['orig']}` | **{r['name']}** | {r['ma_de']} | {r['mcq']:g} | {r['essay']:g} | **{r['score']:g}** | [{r['out_name']}]({uri}) |"
        )
    with open(bd_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    drive_info = ""
    display_out_dir = os.path.abspath(args.output_dir)
    try:
        from src.drive_sync import sync_graded_folder_to_drive, format_drive_status_lines, cleanup_local_after_drive_sync
        d_res = sync_graded_folder_to_drive(
            pdf_dir=args.output_dir,
            bang_diem_md=bd_path,
            source_path=args.report_dir,
            exam_info=exam_info,
            scan_name=None,
            share_anyone=True,
            wait_sync_sec=0
        )
        drive_info = "\n" + format_drive_status_lines(d_res).rstrip()
        if not args.keep_local:
            input_pdfs = [
                os.path.join(args.input_dir, f)
                for f in pdf_files
                if os.path.isfile(os.path.join(args.input_dir, f))
            ]
            c_res = cleanup_local_after_drive_sync(
                d_res=d_res,
                pdf_dir=args.output_dir,
                extra_files=input_pdfs,
                delete_scan=False,
                bang_diem_md=bd_path
            )
            if c_res.get("cleaned"):
                display_out_dir = d_res.get("local_dest") or display_out_dir
                drive_info += f"\n -> 🧹 Đã tự động dọn {c_res['removed_files']} file PDF cục bộ ({c_res['freed_mb']} MB) sau khi đồng bộ an toàn lên Google Drive."
    except Exception as de:
        print(f" [!] Cảnh báo đồng bộ Google Drive: {de}", flush=True)

    scores = [r["score"] for r in results]
    print(f"\n[HOÀN TẤT] {len(results)} bài trong {time.perf_counter()-t0:.1f}s | Cao nhất: {max(scores):g}đ | Thấp nhất: {min(scores):g}đ | Trung bình: {sum(scores)/len(scores):.2f}đ", flush=True)
    print(f" -> Thư mục bài chấm: {display_out_dir}", flush=True)
    print(f" -> Bảng điểm: {os.path.abspath(bd_path)}{drive_info}", flush=True)


if __name__ == "__main__":
    main()
