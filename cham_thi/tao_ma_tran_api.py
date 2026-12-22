import os
import sys
import json
import argparse
import re
from dotenv import load_dotenv

# Đảm bảo in tiếng Việt chuẩn trên Windows
if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src.pdf_processor import auto_detect_mcq_positions

try:
    from google import genai
    from google.genai import types
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

import shutil

def auto_sync_from_sach(de_goc_dir: str):
    """
    Tự động quét và đồng bộ file PDF đề gốc, .tex và DAP_AN_VA_THANG_DIEM*.md từ kho PHIEU_KIEM_TRA_THCS hoặc SACH
    vào thư mục de_goc nếu trong de_goc đang bị thiếu.
    """
    if not os.path.isdir(de_goc_dir):
        return
    repo_root = os.path.dirname(os.path.abspath(__file__))
    source_roots = [
        os.path.abspath(os.path.join(repo_root, "..", "soan_de")),
        os.path.abspath(os.path.join(repo_root, "..", "..", "PHIEU_KIEM_TRA_THCS")),
        os.path.abspath(os.path.join(repo_root, "..", "..", "SACH")),
        os.path.abspath(os.path.join(repo_root, "..", "SACH")),
    ]

    norm_path = os.path.abspath(de_goc_dir).replace("\\", "/")
    lop_m = re.search(r"LOP_(\d+)", norm_path, re.IGNORECASE)
    tuan_m = re.search(r"Tuan_(\d+)", norm_path, re.IGNORECASE)
    buoi_m = re.search(r"Buoi_(\d+)", norm_path, re.IGNORECASE)

    if not (lop_m and tuan_m and buoi_m):
        return

    lop_num = lop_m.group(1)
    tuan_num = int(tuan_m.group(1))
    buoi_num = int(buoi_m.group(1))

    existing_files = os.listdir(de_goc_dir)
    has_pdf = any(f.endswith(".pdf") and not f.startswith("matrix_") for f in existing_files)
    has_md = any(f.endswith(".md") and any(kw in f.upper() for kw in ["DAP_AN", "BAREM", "THANG_DIEM", "KE_HOACH"]) for f in existing_files)
    has_tex = any(f.endswith(".tex") and not f.startswith("test_") for f in existing_files)

    if has_pdf and has_md and has_tex:
        return

    tuan_pattern = f"TUAN_{tuan_num}"
    tuan_pad_pattern = f"TUAN_{tuan_num:02d}"
    buoi_pattern = f"buoi_{buoi_num:02d}"
    buoi_alt_pattern = f"buoi_{buoi_num}"

    for s_root in source_roots:
        if not os.path.exists(s_root):
            continue
        lop_sach_dir = os.path.join(s_root, f"LOP{lop_num}")
        if not os.path.exists(lop_sach_dir):
            lop_sach_dir = os.path.join(s_root, f"LOP_{lop_num}")
        if not os.path.exists(lop_sach_dir):
            continue

        for root, _, files in os.walk(lop_sach_dir):
            norm_r = root.upper()
            if tuan_pattern in norm_r or tuan_pad_pattern in norm_r:
                for f in files:
                    f_lower = f.lower()
                    if not has_pdf and f.endswith(".pdf") and (buoi_pattern in f_lower or buoi_alt_pattern in f_lower):
                        src_f = os.path.join(root, f)
                        dst_f = os.path.join(de_goc_dir, f)
                        try:
                            shutil.copy2(src_f, dst_f)
                            print(f"[*] [TỰ ĐỘNG ĐỒNG BỘ] Đã copy đề PDF từ nguồn: {f}")
                            has_pdf = True
                        except Exception:
                            pass
                    if not has_tex and f.endswith(".tex") and not f.startswith("test_") and (buoi_pattern in f_lower or buoi_alt_pattern in f_lower or "phieu" in f_lower):
                        src_f = os.path.join(root, f)
                        dst_f = os.path.join(de_goc_dir, f)
                        try:
                            shutil.copy2(src_f, dst_f)
                            print(f"[*] [TỰ ĐỘNG ĐỒNG BỘ] Đã copy đề LaTeX (.tex) từ nguồn: {f}")
                            has_tex = True
                        except Exception:
                            pass
                    if not has_md and f.endswith(".md") and any(kw in f.upper() for kw in ["DAP_AN", "BAREM", "THANG_DIEM", "KE_HOACH"]):
                        if buoi_pattern in f_lower or buoi_alt_pattern in f_lower or "dap_an" in f_lower:
                            src_f = os.path.join(root, f)
                            dst_f = os.path.join(de_goc_dir, f)
                            try:
                                shutil.copy2(src_f, dst_f)
                                print(f"[*] [TỰ ĐỘNG ĐỒNG BỘ] Đã copy đáp án Markdown từ nguồn: {f}")
                                has_md = True
                            except Exception:
                                pass

