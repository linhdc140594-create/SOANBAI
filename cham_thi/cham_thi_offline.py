"""
================================================================================
HỆ THỐNG CHẤM THI TỰ LUẬN & TRẮC NGHIỆM TỰ ĐỘNG (GEMINI VLM + PYMUPDF)
- Đọc trực tiếp nét chữ viết tay và bài làm nguyên trang bằng Gemini Multimodal AI
- Chấm trắc nghiệm & tự luận theo ma trận đề, sinh nhận xét sư phạm chi tiết
- Quy trình duyệt 2 bước: Xuất đối chiếu ra Excel -> Giáo viên duyệt -> Dập PDF
- Tự động nắn thẳng (Deskew), dập điểm vector đỏ và tách PDF riêng từng học sinh
================================================================================
"""

import os
import sys
import time
import json
import csv
import re
import argparse
import threading
import concurrent.futures
import shutil
import pymupdf
from PIL import Image

# Đảm bảo in tiếng Việt chuẩn trên Windows
if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Nạp các module thành phần trong src/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src.pdf_processor import ExamPDFProcessor, sanitize_filename, format_student_filename, auto_detect_mcq_positions, check_mcq_answer_match, compute_mcq_score, smart_pair_exam_pages
from src.excel_exporter import ExcelReviewManager
from src.gemini_grader import GeminiExamGrader
from src.latex_overlay import LaTeXOverlayEngine