def generate_matrix(de_goc_dir: str, model_name: str = None, output_file: str = None, provider: str = None):
    _repo_root = os.path.dirname(os.path.abspath(__file__))
    for _env_cand in (os.path.join(_repo_root, ".env"), os.path.join(os.path.dirname(_repo_root), ".env")):
        if os.path.exists(_env_cand):
            load_dotenv(_env_cand, override=True)
            break
    else:
        load_dotenv(override=True)
    env_provider = os.getenv("LLM_PROVIDER", "").strip().lower()
    selected_provider = (provider or env_provider or "auto").lower()

    api_key = os.getenv("GEMINI_API_KEY")
    openai_base_url = os.getenv("OPENAI_BASE_URL", "https://apivn.vn/v1")
    openai_api_key = os.getenv("OPENAI_API_KEY")

    if selected_provider == "auto":
        if env_provider in ["apivn", "openai"]:
            selected_provider = env_provider
        elif openai_api_key and (not api_key or "AIzaSy" not in (api_key or "")):
            selected_provider = "apivn"
        elif api_key and HAS_GENAI:
            selected_provider = "gemini"
        elif openai_api_key:
            selected_provider = "apivn"
        else:
            selected_provider = "gemini"

    if selected_provider in ["apivn", "openai"]:
        if not openai_api_key or not HAS_OPENAI:
            raise ValueError("Không tìm thấy OPENAI_API_KEY trong file .env hoặc thư viện openai chưa được cài đặt!")
        client_apivn = OpenAI(base_url=openai_base_url, api_key=openai_api_key, timeout=240.0)
        client = None
        if not model_name:
            model_name = os.getenv("OPENAI_MODEL_MATRIX") or "gemini-3.8-flash"
    else:
        if not api_key or not HAS_GENAI:
            raise ValueError("Không tìm thấy GEMINI_API_KEY trong file .env hoặc thư viện google-genai chưa được cài đặt!")
        client = genai.Client(api_key=api_key)
        client_apivn = None
        if not model_name:
            model_name = os.getenv("GEMINI_MODEL_MATRIX") or "gemini-3.8-flash"

    # Tự động đồng bộ đề gốc từ kho SACH nếu thiếu PDF hoặc Đáp án
    auto_sync_from_sach(de_goc_dir)

    # 1. Tìm các file tài liệu trong de_goc với bộ lọc thông minh
    if os.path.isfile(de_goc_dir):
        pdf_file_specified = os.path.basename(de_goc_dir)
        de_goc_dir = os.path.dirname(de_goc_dir)
    else:
        pdf_file_specified = None

    files_in_dir = os.listdir(de_goc_dir)
    print(f"[*] Đang đọc thư mục: {de_goc_dir}")

    # Bỏ qua các file rác biên dịch LaTeX và thư viện mở rộng
    ignored_exts = {".aux", ".log", ".thm", ".sty", ".synctex.gz", ".fls", ".fdb_latexmk", ".out", ".toc", ".nav", ".snm", ".vrb"}
    ignored_md_names = {"PLAN.MD", "README.MD", "TODO.MD", "CHANGELOG.MD", "NOTE.MD", "PROMPT.MD"}

    # Lọc file đáp án / barem (.md hoặc .txt)
    md_files = [
        f for f in files_in_dir 
        if f.endswith(".md") 
        and f.upper() not in ignored_md_names
        and any(kw in f.upper() for kw in ["DAP_AN", "BAREM", "THANG_DIEM", "ANSWER", "DA", "KE_HOACH"])
    ]
    if not md_files:
        # Nếu không có từ khóa đặc biệt, lấy file .md bất kỳ trừ các file kế hoạch/ghi chú
        md_files = [f for f in files_in_dir if f.endswith(".md") and f.upper() not in ignored_md_names]

    # Ưu tiên DAP_AN_VA_THANG_DIEM chính thức trước các file phụ (như CO_BAN, REN_LUYEN)
    priority_md = [f for f in md_files if any(kw in f.upper() for kw in ["VA_THANG_DIEM", "THANG_DIEM", "BAREM"]) and not any(kw in f.upper() for kw in ["CO_BAN", "REN_LUYEN"])]
    if priority_md:
        md_files = priority_md + [f for f in md_files if f not in priority_md]

    # Lọc file đề thi LaTeX (.tex)
    all_tex = [
        f for f in files_in_dir 
        if f.endswith(".tex") 
        and not f.startswith("test_") 
        and not f.endswith(("_bak.tex", "_temp.tex", "_old.tex"))
        and not any(kw in f.lower() for kw in ["preamble", "macro", "package"])
    ]
    # Ưu tiên các file có định danh đề thi chính thức (loại trừ file cơ bản/rèn luyện)
    priority_tex = [f for f in all_tex if any(kw in f.lower() for kw in ["phieu_kiem_tra", "de_thi", "dethi"]) and not any(kw in f.lower() for kw in ["co_ban", "ren_luyen"])]
    if not priority_tex:
        priority_tex = [f for f in all_tex if any(kw in f.lower() for kw in ["phieu", "de_thi", "dethi", "de_"]) and not any(kw in f.lower() for kw in ["co_ban", "ren_luyen"])]
    tex_files = priority_tex if priority_tex else all_tex

    existing_matrix = [f for f in files_in_dir if f.startswith("matrix_") and f.endswith(".json")]

    context_text = ""
    if md_files:
        md_path = os.path.join(de_goc_dir, md_files[0])
        print(f"[*] [CHỌN] Nạp nội dung đáp án/barem: {md_files[0]}")
        with open(md_path, "r", encoding="utf-8") as f:
            context_text += f"\n--- NỘI DUNG ĐÁP ÁN & THANG ĐIỂM GỐC ({md_files[0]}) ---\n"
            context_text += f.read()
    else:
        print("[!] Không tìm thấy file đáp án .md chuyên biệt trong de_goc.")

    if tex_files:
        tex_path = os.path.join(de_goc_dir, tex_files[0])
        print(f"[*] [CHỌN] Nạp nội dung đề thi LaTeX: {tex_files[0]}")
        with open(tex_path, "r", encoding="utf-8") as f:
            context_text += f"\n--- NỘI DUNG ĐỀ THI LATEX ({tex_files[0]}) ---\n"
            context_text += f.read()  # Đọc toàn bộ file TeX để có đủ 4 mã đề
    else:
        print("[!] Cảnh báo: Không tìm thấy file đề .tex hợp lệ trong de_goc!")

    # Nếu không có .tex và .md nhưng có .pdf đề thi (hoặc được chỉ định file pdf)
    pdf_files = [pdf_file_specified] if pdf_file_specified else [f for f in files_in_dir if f.endswith(".pdf")]
    phieu_pdf = [f for f in pdf_files if any(kw in f.lower() for kw in ["phieu_tra_loi", "phieu_lam_bai"])]
    if phieu_pdf:
        pdf_files = phieu_pdf + [f for f in pdf_files if f not in phieu_pdf]
    else:
        priority_pdf = [f for f in pdf_files if not any(kw in f.lower() for kw in ["co_ban", "ren_luyen", "ma05", "matrix_"])]
        if priority_pdf:
            pdf_files = priority_pdf + [f for f in pdf_files if f not in priority_pdf]
    if not tex_files and pdf_files:
        pdf_path = os.path.join(de_goc_dir, pdf_files[0])
        print(f"[*] [CHỌN] Nạp nội dung từ file đề thi PDF: {pdf_files[0]}")
        try:
            import pymupdf
            doc = pymupdf.open(pdf_path)
            pdf_text = f"\n--- NỘI DUNG ĐỀ THI TỪ FILE PDF ({pdf_files[0]} - {len(doc)} trang) ---\n"
            for p_no in range(len(doc)):
                page_txt = doc[p_no].get_text()
                pdf_text += f"\n=== TRANG {p_no + 1} / {len(doc)} ===\n" + page_txt
            context_text += pdf_text
            print(f"[+] Đã trích xuất thành công nội dung {len(doc)} trang từ {pdf_files[0]}")
        except Exception as e:
            print(f"[!] Lỗi khi trích xuất PDF: {e}")

    # Tự động nhận diện Khối, Tuần, Buổi, Chủ đề
    norm_path = os.path.abspath(de_goc_dir).replace("\\", "/")
    lop_m = re.search(r"LOP_(\d+)", norm_path, re.IGNORECASE)
    tuan_m = re.search(r"Tuan_(\d+)", norm_path, re.IGNORECASE)
    buoi_m = re.search(r"Buoi_(\d+)", norm_path, re.IGNORECASE)
    is_thi_thu = "thi_thu" in norm_path.lower()

    lop_val = int(lop_m.group(1)) if lop_m else 7
    tuan_val = int(tuan_m.group(1)) if tuan_m else 4
    buoi_val = int(buoi_m.group(1)) if buoi_m else 1

    template_file = pdf_files[0] if pdf_files else (f"De_Thi_Thu_Toan_{lop_val}_Buoi_{buoi_val:02d}.pdf" if is_thi_thu else f"Phieu_Kiem_Tra_Tuan_{tuan_val:02d}_Buoi_{buoi_val:02d}.pdf")

    topic = "Kiểm tra định kỳ"
    topic_m = re.search(r"CHỦ ĐỀ:\s*([^\n\r]+)", context_text, re.IGNORECASE)
    if topic_m:
        topic = topic_m.group(1).strip()
    else:
        tex_m = re.search(r"Chủ đề:\s*([^\}\n\r]+)", context_text, re.IGNORECASE)
        if tex_m:
            topic = tex_m.group(1).strip()
        elif "hệ phương trình" in context_text.lower() or "bất phương trình" in context_text.lower():
            topic = "Phương trình, Bất phương trình & Hệ phương trình"

    # Đọc layout cũ nếu có
    existing_layout = None
    existing_exam_info = None
    if existing_matrix:
        old_mat_path = os.path.join(de_goc_dir, existing_matrix[0])
        try:
            with open(old_mat_path, "r", encoding="utf-8") as f:
                old_data = json.load(f)
                existing_layout = old_data.get("layout_coordinates")
                existing_exam_info = old_data.get("exam_info")
        except Exception as e:
            print(f"[!] Không đọc được file ma trận cũ: {e}")

    default_layout = existing_layout or {
        "page_size": [595.28, 841.89],
        "table_left_border": 17.2,
        "table_right_border": 578.1,
        "score_box": {
            "rect": [17.2, 58.7, 120.3, 114.0],
            "fontsize": 24,
            "color": [0.85, 0.0, 0.0],
            "font": "C:/Windows/Fonts/arialbd.ttf",
            "align": "center"
        },
        "comment_box": {
            "rect": [120.3, 58.7, 578.1, 114.0],
            "fontsize": 9.5,
            "color": [0.0, 0.18, 0.65],
            "font": "C:/Windows/Fonts/arial.ttf",
            "align": "left"
        }
    }

    # Tự động trích xuất mcq_positions từ PDF đề gốc nếu chưa có trong layout
    if "mcq_positions" not in default_layout:
        pdf_cand = None
        if template_file and os.path.exists(os.path.join(de_goc_dir, template_file)):
            pdf_cand = os.path.join(de_goc_dir, template_file)
        if not pdf_cand and os.path.exists(de_goc_dir):
            for f in os.listdir(de_goc_dir):
                if f.endswith(".pdf") and not f.startswith("matrix_") and not f.startswith("test_"):
                    pdf_cand = os.path.join(de_goc_dir, f)
                    break
        if pdf_cand:
            detected_pos = auto_detect_mcq_positions(pdf_cand)
            if detected_pos:
                default_layout["mcq_positions"] = detected_pos
                print(f"[*] Đã tự động trích xuất tọa độ trắc nghiệm (mcq_positions) từ đề gốc: {os.path.basename(pdf_cand)}")

    # Tự động trích xuất điểm số trắc nghiệm / trả lời ngắn và tự luận từ đề / đáp án nếu có
    mcq_score_match = re.search(r"(?:TRẮC NGHIỆM|TRẢ LỜI NGẮN)[^\n\r\(]*\(\s*([\d\.\,]+)\s*điểm\)", context_text, re.IGNORECASE)
    essay_score_match = re.search(r"TỰ LUẬN[^\n\r\(]*\(\s*([\d\.\,]+)\s*điểm\)", context_text, re.IGNORECASE)
    per_q_match = re.search(r"Mỗi câu\s*(?:đúng\s*)?([\d\.\,]+)\s*điểm", context_text, re.IGNORECASE)

    # Ưu tiên lấy số câu trắc nghiệm chính xác từ tọa độ mcq_positions đã phát hiện
    if "mcq_positions" in default_layout and default_layout["mcq_positions"]:
        detected_mcq_keys = [k for k in default_layout["mcq_positions"].keys() if k != "type"]
        if detected_mcq_keys:
            mcq_count = len(detected_mcq_keys)
        else:
            mcq_count = 5
    else:
        num_q_match = re.search(r"CÂU 1 ĐẾN CÂU (\d+)", context_text, re.IGNORECASE)
        if num_q_match:
            mcq_count = int(num_q_match.group(1))
        else:
            shortans_count = len(re.findall(r"\\shortans", context_text))
            cautn_count = len(re.findall(r"\\cauTN", context_text))
            num_codes = max(1, len(set(re.findall(r"(?:Mã đề|ĐỀ)\s*[:\s]*(\d+)", context_text, re.IGNORECASE))))
            if shortans_count > 0:
                mcq_count = max(5, shortans_count // num_codes)
            elif cautn_count > 0:
                mcq_count = max(5, cautn_count // num_codes)
            else:
                mcq_count = 5

    mcq_max_score = float(mcq_score_match.group(1).replace(",", ".")) if mcq_score_match else 2.5
    essay_max_score = float(essay_score_match.group(1).replace(",", ".")) if essay_score_match else round(10.0 - mcq_max_score, 2)
    score_per_question = float(per_q_match.group(1).replace(",", ".")) if per_q_match else round(mcq_max_score / float(mcq_count), 3)

    default_info = existing_exam_info or {
        "subject": f"Toán {lop_val}",
        "topic": topic,
        "period": f"Thi thử - Buổi {buoi_val:02d}" if is_thi_thu else f"Tuần {tuan_val:02d} - Buổi {buoi_val:02d}",
        "template_file": template_file,
        "total_score": 10.0,
        "mcq_max_score": mcq_max_score,
        "essay_max_score": essay_max_score
    }

    def clean_parse_json(text: str) -> dict:
        if not text:
            raise ValueError("Chuỗi phản hồi rỗng!")
        text = text.strip()
        m = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
        if m:
            candidate = m.group(1).strip()
        else:
            first = text.find("{")
            last = text.rfind("}")
            if first != -1 and last != -1 and last > first:
                candidate = text[first:last+1].strip()
            else:
                candidate = text

        try:
            return json.loads(candidate, strict=False)
        except Exception:
            pass

        cleaned = re.sub(r',\s*([\]}])', r'\1', candidate)
        try:
            return json.loads(cleaned, strict=False)
        except Exception:
            pass

        sanitized = re.sub(r'\\(?![/"\\bfnrtu])', r'\\\\', cleaned)
        try:
            return json.loads(sanitized, strict=False)
        except Exception:
            pass

        raise ValueError("Không tìm thấy cấu trúc JSON hợp lệ trong phản hồi!")

    codes_found = sorted(list(set(re.findall(r"(?:Mã đề|ĐỀ)\s*[:\s]*(\d{3})", context_text, re.IGNORECASE))))
    if not codes_found:
        codes_found = ["101", "102", "103", "104"]
    codes_str = ", ".join(codes_found)

    # Xây dựng prompt chi tiết hoàn hảo cho Gemini-3.8-flash
    system_prompt = f"""
Bạn là Chuyên gia Khảo thí và Giảng viên Sư phạm Toán cấp Quốc gia.
Nhiệm vụ của bạn là phân tích đề thi và barem đáp án gốc để thiết kế một file cấu hình MA TRẬN BAREM CHẤM THI JSON (Scoring Matrix) HOÀN HẢO, CỰC KỲ CHI TIẾT ĐẾN TỪNG BƯỚC NHỎ, ĐA DẠNG CÁCH GIẢI VÀ TẬP NGHIỆM TƯƠNG ĐƯƠNG ĐỂ HỆ THỐNG AI CHẤM BÀI CHÍNH XÁC, CÔNG BẰNG VÀ TOÀN DIỆN NHẤT.

DƯỚI ĐÂY LÀ DỮ LIỆU ĐỀ VÀ ĐÁP ÁN GỐC:
{context_text}

CÁC NGUYÊN TẮC BẮT BUỘC ĐỂ MA TRẬN BAREM ĐẠT ĐỘ HOÀN HẢO TUYỆT ĐỐI:

0. PHÂN BỔ TOKEN SUY LUẬN (REASONING BUDGET):
   - Phần suy luận (thinking) chỉ dùng để nhẩm tính nhanh và xác minh nghiệm chính xác. TUYỆT ĐỐI KHÔNG viết giải thích dài dòng trong phần suy luận ẩn.
   - DÀNH TOÀN BỘ DUNG LƯỢNG CHO CẤU TRÚC JSON ĐẦU RA: Xuất trực tiếp toàn bộ phân rã biểu điểm chi tiết, nhiều cách giải tương đương, tập nghiệm phong phú và lưu ý trừ điểm vào các trường "results" và "description" của JSON để đảm bảo xuất trọn vẹn 100% các mã đề: {codes_str}.

1. ĐỒNG ĐỀU & ĐẦY ĐỦ 100% CÁC MÃ ĐỀ: {codes_str}:
   - Toàn bộ các mã đề ({codes_str}) PHẢI ĐƯỢC PHÂN RÃ CHI TIẾT TỪNG BƯỚC ĐỒNG ĐỀU NHƯ NHAU.
   - TUYỆT ĐỐI KHÔNG ĐƯỢC viết tắt, tóm tắt, hay ghi "tương tự mã trước". Mỗi mã đề có số liệu riêng, phải có biểu điểm và tập nghiệm tương ứng độc lập.

2. TỰ GIẢI LẠI ĐỘC LẬP & KIỂM CHỨNG TOÁN HỌC KHẮT KHE:
   - Bạn PHẢI tự mình giải lại độc lập từng câu, từng ý và đối chiếu cẩn trọng với đáp án gốc.
   - NẾU PHÁT HIỆN ĐÁP ÁN GỐC CÓ SAI SÓT SỐ HỌC, SAI DẤU, HOẶC IN NHẦM ĐỀ: BẠN BẮT BUỘC đưa kết quả đúng toán học vào "results" và "description", đồng thời ghi chú rõ: "Lưu ý: Đáp án gốc in nhầm... nhưng kết quả toán học đúng là..." để AI không bao giờ chấm oan cho học sinh làm đúng!

3. PHẦN TRẮC NGHIỆM / TRẢ LỜI NGẮN ("mcq"):
   - "answers": Bảng đáp án chính xác của toàn bộ câu trắc nghiệm (VD: "1" đến "12", "13a".."13d", "14a".."14d", "15".."18") cho từng mã đề.
     + Nếu là trắc nghiệm chọn phương án ABCD: Ghi chữ cái in hoa ("A", "B", "C", hoặc "D").
     + Nếu là trắc nghiệm Đúng - Sai (13a..d, 14a..d): Ghi chữ in hoa "Đ" hoặc "S".
     + Nếu là câu trả lời ngắn / điền đáp số: Ghi đáp số chuẩn và các dạng tương đương (VD: "x < 2", "3", "21.42 m", "418.7 cm^2", "6", "14.3 m", "942 cm^2"...).
   - "scores_per_question": Bảng điểm cho từng câu (VD: câu 1-12: 0.25; câu 13a..d, 14a..d: 0.25; câu 15-18: 0.5).
   - "score_per_question": {score_per_question}.

4. PHẦN TỰ LUẬN ("essay") - SIÊU CHI TIẾT TỪNG BƯỚC, NHIỀU CÁCH GIẢI, ĐA DẠNG ĐÁP ÁN:
   - ĐỊNH DẠNG KEY: lowercase, dấu gạch dưới, tiền tố "câu_" theo đúng số thứ tự và ký hiệu trong đề thi và barem gốc (Ví dụ: "câu_19a", "câu_19b", "câu_20a", "câu_20b", "câu_21a", "câu_21b").
   - "max_score": Điểm tối đa chính xác của từng ý con theo thang điểm quy định. Tổng điểm tự luận của mỗi mã đề phải đúng {essay_max_score}đ.
   
   - "results": MẢNG TẬP NGHIỆM / ĐÁP SỐ TƯƠNG ĐƯƠNG PHẢI CỰC KỲ PHONG PHÚ:
     Liệt kê TẤT CẢ các dạng biểu diễn toán học mà học sinh có thể viết trên bài làm:
     + Nghiệm hệ phương trình / phương trình: Dạng cặp số (x; y), dạng x=..., y=..., dạng không ngoặc, phân số tối giản, phân số chưa rút gọn, số thập phân tương đương.
     + Rút gọn biểu thức: Dạng LaTeX chuẩn, dạng chữ thuần ("căn x" thay cho "\\sqrt{{x}}"), dạng phân số gạch chéo "/", các dạng rút gọn tương đương.
     + Bài toán thực tế / cực trị: Đáp số có kèm đơn vị và số thuần, kích thước từng cạnh, diện tích nhỏ nhất, giá trị nhỏ nhất.
     + Câu hình học / chứng minh: Liệt kê các kết luận then chốt cần đạt.

   - "description": BẮT BUỘC PHẢI PHÂN RÃ CỰC KỲ CHI TIẾT, NÊU RÕ NHIỀU CÁCH GIẢI VÀ QUY TẮC TRỪ ĐIỂM:
     Trong chuỗi "description", bạn PHẢI trình bày mạch lạc 3 phần sau:
     
     a) PHÂN RÃ BIỂU ĐIỂM TỪNG BƯỚC NHỎ (0.125đ - 0.25đ):
        - Chia rõ từng ý nhỏ và điểm thành phần sao cho tổng bằng đúng max_score.
          
     b) NHIỀU CÁCH GIẢI TƯƠNG ĐƯƠNG (CÁCH 1, CÁCH 2...):
        - Nếu bài toán có nhiều hướng giải hợp lệ, BẮT BUỘC liệt kê các cách (ví dụ giải hệ bằng cộng đại số VS phương pháp thế, hình học dùng tỉ số lượng giác VS tam giác đồng dạng...).
        - Quy định rõ: "Học sinh giải theo bất kỳ cách nào đúng đều được hưởng trọn số điểm của bước/ý tương ứng."
          
     c) QUY TẮC TRỪ ĐIỂM SƯ PHẠM RÕ RÀNG (LƯU Ý TRỪ ĐIỂM):
        - Nêu rõ các lỗi thường gặp và mức trừ điểm định lượng:
          * Thiếu ĐKXĐ hoặc đặt sai điều kiện: trừ cụ thể (VD: -0.25đ).
          * Không đối chiếu điều kiện trước khi kết luận: trừ cụ thể (VD: -0.125đ hoặc -0.25đ).
          * Thiếu đơn vị đo ở bài toán có lời văn: trừ cụ thể (VD: -0.25đ cho cả bài).
          * Thiếu câu kết luận nghiệm: trừ cụ thể (VD: -0.125đ).

5. CẤU TRÚC JSON ĐẦU RA (Output thuần JSON hợp lệ, không bọc markdown hay thêm lời giải thích nào khác):
{{
  "exam_info": {json.dumps(default_info, ensure_ascii=False)},
  "layout_coordinates": {json.dumps(default_layout, ensure_ascii=False)},
  "scoring_matrix": {{
    "{codes_found[0]}": {{
      "mcq": {{ "answers": {{"1": "...", "2": "..."}}, "scores_per_question": {{"1": 0.25, "15": 0.5}}, "score_per_question": {score_per_question} }},
      "essay": {{
        "câu_19a": {{
          "max_score": 0.5,
          "results": ["(2; -1)", "x = 2; y = -1", "x=2, y=-1", "2; -1"],
          "description": "Ý 1 (0.25đ): Biến đổi tìm được x... Ý 2 (0.25đ): Tìm được y và kết luận... CÁCH GIẢI KHÁC: Có thể dùng phương pháp thế... LƯU Ý: Thiếu kết luận trừ 0.125đ."
        }}
      }}
    }}
  }}
}}
  }}
}}
"""

    print(f"[*] Đang gửi yêu cầu đến AI Engine ({selected_provider.upper()} - {model_name})...")
    matrix_data = None

    if selected_provider in ["apivn", "openai"]:
        fallback_models = ["gemini-3.8-flash", "deepseek-v4-pro", "gemini-3.1-pro-preview"]
        models_to_try = [model_name] + fallback_models
        models_to_try = list(dict.fromkeys([m for m in models_to_try if m]))
        for m in models_to_try:
            try:
                print(f"[*] Thử model: {m} (APIVN)...", flush=True)
                response = client_apivn.chat.completions.create(
                    model=m,
                    messages=[{"role": "user", "content": system_prompt}],
                    temperature=0.1,
                    max_tokens=16384,
                    timeout=90.0
                )
                msg = response.choices[0].message
                raw = (msg.content or "").strip()
                if not raw and hasattr(msg, "reasoning_content") and msg.reasoning_content:
                    raw = msg.reasoning_content.strip()
                
                matrix_data = clean_parse_json(raw)
                print(f"[+] Thành công nhận kết quả từ model {m}!", flush=True)
                break
            except Exception as e:
                print(f"[!] Lỗi với model {m}: {e}", flush=True)

        # Fallback tự động sang Gemini nếu APIVN không phản hồi
        if not matrix_data and api_key and HAS_GENAI:
            print("[*] Tự động chuyển hướng dự phòng (fallback) sang Google Gemini Client...", flush=True)
            client = genai.Client(api_key=api_key)
            selected_provider = "gemini"

    if selected_provider == "gemini" or (not matrix_data and api_key and HAS_GENAI):
        gemini_defaults = ["gemini-2.5-pro", "gemini-3.1-pro-preview", "gemini-3.5-flash", "gemini-3.8-flash", "gemini-2.5-flash"]
        models_to_try = [m for m in [model_name] + gemini_defaults if m and "deepseek" not in m.lower()]
        models_to_try = list(dict.fromkeys(models_to_try))
        for m in models_to_try:
            try:
                print(f"[*] Thử model: {m} (Gemini)...", flush=True)
                response = client.models.generate_content(
                    model=m,
                    contents=system_prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        temperature=0.1
                    )
                )
                raw = response.text.strip()
                matrix_data = clean_parse_json(raw)
                print(f"[+] Thành công nhận kết quả từ model {m}!", flush=True)
                break
            except Exception as e:
                print(f"[!] Lỗi với model {m}: {e}", flush=True)

    if not matrix_data:
        raise RuntimeError("Không thể tạo ma trận Barem từ AI Engine!")

    # Đảm bảo layout_coordinates và mcq_positions luôn được bảo toàn chính xác từ đề gốc
    if "layout_coordinates" not in matrix_data:
        matrix_data["layout_coordinates"] = default_layout
    else:
        for k, v in default_layout.items():
            if k not in matrix_data["layout_coordinates"] or not matrix_data["layout_coordinates"][k]:
                matrix_data["layout_coordinates"][k] = v
        if "mcq_positions" in default_layout and default_layout["mcq_positions"]:
            matrix_data["layout_coordinates"]["mcq_positions"] = default_layout["mcq_positions"]

    # Lưu kết quả
    if not output_file:
        if is_thi_thu:
            output_file = os.path.join(de_goc_dir, f"matrix_toan{lop_val}_thi_thu_b{buoi_val:02d}.json")
        else:
            output_file = os.path.join(de_goc_dir, f"matrix_toan{lop_val}_t{tuan_val:02d}_b{buoi_val:02d}.json")

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(matrix_data, f, ensure_ascii=False, indent=2)
    print(f"\n[V] ĐÃ LƯU MA TRẬN BAREM MỚI VÀO: {output_file}")

    # Đồng bộ sang configs/matrices nếu có
    repo_root = os.path.dirname(os.path.abspath(__file__))
    config_mat_dir = os.path.join(repo_root, "configs", "matrices")
    if os.path.exists(config_mat_dir):
        config_mat_path = os.path.join(config_mat_dir, os.path.basename(output_file))
        with open(config_mat_path, "w", encoding="utf-8") as f:
            json.dump(matrix_data, f, ensure_ascii=False, indent=2)
        print(f"[V] ĐÃ ĐỒNG BỘ BẢN SAO SANG: {config_mat_path}")

    return matrix_data

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tạo ma trận barem JSON bằng AI API (Gemini / APIVN)")
    parser.add_argument("--de_goc", required=True, help="Đường dẫn thư mục de_goc")
    parser.add_argument("--model", default=None, help="Tên model (mặc định lấy theo provider)")
    parser.add_argument("--provider", choices=["gemini", "apivn", "openai", "auto"], default=None, help="Nhà cung cấp AI")
    parser.add_argument("--output", default=None, help="Đường dẫn file JSON đầu ra")
    args = parser.parse_args()

    generate_matrix(args.de_goc, args.model, args.output, provider=args.provider)