class OfflineGradingPipeline:
    def __init__(self, buoi_dir: str, dpi: int = 200, limit: int = None, workers: int = 4, scan_file: str = None, engine: str = "latex", thinking_budget: int = None, model_name: str = None, provider: str = None, keep_local: bool = False):
        self.repo_root = os.path.dirname(os.path.abspath(__file__))
        self.scan_file = scan_file
        self.engine = engine.lower() if engine else "latex"
        self.thinking_budget = thinking_budget
        self.model_name = model_name
        self.provider = provider
        self.keep_local = keep_local
        
        # Chuẩn hóa đường dẫn buoi_dir
        if not os.path.isabs(buoi_dir):
            cand = os.path.join(self.repo_root, buoi_dir)
            self.buoi_dir = cand if os.path.exists(cand) else os.path.abspath(buoi_dir)
        else:
            self.buoi_dir = buoi_dir

        self.de_goc_dir = os.path.join(self.buoi_dir, "de_goc")
        self.file_scan_dir = os.path.join(self.buoi_dir, "file_scan")
        self.ket_qua_dir = os.path.join(self.buoi_dir, "ket_qua")
        self.hoc_sinh_dir = os.path.join(self.ket_qua_dir, "hoc_sinh")
        self.pdf_dir = os.path.join(self.hoc_sinh_dir, "pdf")
        self.tex_dir = os.path.join(self.hoc_sinh_dir, "tex")
        self.cache_dir = os.path.join(self.buoi_dir, "cache_images")

        os.makedirs(self.ket_qua_dir, exist_ok=True)
        os.makedirs(self.hoc_sinh_dir, exist_ok=True)
        os.makedirs(self.pdf_dir, exist_ok=True)
        os.makedirs(self.tex_dir, exist_ok=True)
        os.makedirs(self.cache_dir, exist_ok=True)

        self.dpi = dpi
        self.limit = limit
        self.workers = workers

        self.pdf_proc = ExamPDFProcessor(dpi=self.dpi)
        self.excel_mgr = ExcelReviewManager()
        self.latex_engine = LaTeXOverlayEngine()
        self.excel_review_path = os.path.join(self.ket_qua_dir, "BangDuyet_ChiTiet.xlsx")
        self.csv_review_path = os.path.join(self.ket_qua_dir, "BangDuyet_ChiTiet.csv")

        self.config = None
        self.submission_pdf = None
        self.students = []
        self.gemini_grader = GeminiExamGrader(
            repo_root=self.repo_root,
            model_name=self.model_name,
            thinking_budget=self.thinking_budget,
            provider=self.provider
        )

    def log(self, msg: str):
        print(msg, flush=True)

    def load_exam_config(self):
        """Nạp cấu hình ma trận đề JSON & file scan PDF."""
        self.log("\n" + "=" * 70)
        self.log(f"[*] KHỞI ĐỘNG HỆ THỐNG: {os.path.basename(self.buoi_dir)}")
        self.log("=" * 70)

        # 1. Tìm ma trận JSON (tìm đệ quy trong de_goc và khớp theo tuần/buổi)
        configs = []
        if os.path.exists(self.de_goc_dir):
            for root, _, files in os.walk(self.de_goc_dir):
                for f in files:
                    if f.startswith("matrix_") and f.endswith(".json"):
                        configs.append(os.path.join(root, f))
                    elif f.endswith(".json") and "matrix" in f:
                        configs.append(os.path.join(root, f))

        if not configs:
            # Tìm trong configs/matrices
            mat_dir = os.path.join(self.repo_root, "configs", "matrices")
            # Trích xuất thông tin tuần buổi từ đường dẫn: VD Tuan_04/Buoi_01 -> t04_b01
            t_match = re.search(r"Tuan_(\d+)", self.buoi_dir, re.IGNORECASE)
            b_match = re.search(r"Buoi_(\d+)", self.buoi_dir, re.IGNORECASE)
            l_match = re.search(r"LOP_(\d+)", self.buoi_dir, re.IGNORECASE)
            
            cand_name = None
            if l_match and t_match and b_match:
                cand_name = f"matrix_toan{l_match.group(1)}_t{int(t_match.group(1)):02d}_b{int(b_match.group(1)):02d}.json"
            
            if cand_name and os.path.exists(os.path.join(mat_dir, cand_name)):
                cfg_path = os.path.join(mat_dir, cand_name)
            else:
                self.log(f"[*] Chưa có ma trận Barem JSON. Tự động kích hoạt tạo ma trận Barem bằng AI Pro...")
                try:
                    from tao_ma_tran_api import generate_matrix, auto_sync_from_sach
                    auto_sync_from_sach(self.de_goc_dir)
                    generate_matrix(self.de_goc_dir, provider=self.provider)
                    cfg_path = None
                    for f in os.listdir(self.de_goc_dir):
                        if f.startswith("matrix_") and f.endswith(".json"):
                            cfg_path = os.path.join(self.de_goc_dir, f)
                            break
                except Exception as e:
                    self.log(f"[!] Không thể tự động tạo ma trận Barem: {e}")
                    cfg_path = None

                if not cfg_path or not os.path.exists(cfg_path):
                    raise FileNotFoundError(f"Không tìm thấy và không thể tự động sinh file ma trận .json trong {self.de_goc_dir}")
        else:
            cfg_path = configs[0]

        with open(cfg_path, "r", encoding="utf-8") as f:
            self.config = json.load(f)

        # 2. Tìm file PDF scan bài làm
        if hasattr(self, "scan_file") and self.scan_file:
            if os.path.exists(self.scan_file):
                self.submission_pdf = os.path.abspath(self.scan_file)
            elif os.path.exists(os.path.join(self.file_scan_dir, self.scan_file)):
                self.submission_pdf = os.path.join(self.file_scan_dir, self.scan_file)
            elif os.path.exists(os.path.join(self.repo_root, self.scan_file)):
                self.submission_pdf = os.path.join(self.repo_root, self.scan_file)
            else:
                self.submission_pdf = os.path.join(self.file_scan_dir, self.scan_file)
        else:
            scan_files = [f for f in os.listdir(self.file_scan_dir) if f.endswith(".pdf")] if os.path.exists(self.file_scan_dir) else []
            if not scan_files:
                raise FileNotFoundError(f"Không tìm thấy file PDF bài scan trong {self.file_scan_dir}")
            scan_files.sort(key=lambda f: os.path.getmtime(os.path.join(self.file_scan_dir, f)), reverse=True)
            self.submission_pdf = os.path.join(self.file_scan_dir, scan_files[0])

        # Định cấu hình thư mục kết quả riêng cho từng ca thi / nhóm lớp: ket_qua/<scan_base>/
        scan_base = os.path.splitext(os.path.basename(self.submission_pdf))[0]
        self.scan_base = scan_base
        self.ket_qua_dir = os.path.join(self.buoi_dir, "ket_qua", scan_base)
        self.hoc_sinh_dir = os.path.join(self.ket_qua_dir, "hoc_sinh")
        self.pdf_dir = os.path.join(self.hoc_sinh_dir, "pdf")
        self.tex_dir = os.path.join(self.hoc_sinh_dir, "tex")
        self.excel_review_path = os.path.join(self.ket_qua_dir, "BangDuyet_ChiTiet.xlsx")
        self.csv_review_path = os.path.join(self.ket_qua_dir, "BangDuyet_ChiTiet.csv")

        os.makedirs(self.ket_qua_dir, exist_ok=True)
        os.makedirs(self.hoc_sinh_dir, exist_ok=True)
        os.makedirs(self.pdf_dir, exist_ok=True)
        os.makedirs(self.tex_dir, exist_ok=True)

        info = self.config.get("exam_info", {})
        self.log(f" -> Môn học: {info.get('subject', 'Toán')} | {info.get('period', '')}")
        self.log(f" -> Chủ đề: {info.get('topic', '')}")
        self.log(f" -> File scan: {os.path.basename(self.submission_pdf)}")
        self.log(f" -> Thư mục kết quả nhóm lớp: {os.path.relpath(self.ket_qua_dir, self.repo_root)}")
        return True

    def init_ai_grader(self):
        """Khởi tạo và kiểm tra kết nối AI Multimodal Engine (Gemini hoặc APIVN)."""
        prov_name = getattr(self.gemini_grader, "provider", "gemini").upper()
        self.log(f"\n[*] Khởi tạo AI Engine ({prov_name})...")
        if self.gemini_grader and self.gemini_grader.is_ready():
            self.log(f" -> AI Engine ({prov_name}): SẴN SÀNG (Mô hình: {self.gemini_grader.model_name}).")
            return True
        else:
            if getattr(self.gemini_grader, "provider", "") in ["apivn", "openai"]:
                raise RuntimeError(
                    "Không tìm thấy OPENAI_API_KEY hoặc khóa chưa hợp lệ.\n"
                    "Vui lòng cấu hình OPENAI_API_KEY và OPENAI_BASE_URL trong file .env tại thư mục gốc."
                )
            else:
                raise RuntimeError(
                    "Không tìm thấy GEMINI_API_KEY hoặc khóa chưa hợp lệ.\n"
                    "Vui lòng cấu hình GEMINI_API_KEY trong file .env tại thư mục gốc."
                )

    def load_student_roster(self) -> list:
        """Nạp danh sách học sinh linh hoạt từ de_goc hoặc thư mục Khối cha (LOP_9, LOP_6...)."""
        scan_base = os.path.splitext(os.path.basename(self.submission_pdf))[0] if self.submission_pdf else ""
        prefix = re.sub(r'_\d+$', '', scan_base)
        alt_prefix = prefix[1:] if (prefix.startswith('T') and len(prefix) > 2) else ''
        lop_dir = os.path.abspath(os.path.join(self.buoi_dir, "..", ".."))
        lop_name = os.path.basename(lop_dir)
        m_lop = re.search(r'\d+', lop_name)
        lop_num = m_lop.group(0) if m_lop else ""

        candidates = [
            # 1. Trong thư mục de_goc của buổi thi
            os.path.join(self.de_goc_dir, f"danh_sach_lop_{scan_base}.csv"),
            os.path.join(self.de_goc_dir, f"danh_sach_hoc_sinh_{scan_base}.csv"),
            os.path.join(self.de_goc_dir, f"danh_sach_{prefix}.csv"),
            os.path.join(self.de_goc_dir, f"danh_sach_{lop_num}{prefix}.csv"),
            os.path.join(self.de_goc_dir, f"danh_sach_lop_{prefix}.csv"),
            os.path.join(self.de_goc_dir, "danh_sach_lop.csv"),
            os.path.join(self.de_goc_dir, "danh_sach_hoc_sinh.csv"),
            # 2. Trong thư mục cấp Khối (ví dụ: QuanLyChamThi/LOP_9/, LOP_6/)
            os.path.join(lop_dir, f"danh_sach_{prefix}.csv"),
            os.path.join(lop_dir, f"danh_sach_{lop_num}{prefix}.csv"),
            os.path.join(lop_dir, f"danh_sach_lop_{prefix}.csv"),
            os.path.join(lop_dir, f"danh_sach_lop_{lop_num}{prefix}.csv"),
            os.path.join(lop_dir, f"danh_sach_{alt_prefix}.csv") if alt_prefix else "",
            os.path.join(lop_dir, f"danh_sach_{lop_num}{alt_prefix}.csv") if alt_prefix else "",
            os.path.join(lop_dir, f"danh_sach_{scan_base}.csv"),
            os.path.join(lop_dir, "danh_sach_hoc_sinh.csv"),
            os.path.join(lop_dir, "danh_sach_lop.csv"),
        ]
        target_csv = next((c for c in candidates if os.path.exists(c)), None)
        self.roster_csv_path = target_csv if (target_csv and os.path.exists(target_csv)) else None

        if target_csv and os.path.exists(target_csv):
            try:
                from src.student_id import extract_roster_entry
                with open(target_csv, "r", encoding="utf-8-sig") as f:
                    reader = csv.DictReader(f)
                    raw_rows = [{k.strip(): v.strip() for k, v in r.items() if k and v is not None} for r in reader]
                self.students = []
                id_count = 0
                for row in raw_rows:
                    ent = extract_roster_entry(row)
                    if not ent.get("name"):
                        continue
                    row["Họ và tên"] = ent["name"]
                    if ent.get("ma_hs"):
                        row["Ma_HS"] = ent["ma_hs"]
                        id_count += 1
                    self.students.append(row)
                if self.students:
                    rel_path = os.path.relpath(target_csv, self.repo_root) if hasattr(self, "repo_root") else target_csv
                    id_note = f" (có {id_count} Mã HS)" if id_count else ""
                    self.log(f"[*] Đã nạp danh sách {len(self.students)} học sinh{id_note} từ: {rel_path}")
            except Exception as e:
                self.log(f" [!] Lỗi đọc danh sách học sinh: {e}")
                self.students = []
        else:
            self.students = []
        return self.students

    def run_review(self):
        """
        BƯỚC 1: Sử dụng Gemini Multimodal AI đa luồng để đọc trực tiếp toàn bộ bài thi của học sinh,
        chấm điểm tự luận & trắc nghiệm và xuất ra bảng Excel đối chiếu.
        """
        self.log("\n" + "=" * 70)
        self.log(f"[*] BƯỚC 1: QUÉT & CHẤM ĐIỂM BẰNG AI ĐA PHƯƠNG THỨC GEMINI ({self.workers} LUỒNG)")
        self.log("=" * 70)

        doc = pymupdf.open(self.submission_pdf)
        total_pages = len(doc)
        num_students = total_pages // 2
        if self.limit:
            num_students = min(num_students, self.limit)

        self.log(f"[*] Nhận diện tổng cộng {num_students} bài thi học sinh ({total_pages} trang PDF).")
        scoring_matrix = self.config.get("scoring_matrix", {})
        all_essay_keys = []

        # Lấy danh sách câu hỏi tự luận từ ma trận đề
        for matrix in scoring_matrix.values():
            for ek in matrix.get("essay", {}).keys():
                if ek not in all_essay_keys:
                    all_essay_keys.append(ek)
        all_essay_keys.sort()

        scan_base = os.path.splitext(os.path.basename(self.submission_pdf))[0]
        cache_file = os.path.join(self.ket_qua_dir, f"gemini_cache_{scan_base}.json")
        cache = {}
        if os.path.exists(cache_file):
            try:
                with open(cache_file, "r", encoding="utf-8") as cf:
                    cache = json.load(cf)
            except Exception:
                cache = {}

        # 1. Kết xuất trước các trang ảnh trong luồng chính
        self.log(f"[*] Đang nạp {num_students * 2} trang scan chuẩn bị chấm...")
        student_tasks = []
        for idx in range(num_students):
            p_a_num = 2 * idx + 1
            p_b_num = 2 * idx + 2
            page_a = doc[p_a_num - 1]
            page_b = doc[p_b_num - 1]

            img_a = self.pdf_proc.render_page(page_a)
            img_b = self.pdf_proc.render_page(page_b)
            img_a, angle_a = self.pdf_proc.deskew_image(img_a)
            img_b, angle_b = self.pdf_proc.deskew_image(img_b)

            student_tasks.append({
                "idx": idx,
                "p_a_num": p_a_num,
                "p_b_num": p_b_num,
                "img_a": img_a,
                "img_b": img_b
            })
        doc.close()

        cache_lock = threading.Lock()
        completed_count = 0
        to_call_count = sum(1 for t in student_tasks if str(t["idx"]) not in cache)

        class_roster = [s for s in self.students if s.get("Họ và tên")]

        def grade_worker(task):
            nonlocal completed_count
            idx = task["idx"]
            cache_key = str(idx)

            with cache_lock:
                if cache_key in cache:
                    return idx, cache[cache_key], task

            self.log(f" -> Đang gửi Gemini chấm bài: Bài {idx+1} (Trang {task['p_a_num']}, {task['p_b_num']})...")
            g_res = self.gemini_grader.grade_student(
                front_img=task["img_a"],
                back_img=task["img_b"],
                scoring_matrix=scoring_matrix,
                roster_name=None,
                class_roster=class_roster
            )

            with cache_lock:
                cache[cache_key] = g_res
                completed_count += 1
                try:
                    with open(cache_file, "w", encoding="utf-8") as cf:
                        json.dump(cache, cf, ensure_ascii=False, indent=2)
                except Exception as ex:
                    self.log(f" [!] Cảnh báo không ghi được cache: {ex}")
                self.log(f" -> [{completed_count}/{to_call_count}] Hoàn tất: {g_res.get('ho_va_ten_chuan') or g_res.get('ho_va_ten', f'Học sinh {idx+1}')} | Mã đề {g_res.get('ma_de')} | Điểm: {g_res.get('tong_diem')}đ")

            return idx, g_res, task

        workers = min(self.workers, max(1, len(student_tasks)))
        if to_call_count > 0:
            self.log(f"[*] Kích hoạt chế độ chấm song song với {workers} luồng xử lý...")

        results_by_idx = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
            futures = [executor.submit(grade_worker, task) for task in student_tasks]
            for future in concurrent.futures.as_completed(futures):
                idx, g_res, task = future.result()
                results_by_idx[idx] = (g_res, task)

        # Xây dựng bảng đối chiếu theo đúng thứ tự STT danh sách lớp
        review_records = []
        for idx in range(num_students):
            g_res, task = results_by_idx[idx]
            front_p_num, back_p_num = task["p_a_num"], task["p_b_num"]

            trang_truoc_val = g_res.get("trang_truoc", 1)
            if trang_truoc_val == 2:
                front_p_num, back_p_num = task["p_b_num"], task["p_a_num"]

            paper_name = str(g_res.get("ho_va_ten_chuan") or g_res.get("ho_va_ten") or "").replace(",", "").strip()
            name = paper_name or f"Học sinh {idx+1}"

            ma_de = str(g_res.get("ma_de", "101")).strip()
            if ma_de not in scoring_matrix:
                for cand in [f"10{ma_de}", ma_de.replace("10", ""), f"0{ma_de}", re.sub(r'\D', '', ma_de)]:
                    if cand in scoring_matrix:
                        ma_de = cand
                        break
            mcq_data = g_res.get("trac_nghiem", {})
            mcq_answers = mcq_data.get("dap_an", {}) if isinstance(mcq_data, dict) else {}
            ans_key = scoring_matrix.get(ma_de, {}).get("mcq", {}).get("answers", {})
            mcq_rub_dict = scoring_matrix.get(ma_de, {}).get("mcq", {})
            mcq_score = compute_mcq_score(mcq_answers, mcq_rub_dict)

            essay_data = g_res.get("tu_luan", {}) if isinstance(g_res.get("tu_luan"), dict) else {}
            essay_total_score = round(sum(float(q_val.get("diem", 0.0)) for q_val in essay_data.values() if isinstance(q_val, dict)), 4)
            total_score = round(mcq_score + essay_total_score, 4)
            comment_text = g_res.get("loi_phe_su_pham", "")

            essay_review_details = {}
            for q_key in all_essay_keys:
                q_val = essay_data.get(q_key, {})
                q_score = float(q_val.get("diem", 0.0)) if isinstance(q_val, dict) and q_val.get("diem") is not None else 0.0
                q_note = q_val.get("nhan_xet", "") if isinstance(q_val, dict) else ""
                rubric_item = scoring_matrix.get(ma_de, {}).get("essay", {}).get(q_key, {})
                max_s = float(rubric_item.get("max_score", 0.625))
                res_val = rubric_item.get("result") or rubric_item.get("results") or ""
                if isinstance(res_val, list):
                    res_str = "; ".join(str(x) for x in res_val)
                else:
                    res_str = str(res_val)
                desc_str = rubric_item.get("description", "")
                rubric_display = f"Đáp số: {res_str} | Hướng dẫn: {desc_str}" if desc_str else f"Đáp số: {res_str}"

                if q_score >= max_s - 1e-4:
                    note_with_status = f"+{q_score:g}đ"
                elif q_score > 0:
                    note_with_status = f"[ĐÚNG 1 PHẦN - +{q_score:g}đ] {q_note}" if q_note else f"+{q_score:g}đ"
                else:
                    note_with_status = f"[SAI - 0đ] {q_note}" if q_note else "Sai (0đ)"

                essay_review_details[q_key] = {
                    "ocr_text": note_with_status,
                    "rubric_str": rubric_display,
                    "awarded_score": q_score,
                    "duyet_score": q_score,
                    "score": q_score,
                    "score_duyet": q_score,
                    "max_score": max_s,
                    "ocr_recognized": note_with_status,
                    "status": f"+{q_score:g}đ" if q_score >= max_s - 1e-4 else ("Đúng một phần" if q_score > 0 else "Chưa đúng"),
                    "rubric_desc": rubric_item.get("description", "")
                }

            ans_key = scoring_matrix.get(ma_de, {}).get("mcq", {}).get("answers", {})
            tn_student_str = " | ".join([f"{k}:{v}" for k, v in sorted(mcq_answers.items())])
            tn_rubric_str = " | ".join([f"{k}:{v[0] if isinstance(v, (list, tuple)) else v}" for k, v in sorted(ans_key.items())])
            tn_correct_count = sum(1 for q_k, q_ans in ans_key.items() if check_mcq_answer_match(mcq_answers.get(q_k, ""), q_ans))
            tn_details_str = f"Đúng {tn_correct_count}/{len(ans_key)} câu"

            ten_rut_gon = g_res.get("ten_rut_gon") or self.gemini_grader._normalize_short_name(name)

            review_rec = {
                "stt": idx + 1,
                "name": name,
                "ten_rut_gon": ten_rut_gon,
                "ma_de": ma_de,
                "front_page": front_p_num,
                "back_page": back_p_num,
                "tn_student_str": tn_student_str,
                "tn_rubric_str": tn_rubric_str,
                "tn_details_str": tn_details_str,
                "mcq_score": mcq_score,
                "mcq_score_duyet": mcq_score,
                "essay_details": essay_review_details,
                "essay_total_score": essay_total_score,
                "essay_total_score_duyet": essay_total_score,
                "total_score": total_score,
                "total_score_duyet": total_score,
                "comment": comment_text,
                "comment_duyet": comment_text,
                "error_notes": ""
            }
            review_records.append(review_rec)

        self.log("\n" + "=" * 70)
        self.log(" [CHẤM ĐIỂM AI VÀ XUẤT FILE JSON THÀNH CÔNG]")
        self.log(f" -> File JSON kết quả: {cache_file}")
        self.log("-" * 70)
        self.log(" 💡 HƯỚNG DẪN BƯỚC TIẾP THEO:")
        self.log(f" 1. Xem và chỉnh sửa trực tiếp (nếu cần) tại: {cache_file}")
        self.log(" 2. Chạy lệnh sau để hệ thống dập điểm và xuất bài PDF học sinh:")
        self.log(f"    python cham_thi_offline.py --buoi \"{self.buoi_dir}\" --action apply")
        self.log("=" * 70)
        return cache_file

    def _stamp_single_student(
        self,
        idx: int,
        g_res: dict,
        task: dict,
        scoring_matrix: dict,
        layout_cfg: dict,
        mcq_positions: dict,
        bg_temp_dir: str,
        name_counts: dict,
        name_lock,
        total_count: int,
        use_latex: bool = True
    ) -> dict:
        """Dập điểm và xuất file PDF/TeX riêng cho 1 học sinh (Hỗ trợ gọi song song đa luồng)."""
        p_a_num = task["p_a_num"]
        p_b_num = task["p_b_num"]
        img_a = task["img_a"]
        img_b = task["img_b"]

        trang_truoc_val = g_res.get("trang_truoc", 1)
        if trang_truoc_val == 2:
            front_p_num, back_p_num = p_b_num, p_a_num
            front_img, back_img = img_b, img_a
        else:
            front_p_num, back_p_num = p_a_num, p_b_num
            front_img, back_img = img_a, img_b

        paper_name = str(g_res.get("ho_va_ten_chuan") or g_res.get("ho_va_ten") or "").replace(",", "").strip()
        name = paper_name or f"Học sinh {idx + 1}"

        ma_de = str(g_res.get("ma_de", "101")).strip()
        essay_st = g_res.get("tu_luan", {}) if isinstance(g_res.get("tu_luan"), dict) else {}
        has_rl = any(k.startswith(("bài_1", "bài_2", "bai_1", "bai_2")) for k in essay_st)
        if has_rl and not ma_de.startswith(("RL_", "CB_")):
            if f"RL_{ma_de}" in scoring_matrix:
                ma_de = f"RL_{ma_de}"

        if ma_de not in scoring_matrix:
            for cand in [f"RL_{ma_de}", f"CB_{ma_de}", f"10{ma_de}", ma_de.replace("10", ""), f"0{ma_de}", re.sub(r'\D', '', ma_de)]:
                if cand in scoring_matrix:
                    ma_de = cand
                    break

        mcq_data = g_res.get("trac_nghiem", {})
        mcq_st = mcq_data.get("dap_an", {}) if isinstance(mcq_data, dict) else {}
        rubric_sc = scoring_matrix.get(ma_de, {})
        mcq_rub = rubric_sc.get("mcq", {}).get("answers", {})
        mcq_score = compute_mcq_score(mcq_st, rubric_sc.get("mcq", {}))

        essay_st_raw = g_res.get("tu_luan", {}) if isinstance(g_res.get("tu_luan"), dict) else {}
        if trang_truoc_val == 2:
            essay_st = {}
            for qk, qv in essay_st_raw.items():
                if isinstance(qv, dict):
                    qv_copy = dict(qv)
                    t_old = qv_copy.get("trang")
                    if t_old in (1, "1"):
                        qv_copy["trang"] = 2
                    elif t_old in (2, "2"):
                        qv_copy["trang"] = 1
                    essay_st[qk] = qv_copy
                else:
                    essay_st[qk] = qv
        else:
            essay_st = essay_st_raw
        essay_rub = rubric_sc.get("essay", {})
        essay_score = round(sum(float(q_val.get("diem", 0.0)) for q_val in essay_st.values() if isinstance(q_val, dict)), 4)
        total_score = round(mcq_score + essay_score, 4)
        if "trac_nghiem" in g_res and isinstance(g_res["trac_nghiem"], dict):
            g_res["trac_nghiem"]["diem"] = mcq_score
        g_res["tong_diem"] = total_score
        g_res["tong_diem_tu_luan"] = essay_score
        comment = g_res.get("loi_phe_su_pham", "")

        # Đặt tên file theo chuẩn: ưu tiên 2 từ cuối do Gemini nhận diện
        ten_rut_gon = g_res.get("ten_rut_gon") or self.gemini_grader._normalize_short_name(name)
        if ten_rut_gon:
            score_val = float(total_score)
            score_part = str(int(score_val)) if score_val == int(score_val) else str(score_val)
            base_fname = f"{ten_rut_gon}_{score_part}.pdf"
        else:
            base_fname = format_student_filename(name, total_score)

        with name_lock:
            name_key = base_fname.lower()
            name_counts[name_key] = name_counts.get(name_key, 0) + 1
            if name_counts[name_key] > 1:
                pfx, ext = os.path.splitext(base_fname)
                student_fname = f"{pfx}_{name_counts[name_key]}{ext}"
            else:
                student_fname = base_fname

        student_pdf_path = os.path.join(self.pdf_dir, student_fname)
        student_base = os.path.splitext(student_fname)[0]

        if use_latex:
            f_bg = os.path.join(bg_temp_dir, f"{student_base}_p1.jpg")
            b_bg = os.path.join(bg_temp_dir, f"{student_base}_p2.jpg")
            front_img.convert("RGB").save(f_bg, format="JPEG", quality=85, optimize=True)
            back_img.convert("RGB").save(b_bg, format="JPEG", quality=85, optimize=True)

            student_tex_path = os.path.join(self.tex_dir, f"{student_base}.tex")
            st_mcq_positions = mcq_positions or layout_cfg.get("mcq_positions")
            self.latex_engine.generate_student_tex(
                name=name,
                ma_de=ma_de,
                score=total_score,
                comment=comment,
                mcq_student=mcq_st,
                mcq_rubric=mcq_rub,
                essay_data=essay_st,
                front_bg_path=f_bg,
                back_bg_path=b_bg,
                out_tex_path=student_tex_path,
                mcq_positions=st_mcq_positions,
                layout_cfg=layout_cfg
            )

            t0 = time.perf_counter()
            ok = self.latex_engine.compile_tex(student_tex_path, student_pdf_path)
            elapsed = time.perf_counter() - t0
            if ok:
                ma_hs_val = g_res.get("ma_hoc_sinh_chuan") or g_res.get("ma_hoc_sinh") or ""
                self.log(f"    [{idx+1}/{total_count}] Đã xuất bản XeLaTeX: {student_fname} ({elapsed:.1f}s)")
                return {"idx": idx, "name": name, "ma_hs": ma_hs_val, "fname": student_fname, "pdf": student_pdf_path, "ok": True, "score": total_score, "ma_de": ma_de}
            else:
                self.log(f"    [!] Lỗi biên dịch XeLaTeX cho {student_fname}. Fallback sang PyMuPDF...")

        # Động cơ PyMuPDF Vector hoặc Fallback
        try:
            temp_doc = pymupdf.open()
            src_doc = pymupdf.open(self.submission_pdf)
            if front_p_num and 1 <= front_p_num <= len(src_doc):
                temp_doc.insert_pdf(src_doc, from_page=front_p_num - 1, to_page=front_p_num - 1)
            else:
                temp_doc.new_page(width=595, height=842)
            if back_p_num and 1 <= back_p_num <= len(src_doc):
                temp_doc.insert_pdf(src_doc, from_page=back_p_num - 1, to_page=back_p_num - 1)
            else:
                temp_doc.new_page(width=595, height=842)
            src_doc.close()

            f_layout = self.pdf_proc.detect_front_page_layout(front_img)
            b_layout = self.pdf_proc.detect_back_page_layout(back_img)
            self.pdf_proc.stamp_question_badges(
                page_front=temp_doc[0],
                page_back=temp_doc[1],
                front_layout=f_layout,
                back_layout=b_layout,
                mcq_student=mcq_st,
                mcq_rubric=mcq_rub,
                essay_data=essay_st,
                essay_rubric=essay_rub
            )
            s_box = f_layout.get("score_box")
            c_box = f_layout.get("comment_box")
            dyn_s = pymupdf.Rect(s_box[0]/self.pdf_proc.zoom, s_box[1]/self.pdf_proc.zoom, (s_box[0]+s_box[2])/self.pdf_proc.zoom, (s_box[1]+s_box[3])/self.pdf_proc.zoom) if s_box else None
            dyn_c = pymupdf.Rect(c_box[0]/self.pdf_proc.zoom, c_box[1]/self.pdf_proc.zoom, (c_box[0]+c_box[2])/self.pdf_proc.zoom, (c_box[1]+c_box[3])/self.pdf_proc.zoom) if c_box else None
            self.pdf_proc.stamp_score_and_comment(
                page=temp_doc[0],
                score=total_score,
                comment=comment,
                layout_cfg=layout_cfg,
                dynamic_score_rect=dyn_s,
                dynamic_comment_rect=dyn_c,
                ai_boxes=g_res.get("toa_do_khung_tong")
            )
            temp_doc.save(student_pdf_path, garbage=4, deflate=True)
            temp_doc.close()
            ma_hs_val = g_res.get("ma_hoc_sinh_chuan") or g_res.get("ma_hoc_sinh") or ""
            self.log(f"    [{idx+1}/{total_count}] Đã xuất bản PyMuPDF: {student_fname}")
            return {"idx": idx, "name": name, "ma_hs": ma_hs_val, "fname": student_fname, "pdf": student_pdf_path, "ok": True, "score": total_score, "ma_de": ma_de}
        except Exception as err:
            ma_hs_val = g_res.get("ma_hoc_sinh_chuan") or g_res.get("ma_hoc_sinh") or ""
            self.log(f"    [!] Thất bại xuất bản file cho {student_fname}: {err}")
            return {"idx": idx, "name": name, "ma_hs": ma_hs_val, "fname": student_fname, "pdf": student_pdf_path, "ok": False, "score": total_score, "ma_de": ma_de}

    def run_full_pipeline(self):
        """
        CHẾ ĐỘ STREAMING PIPELINE:
        Vừa chấm AI qua Gemini vừa dập điểm XeLaTeX song song theo thời gian thực (Producer-Consumer).
        Ngay khi AI chấm xong bài của học sinh nào, bài đó lập tức được đẩy sang luồng biên dịch XeLaTeX.
        """
        self.log("\n" + "=" * 70)
        self.log(f"[*] QUY TRÌNH CHẤM & DẬP ĐIỂM ĐỒNG THỜI (STREAMING PIPELINE - {self.workers} LUỒNG)")
        self.log("=" * 70)

        doc = pymupdf.open(self.submission_pdf)
        total_pages = len(doc)

        scan_base = os.path.splitext(os.path.basename(self.submission_pdf))[0]
        cache_file = os.path.join(self.ket_qua_dir, f"gemini_cache_{scan_base}.json")
        cache = {}
        if os.path.exists(cache_file):
            try:
                with open(cache_file, "r", encoding="utf-8") as cf:
                    cache = json.load(cf)
            except Exception:
                cache = {}

        # Tự động nạp bản đồ phân trang thông minh
        page_map_file = os.path.join(self.ket_qua_dir, f"page_map_{scan_base}.json")
        page_map = None
        if os.path.exists(page_map_file):
            try:
                with open(page_map_file, "r", encoding="utf-8") as pmf:
                    page_map = json.load(pmf)
                self.log(f"[*] Đã nạp bản đồ phân trang thông minh: {os.path.basename(page_map_file)} ({len(page_map)} trang)")
            except Exception:
                page_map = None

        pairs = smart_pair_exam_pages(doc, page_map=page_map)
        num_students = len(pairs)
        if self.limit:
            pairs = pairs[:self.limit]
            num_students = len(pairs)

        self.log(f"[*] Nhận diện tổng cộng {num_students} bài thi học sinh sau khi ghép cặp thông minh ({total_pages} trang PDF).")
        scoring_matrix = self.config.get("scoring_matrix", {})
        layout_cfg = self.config.get("layout_coordinates", {})

        # Đảm bảo mcq_positions
        mcq_positions = layout_cfg.get("mcq_positions")
        if not mcq_positions:
            pdf_cand = None
            info = self.config.get("exam_info", {}) if self.config else {}
            tmpl = info.get("template_file")
            if tmpl and os.path.exists(os.path.join(self.de_goc_dir, tmpl)):
                pdf_cand = os.path.join(self.de_goc_dir, tmpl)
            if not pdf_cand and os.path.exists(self.de_goc_dir):
                for f in os.listdir(self.de_goc_dir):
                    if f.endswith(".pdf") and not f.startswith("matrix_") and not f.startswith("test_"):
                        pdf_cand = os.path.join(self.de_goc_dir, f)
                        break
            if pdf_cand:
                mcq_positions = auto_detect_mcq_positions(pdf_cand)
                if mcq_positions:
                    self.log(f"[*] Đã tự động nhận diện tọa độ trắc nghiệm (mcq_positions): {os.path.basename(pdf_cand)}")

        # 1. Render và deskew trước toàn bộ các trang ảnh
        self.log(f"[*] Đang nạp các trang scan chuẩn bị chấm...")
        student_tasks = []
        for p_info in pairs:
            idx = p_info["idx"]
            p_f = p_info.get("p_front")
            p_b = p_info.get("p_back")

            if p_f is not None and 1 <= p_f <= total_pages:
                page_a = doc[p_f - 1]
                img_a = self.pdf_proc.render_page(page_a)
                img_a, _ = self.pdf_proc.deskew_image(img_a)
            else:
                img_a = Image.new("RGB", (2480, 3508), (255, 255, 255))

            if p_b is not None and 1 <= p_b <= total_pages:
                page_b = doc[p_b - 1]
                img_b = self.pdf_proc.render_page(page_b)
                img_b, _ = self.pdf_proc.deskew_image(img_b)
            else:
                img_b = Image.new("RGB", (2480, 3508), (255, 255, 255))

            student_tasks.append({
                "idx": idx,
                "p_a_num": p_f if p_f is not None else 0,
                "p_b_num": p_b if p_b is not None else 0,
                "img_a": img_a,
                "img_b": img_b,
                "pair_type": p_info.get("type", "")
            })
        doc.close()

        bg_temp_dir = os.path.join(self.ket_qua_dir, "anh_bai_thi")
        os.makedirs(bg_temp_dir, exist_ok=True)
        os.makedirs(self.pdf_dir, exist_ok=True)
        os.makedirs(self.tex_dir, exist_ok=True)

        cache_lock = threading.Lock()
        name_lock = threading.Lock()
        name_counts = {}
        completed_ai = 0
        to_call_count = sum(1 for t in student_tasks if str(t["idx"]) not in cache)

        class_roster = [s for s in self.students if s.get("Họ và tên")]

        use_latex = (self.engine == "latex") and self.latex_engine.is_available()
        if use_latex:
            self.log(f"[*] Động cơ dập điểm: XeLaTeX (Patrick Hand + TikZ) đa luồng.")
        else:
            self.log(f"[*] Động cơ dập điểm: Vector PyMuPDF (siêu tốc).")

        stamp_workers = min(self.workers, max(1, len(student_tasks)))
        ai_workers = min(self.workers, max(1, len(student_tasks)))

        stamp_executor = concurrent.futures.ThreadPoolExecutor(max_workers=stamp_workers)
        stamp_futures = []

        def submit_stamp(idx_val, g_data_val, task_val):
            fut = stamp_executor.submit(
                self._stamp_single_student,
                idx=idx_val,
                g_res=g_data_val,
                task=task_val,
                scoring_matrix=scoring_matrix,
                layout_cfg=layout_cfg,
                mcq_positions=mcq_positions,
                bg_temp_dir=bg_temp_dir,
                name_counts=name_counts,
                name_lock=name_lock,
                total_count=num_students,
                use_latex=use_latex
            )
            stamp_futures.append(fut)

        # 2. Xử lý các bài đã có trong cache: Đẩy ngay sang luồng dập điểm
        tasks_to_grade = []
        for task in student_tasks:
            cache_key = str(task["idx"])
            if cache_key in cache:
                g_res = cache[cache_key]
                s_name = g_res.get('ho_va_ten_chuan') or g_res.get('ho_va_ten', f"Học sinh {task['idx']+1}")
                self.log(f" -> [Đã có cache] {s_name} | Mã đề {g_res.get('ma_de')} | Điểm: {g_res.get('tong_diem')}đ -> Đẩy sang dập điểm ngay...")
                submit_stamp(task["idx"], g_res, task)
            else:
                tasks_to_grade.append(task)

        # 3. Chấm AI cho các bài chưa có cache & Pipeline ngay sang dập điểm khi AI trả về
        if tasks_to_grade:
            self.log(f"[*] Kích hoạt {ai_workers} luồng Gemini AI chấm bài song song kết hợp Pipeline dập điểm...")

            def ai_grade_worker(task):
                nonlocal completed_ai
                idx = task["idx"]
                cache_key = str(idx)

                self.log(f" -> Đang gửi Gemini chấm bài: Bài {idx+1} (Trang {task['p_a_num']}, {task['p_b_num']})...")
                try:
                    g_res = self.gemini_grader.grade_student(
                        front_img=task["img_a"],
                        back_img=task["img_b"],
                        scoring_matrix=scoring_matrix,
                        roster_name=None,
                        class_roster=class_roster
                    )
                except Exception as ex:
                    self.log(f" [!] LỖI CHẤM BÀI {idx+1}: {ex}")
                    return

                with cache_lock:
                    cache[cache_key] = g_res
                    completed_ai += 1
                    try:
                        with open(cache_file, "w", encoding="utf-8") as cf:
                            json.dump(cache, cf, ensure_ascii=False, indent=2)
                    except Exception as ex:
                        self.log(f" [!] Cảnh báo không ghi được cache: {ex}")
                    s_name = g_res.get('ho_va_ten_chuan') or g_res.get('ho_va_ten', f'Học sinh {idx+1}')
                    self.log(f" -> [{completed_ai}/{to_call_count}] AI hoàn tất: {s_name} | Mã đề {g_res.get('ma_de')} | Điểm: {g_res.get('tong_diem')}đ -> Đẩy sang dập điểm ngay!")
                    # ĐẨY NGAY VÀO LUỒNG DẬP ĐIỂM
                    submit_stamp(idx, g_res, task)

            with concurrent.futures.ThreadPoolExecutor(max_workers=ai_workers) as ai_executor:
                ai_futures = [ai_executor.submit(ai_grade_worker, t) for t in tasks_to_grade]
                concurrent.futures.wait(ai_futures)

        # 4. Đợi toàn bộ các tác vụ dập điểm hoàn tất
        concurrent.futures.wait(stamp_futures)
        stamp_executor.shutdown(wait=True)

        # Tự động dọn dẹp thư mục ảnh nền tạm để giải phóng dung lượng
        if os.path.exists(bg_temp_dir):
            try:
                shutil.rmtree(bg_temp_dir, ignore_errors=True)
                self.log(f"[*] Đã tự động dọn dẹp thư mục ảnh nền tạm: {os.path.basename(bg_temp_dir)}")
            except Exception:
                pass

        stamp_results = []
        for fut in stamp_futures:
            try:
                res = fut.result()
                if res:
                    stamp_results.append(res)
            except Exception:
                pass
        self._export_summary_table(stamp_results, cache, cache_file)

        self.log("\n" + "=" * 70)
        self.log(" [HOÀN TẤT TOÀN BỘ QUY TRÌNH CHẤM & DẬP ĐIỂM SONG SONG]")
        self.log(f" -> File JSON kết quả: {cache_file}")
        self.log(f" -> 📁 File PDF riêng từng học sinh: {self.pdf_dir}")
        self.log(f" -> 📁 File TeX riêng từng học sinh: {self.tex_dir}")
        self.log("=" * 70)
        return self.pdf_dir

    def run_apply(self):
        """
        BƯỚC 3: Đọc dữ liệu trực tiếp từ file JSON kết quả,
        tiến hành đóng dấu điểm + nhận xét sư phạm và tách riêng PDF học sinh.
        """
        self.log("\n" + "=" * 70)
        self.log("[*] BƯỚC 3: DẬP ĐIỂM & XUẤT CÁC FILE PDF BÀI CHẤM TỪ FILE JSON")
        self.log("=" * 70)

        scan_base = os.path.splitext(os.path.basename(self.submission_pdf))[0]
        cache_file = os.path.join(self.ket_qua_dir, f"gemini_cache_{scan_base}.json")
        gemini_cache = {}
        if os.path.exists(cache_file):
            try:
                with open(cache_file, "r", encoding="utf-8") as cf:
                    gemini_cache = json.load(cf)
            except Exception:
                gemini_cache = {}

        if not gemini_cache:
            raise FileNotFoundError(
                f"Không tìm thấy file kết quả chấm tại {cache_file}.\n"
                f"Vui lòng chạy bước chấm bài trước: python cham_thi_offline.py --buoi \"{self.buoi_dir}\" --action review"
            )

        self.log(f"[*] Đang nạp dữ liệu trực tiếp từ file JSON: {os.path.basename(cache_file)}...")
        doc = pymupdf.open(self.submission_pdf)
        total_pages = len(doc)
        num_students = total_pages // 2
        if self.limit:
            num_students = min(num_students, self.limit)

        self.log(f"[*] Nạp {num_students} bài thi học sinh ({total_pages} trang PDF)...")
        scoring_matrix = self.config.get("scoring_matrix", {})
        layout_cfg = self.config.get("layout_coordinates", {})

        mcq_positions = layout_cfg.get("mcq_positions")
        if not mcq_positions:
            pdf_cand = None
            info = self.config.get("exam_info", {}) if self.config else {}
            tmpl = info.get("template_file")
            if tmpl and os.path.exists(os.path.join(self.de_goc_dir, tmpl)):
                pdf_cand = os.path.join(self.de_goc_dir, tmpl)
            if not pdf_cand and os.path.exists(self.de_goc_dir):
                for f in os.listdir(self.de_goc_dir):
                    if f.endswith(".pdf") and not f.startswith("matrix_") and not f.startswith("test_"):
                        pdf_cand = os.path.join(self.de_goc_dir, f)
                        break
            if pdf_cand:
                mcq_positions = auto_detect_mcq_positions(pdf_cand)
                if mcq_positions:
                    self.log(f"[*] Đã tự động nhận diện tọa độ trắc nghiệm: {os.path.basename(pdf_cand)}")

        student_tasks = []
        for idx in range(num_students):
            p_a_num = 2 * idx + 1
            p_b_num = 2 * idx + 2
            page_a = doc[p_a_num - 1]
            page_b = doc[p_b_num - 1]

            img_a = self.pdf_proc.render_page(page_a)
            img_b = self.pdf_proc.render_page(page_b)
            img_a, _ = self.pdf_proc.deskew_image(img_a)
            img_b, _ = self.pdf_proc.deskew_image(img_b)

            student_tasks.append({
                "idx": idx,
                "p_a_num": p_a_num,
                "p_b_num": p_b_num,
                "img_a": img_a,
                "img_b": img_b
            })
        doc.close()

        bg_temp_dir = os.path.join(self.ket_qua_dir, "anh_bai_thi")
        os.makedirs(bg_temp_dir, exist_ok=True)
        os.makedirs(self.pdf_dir, exist_ok=True)
        os.makedirs(self.tex_dir, exist_ok=True)

        name_lock = threading.Lock()
        name_counts = {}
        use_latex = (self.engine == "latex") and self.latex_engine.is_available()
        if use_latex:
            self.log("[*] KÍCH HOẠT CHẾ ĐỘ LATEX OVERLAY (XeLaTeX + TikZ + tcolorbox) - THẨM MỸ CAO CẤP.")
            self.log(f"    -> Tối ưu: Nền JPEG nén & Biên dịch XeLaTeX đa luồng song song (Workers: {self.workers}).")
        else:
            self.log("[*] KÍCH HOẠT CHẾ ĐỘ DẬP ĐIỂM VECTOR PYMUPDF (Siêu tốc ~0.5s).")

        def _worker_stamp(t):
            idx = t["idx"]
            g_data = gemini_cache.get(str(idx), {})
            return self._stamp_single_student(
                idx=idx,
                g_res=g_data,
                task=t,
                scoring_matrix=scoring_matrix,
                layout_cfg=layout_cfg,
                mcq_positions=mcq_positions,
                bg_temp_dir=bg_temp_dir,
                name_counts=name_counts,
                name_lock=name_lock,
                total_count=num_students,
                use_latex=use_latex
            )

        max_w = min(self.workers, len(student_tasks)) if student_tasks else 1
        stamp_results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_w) as executor:
            stamp_results = list(executor.map(_worker_stamp, student_tasks))

        # Tự động dọn dẹp thư mục ảnh nền tạm để giải phóng dung lượng
        if os.path.exists(bg_temp_dir):
            try:
                shutil.rmtree(bg_temp_dir, ignore_errors=True)
                self.log(f"[*] Đã tự động dọn dẹp thư mục ảnh nền tạm: {os.path.basename(bg_temp_dir)}")
            except Exception:
                pass

        self._export_summary_table(stamp_results, gemini_cache, cache_file)

        self.log("\n" + "=" * 70)
        self.log(" [HOÀN TẤT DẬP ĐIỂM & XUẤT CÁC FILE PDF BÀI CHẤM]")
        self.log(f" -> Đã tách riêng {num_students} bài thi học sinh tại:")
        self.log(f"    📁 File PDF riêng: {self.pdf_dir}")
        self.log(f"    📁 File TeX riêng: {self.tex_dir}")
        self.log("=" * 70)
        return self.pdf_dir

    def _export_summary_table(self, stamp_results: list, cache: dict, cache_file: str):
        """Tự động xuất file BANG_DIEM.md và in báo cáo tóm tắt tinh gọn ra màn hình ngay sau khi chấm xong."""
        if not stamp_results:
            return
        valid_results = [r for r in stamp_results if r and isinstance(r, dict)]
        if not valid_results:
            return
        valid_results.sort(key=lambda x: x.get("idx", 0))

        # Cập nhật pdf_file và tong_diem_final vào cache
        if cache and cache_file:
            for res in valid_results:
                c_key = str(res.get("idx", 0))
                if c_key in cache and isinstance(cache[c_key], dict):
                    cache[c_key]["pdf_file"] = res.get("fname", "")
                    if "score" in res:
                        cache[c_key]["tong_diem_final"] = res["score"]
            try:
                with open(cache_file, "w", encoding="utf-8") as cf:
                    json.dump(cache, cf, ensure_ascii=False, indent=2)
            except Exception:
                pass

        exam_info = self.config.get("exam_info", {}) if isinstance(self.config, dict) else {}
        sub_name = exam_info.get("subject", "Toán")
        period_name = exam_info.get("period", "")
        scan_name = os.path.basename(self.submission_pdf) if self.submission_pdf else ""

        has_ma_hs = any(r.get("ma_hs") for r in valid_results)
        if has_ma_hs:
            table_header = [
                "| STT | Mã HS | Họ và Tên | Mã đề | Điểm tổng | File PDF bài chấm |",
                "| :---: | :---: | :--- | :---: | :---: | :--- |"
            ]
        else:
            table_header = [
                "| STT | Họ và Tên | Mã đề | Điểm tổng | File PDF bài chấm |",
                "| :---: | :--- | :---: | :---: | :--- |"
            ]

        lines = [
            f"# BẢNG ĐIỂM CHI TIẾT - {sub_name} - {period_name}",
            f"- **File scan:** `{scan_name}`",
            f"- **Thư mục PDF bài chấm:** `{self.pdf_dir}`",
            "",
            *table_header
        ]

        scores = []
        for i, res in enumerate(valid_results, 1):
            name = res.get("name", f"Học sinh {i}")
            ma_hs = res.get("ma_hs", "")
            ma_de = res.get("ma_de", "N/A")
            score = res.get("score", 0.0)
            try:
                scores.append(float(score))
            except Exception:
                pass
            fname = res.get("fname", "")
            abs_pdf = os.path.abspath(res.get("pdf", os.path.join(self.pdf_dir, fname)))
            file_url = "file:///" + abs_pdf.replace("\\", "/").replace(" ", "%20")
            if has_ma_hs:
                lines.append(f"| {i} | `{ma_hs}` | **{name}** | {ma_de} | **{score}** | [{fname}]({file_url}) |")
            else:
                lines.append(f"| {i} | **{name}** | {ma_de} | **{score}** | [{fname}]({file_url}) |")

        table_content = "\n".join(lines)
        bang_diem_path = os.path.join(self.ket_qua_dir, "BANG_DIEM.md")
        try:
            with open(bang_diem_path, "w", encoding="utf-8") as bf:
                bf.write(table_content)
            self.log(f"\n[V] ĐÃ TỰ ĐỘNG LƯU BẢNG ĐIỂM: {bang_diem_path}")
        except Exception as e:
            self.log(f" [!] Không ghi được BANG_DIEM.md: {e}")

        # TỰ ĐỘNG HỌC MÃ HS: Nếu buổi đầu tiên học sinh bắt đầu ghi Ma_HS lên giấy mà CSV chưa có, tự lưu vào danh_sach_*.csv
        if getattr(self, "roster_csv_path", None):
            try:
                from src.student_id import auto_learn_ids_to_roster_csv
                learned_pairs = [
                    (r.get("name", ""), r.get("ma_hs", ""))
                    for r in valid_results
                    if r.get("name") and r.get("ma_hs")
                ]
                newly = auto_learn_ids_to_roster_csv(self.roster_csv_path, learned_pairs)
                if newly:
                    rel_csv = os.path.relpath(self.roster_csv_path, self.repo_root) if hasattr(self, "repo_root") else self.roster_csv_path
                    self.log(f"[*] 🧠 Đã tự động học & lưu {len(newly)} Mã HS mới vào danh sách lớp: {rel_csv}")
            except Exception as le:
                self.log(f" [!] Cảnh báo tự động học Mã HS: {le}")

        # BƯỚC CUỐI BẮT BUỘC: Đồng bộ sang Google Drive (Năm học/Tuần/Khối/Nhóm lớp_Buổi) & xuất link chia sẻ
        drive_url_line = ""
        cleanup_line = ""
        display_pdf_dir = self.pdf_dir
        if "chua_ro_lop" in scan_name.lower():
            self.log(" [!] Bỏ qua đồng bộ Google Drive vì bài chưa xác định lớp (CHUA_RO_LOP).")
        else:
            try:
                from src.drive_sync import sync_graded_folder_to_drive, format_drive_status_lines, cleanup_local_after_drive_sync
                d_res = sync_graded_folder_to_drive(
                    pdf_dir=self.pdf_dir,
                    bang_diem_md=bang_diem_path,
                    source_path=self.buoi_dir,
                    exam_info=exam_info,
                    scan_name=scan_name,
                    share_anyone=True,
                    wait_sync_sec=0
                )
                drive_url_line = format_drive_status_lines(d_res)
                if not getattr(self, "keep_local", False):
                    c_res = cleanup_local_after_drive_sync(
                        d_res=d_res,
                        pdf_dir=self.pdf_dir,
                        tex_dir=self.tex_dir,
                        bg_temp_dir=os.path.join(self.ket_qua_dir, "anh_bai_thi"),
                        scan_pdf=self.submission_pdf,
                        delete_scan=True,
                        bang_diem_md=bang_diem_path
                    )
                    if c_res.get("cleaned"):
                        display_pdf_dir = d_res.get("local_dest") or self.pdf_dir
                        cleanup_line = f" -> 🧹 Đã tự động dọn {c_res['removed_files']} file nặng cục bộ ({c_res['freed_mb']} MB) sau khi đồng bộ an toàn lên Google Drive.\n"
                    else:
                        cleanup_line = f" -> [!] Giữ lại file cục bộ do chưa xác minh dọn được: {c_res.get('reason', '')}\n"
            except Exception as de:
                self.log(f" [!] Đồng bộ Google Drive chưa hoàn tất: {de}")

        # Thống kê nhanh và in tóm tắt siêu tinh gọn (không tràn màn hình)
        avg_score = round(sum(scores) / len(scores), 2) if scores else 0.0
        max_score = max(scores) if scores else 0.0
        min_score = min(scores) if scores else 0.0
        pdf_dir_url = "file:///" + os.path.abspath(display_pdf_dir).replace("\\", "/").replace(" ", "%20")
        bang_diem_url = "file:///" + os.path.abspath(bang_diem_path).replace("\\", "/").replace(" ", "%20")

        summary_brief = (
            "\n" + ("=" * 70) + "\n"
            f" [BÁO CÁO KẾT QUẢ CHẤM THI SIÊU TINH GỌN]\n"
            f" -> Khối/Môn: {sub_name} | {period_name}\n"
            f" -> Tổng số bài: {len(valid_results)} bài | Điểm cao nhất: {max_score}đ | Thấp nhất: {min_score}đ | Trung bình: {avg_score}đ\n"
            f" -> 📁 Thư mục toàn bộ PDF bài chấm: {pdf_dir_url}\n"
            f" -> 📄 Chi tiết bảng điểm: {bang_diem_url}\n"
            f"{drive_url_line}"
            f"{cleanup_line}"
            + ("=" * 70) + "\n"
        )
        self.log(summary_brief)

    def run_drive_sync(self):
        """BƯỚC 4: Đồng bộ toàn bộ PDF bài chấm + 00_BANG_DIEM.pdf sang Google Drive và xuất link chia sẻ."""
        if not os.path.isdir(self.pdf_dir):
            raise FileNotFoundError(f"Chưa có thư mục PDF bài chấm để đồng bộ Drive: {self.pdf_dir}")
        from src.drive_sync import sync_graded_folder_to_drive, format_drive_status_lines, cleanup_local_after_drive_sync
        exam_info = self.config.get("exam_info", {}) if isinstance(self.config, dict) else {}
        scan_name = os.path.basename(self.submission_pdf) if self.submission_pdf else ""
        bang_diem_path = os.path.join(self.ket_qua_dir, "BANG_DIEM.md")
        d_res = sync_graded_folder_to_drive(
            pdf_dir=self.pdf_dir,
            bang_diem_md=bang_diem_path if os.path.exists(bang_diem_path) else None,
            source_path=self.buoi_dir,
            exam_info=exam_info,
            scan_name=scan_name,
            share_anyone=True,
            wait_sync_sec=0
        )
        cleanup_msg = ""
        if not getattr(self, "keep_local", False):
            c_res = cleanup_local_after_drive_sync(
                d_res=d_res,
                pdf_dir=self.pdf_dir,
                tex_dir=self.tex_dir,
                bg_temp_dir=os.path.join(self.ket_qua_dir, "anh_bai_thi"),
                scan_pdf=self.submission_pdf,
                delete_scan=True,
                bang_diem_md=bang_diem_path if os.path.exists(bang_diem_path) else None
            )
            if c_res.get("cleaned"):
                cleanup_msg = f"\n -> 🧹 Đã tự động dọn {c_res['removed_files']} file nặng cục bộ ({c_res['freed_mb']} MB) sau khi đồng bộ Drive."
        self.log("\n" + "=" * 70)
        self.log(" [BƯỚC 4: ĐỒNG BỘ GOOGLE DRIVE & XUẤT LINK CHIA SẺ]")
        self.log(format_drive_status_lines(d_res).rstrip() + cleanup_msg)
        self.log("=" * 70)
        return d_res

    def run_grading(self, action: str = "full"):
        """Điều phối hành động: 'review', 'apply', 'drive' hoặc 'full' (Streaming Pipeline vừa chấm vừa dập + xuất Drive)."""
        if action == "full":
            return self.run_full_pipeline()
        elif action == "apply":
            return self.run_apply()
        elif action == "drive":
            return self.run_drive_sync()
        else: # review
            return self.run_review()

def find_all_sessions(root_dir: str, target_lop: str = None) -> list:
    """Quét và tìm tất cả các thư mục buổi thi có chứa file scan PDF."""
    sessions = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        if os.path.basename(dirpath) == "file_scan":
            pdfs = [f for f in filenames if f.endswith(".pdf")]
            if pdfs:
                session_dir = os.path.dirname(dirpath)
                if target_lop:
                    if target_lop.lower() in session_dir.lower():
                        sessions.append(session_dir)
                else:
                    sessions.append(session_dir)
    return sorted(sessions)

def main():
    parser = argparse.ArgumentParser(description="Hệ thống chấm bài tự luận & trắc nghiệm tự động (Gemini Multimodal AI + PyMuPDF)")
    parser.add_argument("--buoi", type=str, default=None, help="Đường dẫn thư mục buổi thi cụ thể (ví dụ: QuanLyChamThi/LOP_9/Tuan_03/Buoi_02)")
    parser.add_argument("--lop", type=str, default=None, help="Chấm hàng loạt tất cả buổi thi của một khối lớp (ví dụ: LOP_9)")
    parser.add_argument("--all", action="store_true", help="Chấm hàng loạt tất cả buổi thi trong toàn bộ hệ thống QuanLyChamThi")
    parser.add_argument("--dpi", type=int, default=200, help="Độ phân giải render trang PDF (DPI)")
    parser.add_argument("--limit", type=int, default=None, help="Giới hạn số học sinh để chạy thử nghiệm nhanh")
    parser.add_argument("--action", type=str, choices=["review", "apply", "full", "matrix", "drive"], default="full",
                        help="Hành động: 'full' (chấm, xuất PDF & đồng bộ Drive), 'review' (quét xuất JSON), 'apply' (dập điểm & đồng bộ Drive), 'matrix' (tạo ma trận barem JSON ở Bước 1), 'drive' (đồng bộ Drive & xuất link ở Bước 4)")
    parser.add_argument("--workers", type=int, default=4, help="Số luồng chấm song song qua Gemini API (mặc định: 4)")
    parser.add_argument("--provider", type=str, choices=["gemini", "apivn", "openai", "auto"], default=None,
                        help="Nhà cung cấp AI: 'apivn' (APIVN Gateway), 'gemini' (Google GenAI gốc)")
    parser.add_argument("--model", type=str, default=None, help="Mô hình AI sử dụng để chấm (mặc định: lấy từ OPENAI_MODEL hoặc GEMINI_MODEL trong .env)")
    parser.add_argument("--thinking-budget", type=int, default=None, help="Giới hạn số token suy luận (thinking budget) của Gemini để tối ưu chi phí (mặc định: lấy từ GEMINI_THINKING_BUDGET trong .env hoặc 0)")
    parser.add_argument("--scan", type=str, default=None, help="Chỉ định trực tiếp file scan PDF cụ thể cần chấm")
    parser.add_argument("--engine", type=str, choices=["latex", "pymupdf"], default="latex",
                        help="Động cơ dập điểm: 'latex' (XeLaTeX thẩm mỹ cao cấp) hoặc 'pymupdf' (vector siêu tốc 0.5s)")
    parser.add_argument("--pymupdf", action="store_true", help="Viết tắt cho --engine pymupdf (dập điểm vector PyMuPDF tức thì)")
    parser.add_argument("--apply", action="store_true", help="Viết tắt cho --action apply")
    parser.add_argument("--review", action="store_true", help="Viết tắt cho --action review")
    parser.add_argument("--full", action="store_true", help="Viết tắt cho --action full")
    parser.add_argument("--matrix", action="store_true", help="Viết tắt cho --action matrix (Bước 1)")
    parser.add_argument("--drive", action="store_true", help="Viết tắt cho --action drive (Bước 4 - Đồng bộ Drive & xuất link)")
    parser.add_argument("--keep-local", action="store_true", help="Giữ lại các file PDF/TeX/file_scan cục bộ sau khi đồng bộ Google Drive (mặc định sẽ tự động xóa để tiết kiệm ổ cứng)")
    args = parser.parse_args()

    repo_root = os.path.dirname(os.path.abspath(__file__))
    base_search_dir = os.path.join(repo_root, "QuanLyChamThi")

    # Xác định action
    action = args.action
    if args.apply:
        action = "apply"
    elif args.review:
        action = "review"
    elif args.full:
        action = "full"
    elif args.matrix:
        action = "matrix"
    elif args.drive:
        action = "drive"

    sessions_to_run = []
    if args.scan and not args.buoi:
        abs_scan = os.path.abspath(args.scan)
        cand_buoi = os.path.dirname(os.path.dirname(abs_scan))
        sessions_to_run.append(cand_buoi)
    elif args.buoi:
        sessions_to_run.append(args.buoi)
    elif args.lop:
        sessions_to_run = find_all_sessions(base_search_dir, target_lop=args.lop)
        print(f"[*] Tìm thấy {len(sessions_to_run)} buổi thi có file scan cho khối {args.lop}.")
    elif args.all:
        sessions_to_run = find_all_sessions(base_search_dir)
        print(f"[*] Tìm thấy {len(sessions_to_run)} buổi thi có file scan trong hệ thống.")
    else:
        default_sample = "QuanLyChamThi/LOP_9/Tuan_03/Buoi_02"
        sessions_to_run.append(default_sample)

    if not sessions_to_run:
        print("[!] Không tìm thấy buổi thi nào hợp lệ để chấm.")
        return

    total_start = time.perf_counter()
    for s_idx, session_path in enumerate(sessions_to_run, start=1):
        print("\n" + "#" * 70)
        print(f" TIẾN TRÌNH [{s_idx}/{len(sessions_to_run)}]: {session_path} (Hành động: {action.upper()})")
        print("#" * 70)
        try:
            if action == "matrix":
                from tao_ma_tran_api import generate_matrix
                de_goc_cand = os.path.join(session_path, "de_goc")
                if not os.path.exists(de_goc_cand):
                    if "de_goc" in session_path or os.path.exists(session_path):
                        de_goc_cand = session_path
                matrix_model = args.model
                generate_matrix(de_goc_cand, model_name=matrix_model, provider=args.provider)
                continue

            pipeline = OfflineGradingPipeline(
                buoi_dir=session_path,
                dpi=args.dpi,
                limit=args.limit,
                workers=args.workers,
                scan_file=args.scan,
                engine="pymupdf" if (args.pymupdf or args.engine == "pymupdf") else "latex",
                thinking_budget=args.thinking_budget,
                model_name=args.model,
                provider=args.provider,
                keep_local=args.keep_local
            )
            pipeline.load_exam_config()
            if action != "drive":
                pipeline.init_ai_grader()
            if action in ["review", "full"]:
                pipeline.load_student_roster()
            pipeline.run_grading(action=action)
        except Exception as e:
            print(f"[!] Gặp lỗi tại buổi thi {session_path}: {e}")
            import traceback
            traceback.print_exc()

    total_elapsed = time.perf_counter() - total_start
    print("\n" + "=" * 70)
    print(f" TẤT CẢ TIẾN TRÌNH HOÀN TẤT TRONG: {total_elapsed:.2f} giây")
    print("=" * 70)

if __name__ == "__main__":
    main()
