"""
================================================================================
PDF PROCESSOR: Xử lý file PDF bằng PyMuPDF (fitz)
- Render trang scan sang ảnh độ phân giải cao
- Bóc tách tọa độ các ô trắc nghiệm và tự luận
- Đóng dấu vector điểm đỏ, lời phê chuẩn sư phạm
- Tách file PDF riêng cho từng học sinh và ghép PDF tổng hợp
================================================================================
"""

import os
import re
import cv2
import numpy as np
import pymupdf
from PIL import Image

def sanitize_filename(name: str) -> str:
    """Chuẩn hóa tên file, loại bỏ ký tự cấm trên Windows và khoảng trắng thừa."""
    name = re.sub(r'[\\/*?:"<>|]', "", name)
    return name.strip().replace(" ", "_")

def format_student_filename(name: str, score: float) -> str:
    """
    Đặt tên file học sinh theo quy tắc: 2 từ cuối không dấu viết hoa + điểm
    Ví dụ: 'Lương Đăng Khôi', 9.0 -> 'DANG_KHOI_9.pdf'
    """
    import unicodedata
    no_accents = ''.join(c for c in unicodedata.normalize('NFD', name) if unicodedata.category(c) != 'Mn')
    no_accents = no_accents.replace('đ', 'd').replace('Đ', 'D')
    clean = re.sub(r'[^a-zA-Z\s]', ' ', no_accents).upper()
    words = clean.split()
    if len(words) >= 2:
        name_part = f"{words[-2]}_{words[-1]}"
    elif len(words) == 1:
        name_part = words[0]
    else:
        name_part = "HOC_SINH"
    
    score_val = float(score)
    score_part = str(int(score_val)) if score_val == int(score_val) else str(score_val)
    return f"{name_part}_{score_part}.pdf"

def check_mcq_answer_match(st_ans, rb_ans) -> bool:
    """
    So khớp đáp án trắc nghiệm hoặc trả lời ngắn giữa bài làm học sinh và barem:
    1. So khớp chữ cái trắc nghiệm (A, B, C, D) tuyệt đối.
    2. So khớp câu trả lời ngắn:
       - Chuẩn hóa khoảng trắng, ký tự LaTeX.
       - Cho phép ghi đúng số kèm đơn vị hoặc ghi đúng giá trị số (VD: '36 cm', '36cm', '36' đều đúng).
       - Cho phép các biểu diễn tương đương (VD: '60 m^2', '60m2', '60').
       - Cho phép tiền tố/gán biến (VD: 'x = 9', '9').
       - Hỗ trợ danh sách đáp án chấp nhận (list/tuple).
    """
    if st_ans is None or rb_ans is None:
        return False
    if isinstance(rb_ans, (list, tuple, set)):
        return any(check_mcq_answer_match(st_ans, item) for item in rb_ans)
    if isinstance(rb_ans, str) and "|" in rb_ans:
        return any(check_mcq_answer_match(st_ans, opt.strip()) for opt in rb_ans.split("|"))
    st = str(st_ans).strip().upper()
    rb = str(rb_ans).strip().upper()
    if not st or not rb:
        return False
    if st == rb:
        return True

    # Trắc nghiệm chuẩn 1 chữ cái ABCD hoặc Đúng/Sai
    if rb in ["A", "B", "C", "D"]:
        return st == rb
    if rb == "Đ":
        return st in ["Đ", "ĐÚNG", "DUNG"]
    if rb == "S":
        return st in ["S", "SAI"]

    # Chuẩn hóa dấu so sánh dạng chữ
    if rb == ">" and any(w in st for w in ["LỚN HƠN", "LON HON"]):
        return True
    if rb == "<" and any(w in st for w in ["NHỎ HƠN", "NHO HON", "BÉ HƠN", "BE HON"]):
        return True

    def clean_str(s: str) -> str:
        s = s.replace("$", "").replace("\\TEXT", "").replace("{", "").replace("}", "").replace("(", "").replace(")", "")
        s = s.replace("\\LE", "<=").replace("\\GE", ">=").replace("≤", "<=").replace("≥", ">=")
        s = s.replace("\\NE", "!=").replace("≠", "!=").replace("KHÁC", "!=").replace("KHAC", "!=")
        s = re.sub(r"\s+", "", s)
        s = s.replace("^2", "2").replace("M^2", "M2").replace("CM^2", "CM2")
        return s

    c_st = clean_str(st)
    c_rb = clean_str(rb)
    if c_st == c_rb:
        return True

    # Nếu đáp án là bất đẳng thức / điều kiện khác (VD: x > 2, x != 3): KHÔNG dùng so khớp số thuần
    if any(op in c_rb for op in ["<", ">", "!="]):
        return False

    # Trích xuất danh sách tất cả giá trị số học (hỗ trợ cả tập hợp nhiều số như "-6; 6", "±6", "-1; -2; -5; -10")
    def extract_nums(s: str):
        # Loại bỏ số mũ đơn vị diện tích/thể tích (cm^2, m^2, cm2, m3...) để không nhận nhầm số 2, 3
        s_clean = re.sub(r"(?:CM|MM|DM|KM|M)\s*\^?\s*[23]", " ", s, flags=re.IGNORECASE)
        s_clean = s_clean.replace("\\PM", "±").replace("+-", "±").replace("-+", "±")
        nums = []
        # Xử lý dạng ±6 -> -6 và 6
        def _expand_pm(m):
            val = float(m.group(1).replace(",", "."))
            nums.extend([-val, val])
            return " "
        s_clean = re.sub(r"±\s*(\d+(?:[.,]\d+)?)", _expand_pm, s_clean)
        # Xử lý dấu trừ đứng tách rời trước số (VD: "- 6") chỉ khi không có chữ số liền trước
        s_clean = re.sub(r"(?<!\d)([-+])\s+(\d)", r"\1\2", s_clean)
        for tok in re.findall(r"[-+]?\d+(?:[.,]\d+)?", s_clean):
            try:
                nums.append(float(tok.replace(",", ".")))
            except ValueError:
                pass
        return nums

    nums_st = extract_nums(st)
    nums_rb = extract_nums(rb)
    if nums_rb:
        # Nếu đáp án là phân số, căn thức hoặc cặp nghiệm có thứ tự (x; y): yêu cầu giữ đúng thứ tự số và cấu trúc
        is_ordered = any(tok in rb for tok in ["/", "\\FRAC", "\\DFRAC", "\\SQRT", "√", "CĂN", "("])
        if len(nums_rb) > 1:
            if len(nums_st) != len(nums_rb):
                return False
            if is_ordered:
                if all(abs(a - b) < 1e-4 for a, b in zip(nums_st, nums_rb)):
                    return True
                return False
            # Tập hợp nhiều số (tập ước, nhiều nghiệm): không phân biệt thứ tự
            s_st = sorted(nums_st)
            s_rb = sorted(nums_rb)
            if all(abs(a - b) < 1e-4 for a, b in zip(s_st, s_rb)):
                return True
            return False
        else:
            # Nếu đáp án có chứa pi nhưng học sinh không ghi pi (VD: '2' vs '2pi'): không khớp
            rb_has_pi = ("\\PI" in rb) or ("Π" in rb) or ("PI" in re.sub(r"[^A-Z]", "", rb))
            st_has_pi = ("\\PI" in st) or ("Π" in st) or ("PI" in re.sub(r"[^A-Z]", "", st))
            if rb_has_pi != st_has_pi:
                return False
            # Đáp án 1 số duy nhất
            if len(nums_st) == 1 and abs(nums_st[0] - nums_rb[0]) < 1e-4:
                return True

    return False

def compute_mcq_score(mcq_answers: dict, mcq_rubric_dict: dict) -> float:
    """
    Tính điểm phần trắc nghiệm chuẩn xác:
    - Hỗ trợ chuẩn MOET mới (câu 1-12 trắc nghiệm 4 lựa chọn, câu 13-14 đúng sai theo quy tắc bậc thang, câu 15-18 trả lời ngắn).
    - Hỗ trợ bảng điểm riêng lẻ từng câu qua scores_per_question.
    - Tương thích ngược với định dạng truyền thống dùng score_per_question cố định.
    """
    if not mcq_answers or not mcq_rubric_dict:
        return 0.0
    ans_key = mcq_rubric_dict.get("answers", {})
    scores_map = mcq_rubric_dict.get("scores_per_question")

    if scores_map and isinstance(scores_map, dict) and any(k.startswith(("13", "14")) for k in ans_key.keys()):
        s = 0.0
        # 1. Phần 1: Câu 1 đến 12
        for i in range(1, 13):
            k = str(i)
            if k in mcq_answers and check_mcq_answer_match(mcq_answers[k], ans_key.get(k)):
                s += float(scores_map.get(k, 0.25))

        # 2. Phần 2: Câu 13, 14 Đúng/Sai (Đúng 1 ý: 0.1đ; 2 ý: 0.25đ; 3 ý: 0.5đ; 4 ý: 1.0đ)
        for q_main in ["13", "14"]:
            sub_keys = [f"{q_main}{sub}" for sub in ["a", "b", "c", "d"]]
            n_corr = sum(1 for sk in sub_keys if sk in mcq_answers and check_mcq_answer_match(mcq_answers[sk], ans_key.get(sk)))
            if n_corr == 1:
                s += 0.1
            elif n_corr == 2:
                s += 0.25
            elif n_corr == 3:
                s += 0.5
            elif n_corr == 4:
                s += 1.0

        # 3. Phần 3: Câu 15 đến 18
        for i in range(15, 19):
            k = str(i)
            if k in mcq_answers and check_mcq_answer_match(mcq_answers[k], ans_key.get(k)):
                s += float(scores_map.get(k, 0.5))

        return round(s, 4)
    elif scores_map and isinstance(scores_map, dict):
        return round(sum(float(scores_map.get(qk, 0.5)) for qk, qv in mcq_answers.items() if check_mcq_answer_match(qv, ans_key.get(qk))), 4)
    else:
        score_per_q = float(mcq_rubric_dict.get("score_per_question", 0.5))
        return round(sum(score_per_q for qk, qv in mcq_answers.items() if check_mcq_answer_match(qv, ans_key.get(qk))), 4)

def convert_norm_box_to_rect(norm_box: list, page: pymupdf.Page) -> pymupdf.Rect:
    """
    Quy đổi Bounding Box chuẩn hóa từ Gemini VLM [ymin, xmin, ymax, xmax] (thang 0-1000)
    sang pymupdf.Rect trên trang PDF thực tế.
    """
    if not norm_box:
        return None
    # Xử lý nếu Gemini trả về dạng lồng nhau [[ymin, xmin, ymax, xmax]]
    if isinstance(norm_box, (list, tuple)) and len(norm_box) == 1 and isinstance(norm_box[0], (list, tuple)):
        norm_box = norm_box[0]
    if not isinstance(norm_box, (list, tuple)) or len(norm_box) != 4:
        return None
    try:
        ymin, xmin, ymax, xmax = [float(x) for x in norm_box]
    except (ValueError, TypeError):
        return None
    w, h = page.rect.width, page.rect.height
    return pymupdf.Rect(
        xmin * w / 1000.0,
        ymin * h / 1000.0,
        xmax * w / 1000.0,
        ymax * h / 1000.0
    )

def auto_detect_mcq_positions(pdf_path: str) -> dict:
    """
    Tự động trích xuất tọa độ các chữ cái A, B, C, D của các câu trắc nghiệm từ file PDF đề gốc.
    Quy đổi sang hệ tọa độ cm trên trang A4 có tính đến độ lệch quét thực tế (dx=+0.47cm, dy=+0.22cm).
    Hỗ trợ cả dạng trắc nghiệm chọn phương án (ABCD) và dạng điền đáp số ngắn (shortans).
    """
    if not pdf_path or not os.path.exists(pdf_path):
        return None
    try:
        doc = pymupdf.open(pdf_path)
        page = doc[0]
        w_pt, h_pt = page.rect.width, page.rect.height
        scale_x = 21.0 / w_pt
        scale_y = 29.7 / h_pt
        scan_offset_x = 0.47
        scan_offset_y = 0.22

        options = []
        for w in page.get_text("words"):
            # w: (x0, y0, x1, y1, word, block_no, line_no, word_no)
            m = re.search(r'([A-D])\.$', w[4])
            if m and 80 < w[1] < 550:
                letter = m.group(1)
                # Nếu từ bị dính công thức đằng trước (như 'y)D.'), tính lại x0 cho chữ cái
                if len(w[4]) > 2:
                    char_w = (w[2] - w[0]) / len(w[4])
                    adj_x0 = w[2] - char_w * 2
                else:
                    adj_x0 = w[0]
                options.append((adj_x0, w[1], w[2], w[3], letter + '.'))

        # Nếu không có hoặc ít hơn 4 câu (16 chữ cái)
        if len(options) < 16:
            # 1. Kiểm tra xem có phải phiếu trả lời dạng bảng (table: 12 cột x 2 dòng) không
            words = page.get_text("words")
            r1_items = []
            r2_items = []
            for w in words:
                if 75 < w[1] < 95 and w[4].isdigit() and 1 <= int(w[4]) <= 12:
                    r1_items.append((int(w[4]), w[0], w[2]))
                elif 105 < w[1] < 130 and re.match(r'^(13[a-d]|14[a-d]|1[5-8])$', w[4]):
                    r2_items.append((w[4], w[0], w[2]))

            if len(r1_items) == 12 and len(r2_items) == 12:
                v_lines = sorted(list(set(round(d["rect"].x0, 1) for d in page.get_drawings() if 75 < d["rect"].y0 < 145 and d["rect"].width < 2 and d["rect"].height > 10)))
                h_lines = sorted(list(set(round(d["rect"].y0, 1) for d in page.get_drawings() if 75 < d["rect"].y0 < 150 and d["rect"].height < 2 and d["rect"].width > 100)))
                if len(v_lines) >= 13 and len(h_lines) >= 4:
                    col_bounds = v_lines[1:14]
                    r1_y0 = h_lines[1]
                    r1_y1 = h_lines[2]
                    r2_y0 = h_lines[-2]
                    r2_y1 = h_lines[-1]
                    table_pos = {"type": "table"}
                    scan_shift_y = 0.40
                    for i in range(12):
                        q_key = str(i + 1)
                        x0 = col_bounds[i] * scale_x
                        x1 = col_bounds[i+1] * scale_x
                        y0 = r1_y0 * scale_y + scan_shift_y
                        y1 = r1_y1 * scale_y + scan_shift_y
                        table_pos[q_key] = {"x0": round(x0, 2), "y0": round(y0, 2), "x1": round(x1, 2), "y1": round(y1, 2)}
                    r2_keys = ["13a", "13b", "13c", "13d", "14a", "14b", "14c", "14d", "15", "16", "17", "18"]
                    for i, q_key in enumerate(r2_keys):
                        x0 = col_bounds[i] * scale_x
                        x1 = col_bounds[i+1] * scale_x
                        y0 = r2_y0 * scale_y + scan_shift_y
                        y1 = r2_y1 * scale_y + scan_shift_y
                        table_pos[q_key] = {"x0": round(x0, 2), "y0": round(y0, 2), "x1": round(x1, 2), "y1": round(y1, 2)}
                    doc.close()
                    return table_pos

            # 2. Kiểm tra xem có phải đề dạng trả lời ngắn (\shortans) không
            boxes = [
                d["rect"] for d in page.get_drawings() 
                if 70 < d["rect"].width < 120 and 12 < d["rect"].height < 25 and 80 < d["rect"].y0 < 520
            ]
            if boxes and len(boxes) >= 4:
                boxes.sort(key=lambda b: b.y0)
                shortans_positions = {"type": "shortans"}
                for idx, b in enumerate(boxes, start=1):
                    shortans_positions[str(idx)] = {
                        "x0": round(b.x0 * scale_x + scan_offset_x, 2),
                        "y0": round(b.y0 * scale_y + scan_offset_y, 2),
                        "x1": round(b.x1 * scale_x + scan_offset_x, 2),
                        "y1": round(b.y1 * scale_y + scan_offset_y, 2)
                    }
                doc.close()
                return shortans_positions
            doc.close()
            return None

        lines = []
        for opt in sorted(options, key=lambda x: x[1]):
            added = False
            for line in lines:
                if abs(line[0][1] - opt[1]) < 12:
                    line.append(opt)
                    added = True
                    break
            if not added:
                lines.append([opt])

        for line in lines:
            line.sort(key=lambda x: x[0])

        mcq_positions = {}
        q_idx = 1
        l_idx = 0
        while l_idx < len(lines):
            line = lines[l_idx]
            if len(line) == 4:
                mcq_positions[str(q_idx)] = {}
                for opt in line:
                    opt_letter = opt[4][0]
                    cx = (opt[0] + opt[0] + (opt[2] - opt[0]) * 0.65) / 2.0 * scale_x + scan_offset_x
                    cy = (opt[1] + opt[3]) / 2.0 * scale_y + scan_offset_y
                    mcq_positions[str(q_idx)][opt_letter] = [round(cx, 2), round(cy, 2)]
                q_idx += 1
                l_idx += 1
            elif len(line) == 2 and l_idx + 1 < len(lines) and len(lines[l_idx + 1]) == 2:
                mcq_positions[str(q_idx)] = {}
                for opt in line:
                    opt_letter = opt[4][0]
                    cx = (opt[0] + opt[0] + (opt[2] - opt[0]) * 0.65) / 2.0 * scale_x + scan_offset_x
                    cy = (opt[1] + opt[3]) / 2.0 * scale_y + scan_offset_y
                    mcq_positions[str(q_idx)][opt_letter] = [round(cx, 2), round(cy, 2)]
                for opt in lines[l_idx + 1]:
                    opt_letter = opt[4][0]
                    cx = (opt[0] + opt[0] + (opt[2] - opt[0]) * 0.65) / 2.0 * scale_x + scan_offset_x
                    cy = (opt[1] + opt[3]) / 2.0 * scale_y + scan_offset_y
                    mcq_positions[str(q_idx)][opt_letter] = [round(cx, 2), round(cy, 2)]
                q_idx += 1
                l_idx += 2
            else:
                l_idx += 1
        doc.close()
        return mcq_positions if len(mcq_positions) >= 4 else None
    except Exception:
        return None

class ExamPDFProcessor:
    def __init__(self, dpi: int = 200):
        self.dpi = dpi
        self.zoom = dpi / 72.0
        self.matrix = pymupdf.Matrix(self.zoom, self.zoom)

    def render_page(self, page: pymupdf.Page) -> Image.Image:
        """Render trang PDF thành ảnh PIL Image chuẩn RGB chất lượng cao."""
        pix = page.get_pixmap(matrix=self.matrix)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        return img

    def deskew_image(self, pil_img: Image.Image) -> tuple[Image.Image, float]:
        """
        Tự động khử nghiêng (Auto Deskew) trang ảnh scan dựa trên các đường kẻ ngang.
        Trả về (ảnh_đã_nắn_thẳng, góc_nghiêng).
        """
        img = np.array(pil_img.convert("RGB"))
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        thresh = cv2.adaptiveThreshold(~gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 15, -2)
        h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (50, 1))
        h_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, h_kernel)
        lines = cv2.HoughLinesP(h_lines, 1, np.pi/180, 100, minLineLength=150, maxLineGap=15)
        
        angle = 0.0
        if lines is not None and len(lines) > 0:
            lines = lines.reshape(-1, 4)
            angles = np.degrees(np.arctan2(lines[:, 3] - lines[:, 1], lines[:, 2] - lines[:, 0]))
            valid = angles[np.abs(angles) < 15]
            if len(valid) > 0:
                angle = float(np.median(valid))
        
        if abs(angle) > 0.3:
            rotated = pil_img.rotate(-angle, resample=Image.BICUBIC, expand=False, fillcolor=(255, 255, 255))
            return rotated, angle
        return pil_img, 0.0

    def crop_rect(self, pil_img: Image.Image, rect: tuple[float, float, float, float]) -> Image.Image:
        """
        Cắt ảnh theo tọa độ rect của PDF (points: x0, y0, x1, y1).
        Quy đổi sang pixel theo tỷ lệ DPI.
        """
        x0, y0, x1, y1 = rect
        px0 = max(0, int(x0 * self.zoom))
        py0 = max(0, int(y0 * self.zoom))
        px1 = min(pil_img.width, int(x1 * self.zoom))
        py1 = min(pil_img.height, int(y1 * self.zoom))
        return pil_img.crop((px0, py0, px1, py1))

    def detect_front_page_layout(self, pil_img: Image.Image) -> dict:
        """
        Tự động phát hiện cấu trúc động của trang mặt trước (Không dùng tọa độ cứng):
        - Ô Điểm số (Score Box)
        - Ô Lời phê (Comment Box)
        - 5 ô đáp án Trắc nghiệm (MCQ Answer Cells)
        - Vùng làm bài Tự luận Câu 1
        """
        img = np.array(pil_img.convert("RGB"))
        h_img, w_img = img.shape[:2]
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        thresh = cv2.adaptiveThreshold(~gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 15, -2)

        h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (35, 1))
        h_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, h_kernel)
        v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 35))
        v_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, v_kernel)

        table_structure = cv2.add(h_lines, v_lines)
        contours, _ = cv2.findContours(table_structure, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)

        boxes = []
        for c in contours:
            x, y, w, h = cv2.boundingRect(c)
            if 40 < w < w_img * 0.95 and 20 < h < 800:
                boxes.append((x, y, w, h))

        score_box = None
        comment_box = None
        mcq_cells = []

        for x, y, w, h in sorted(boxes, key=lambda b: (round(b[1] / 15) * 15, b[0])):
            if 180 < y < 450 and 120 < w < 400 and 50 < h < 180 and score_box is None:
                score_box = (x, y, w, h)
            elif score_box is not None and comment_box is None and abs(y - score_box[1]) < 35 and w > 450:
                comment_box = (x, y, w, h)
            elif 400 < y < 750 and 150 < w < 350 and 30 < h < 85:
                mcq_cells.append((x, y, w, h))

        # Lấy hàng thứ 2 của bảng trắc nghiệm (hàng đáp án học sinh điền)
        mcq_cells = sorted(mcq_cells, key=lambda b: (round(b[1] / 15) * 15, b[0]))
        answer_cells = []
        if len(mcq_cells) >= 5:
            max_y = max(b[1] for b in mcq_cells)
            answer_cells = [b for b in mcq_cells if abs(b[1] - max_y) < 25]
            answer_cells = sorted(answer_cells, key=lambda b: b[0])[:5]

        # Vùng tự luận Câu 1: Tìm các ô con (hỗ trợ cả 2 ô và 4 ô: 1a, 1b, 1c, 1d)
        c1_subboxes = [b for b in boxes if b[1] > h_img * 0.40 and 350 < b[2] < w_img * 0.6 and b[3] > 200]
        c1_subboxes = sorted(c1_subboxes, key=lambda b: (round(b[1] / 150) * 150, b[0]))
        cau_1a = c1_subboxes[0] if len(c1_subboxes) >= 1 else None
        cau_1b = c1_subboxes[1] if len(c1_subboxes) >= 2 else None
        cau_1c = c1_subboxes[2] if len(c1_subboxes) >= 3 else None
        cau_1d = c1_subboxes[3] if len(c1_subboxes) >= 4 else None

        mcq_bottom = max([c[1] + c[3] for c in answer_cells]) if answer_cells else int(h_img * 0.32)
        essay_c1_rect = (
            int(w_img * 0.05),
            mcq_bottom + 10,
            int(w_img * 0.95),
            int(h_img * 0.96)
        )

        return {
            "score_box": score_box,
            "comment_box": comment_box,
            "mcq_cells": answer_cells,
            "câu_1a": cau_1a,
            "câu_1b": cau_1b,
            "câu_1c": cau_1c,
            "câu_1d": cau_1d,
            "essay_c1_px": essay_c1_rect
        }

    def detect_back_page_layout(self, pil_img: Image.Image) -> dict:
        """
        Tự động phát hiện cấu trúc động của trang mặt sau (Không dùng tọa độ cứng):
        - Câu 2: Các ô con (2a, 2b, hoặc 2a, 2b, 2c, 2d)
        - Câu 3: Nửa dưới toàn trang (hoặc 3a, 3b)
        """
        img = np.array(pil_img.convert("RGB"))
        h_img, w_img = img.shape[:2]
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        thresh = cv2.adaptiveThreshold(~gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 15, -2)

        h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (60, 1))
        h_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, h_kernel)
        v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 60))
        v_lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, v_kernel)

        table_structure = cv2.add(h_lines, v_lines)
        contours, _ = cv2.findContours(table_structure, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)

        boxes = []
        for c in contours:
            x, y, w, h = cv2.boundingRect(c)
            if w > 180 and h > 100:
                boxes.append((x, y, w, h))

        # Ô Câu 3 nằm ở nửa dưới, chiều rộng lớn (> 60% trang)
        bottom_boxes = [b for b in boxes if b[1] > h_img * 0.40 and b[2] > w_img * 0.6]
        bottom_boxes = sorted(bottom_boxes, key=lambda b: b[1])
        cau_3 = bottom_boxes[0] if bottom_boxes else (int(w_img * 0.05), int(h_img * 0.45), int(w_img * 0.90), int(h_img * 0.50))

        # Các ô của Câu 2 nằm ở phía trên (trước câu 3)
        c3_top = cau_3[1] if cau_3 else int(h_img * 0.5)
        c2_subboxes = [b for b in boxes if b[1] < c3_top - 20 and 300 < b[2] < w_img * 0.8 and b[3] > 150]
        c2_subboxes = sorted(c2_subboxes, key=lambda b: (round(b[1] / 150) * 150, b[0]))

        cau_2a = c2_subboxes[0] if len(c2_subboxes) >= 1 else None
        cau_2b = c2_subboxes[1] if len(c2_subboxes) >= 2 else None
        cau_2c = c2_subboxes[2] if len(c2_subboxes) >= 3 else None
        cau_2d = c2_subboxes[3] if len(c2_subboxes) >= 4 else None

        # Chia câu 3 thành 3a (nửa trên) và 3b (nửa dưới) nếu cần
        cau_3a = (cau_3[0], cau_3[1], cau_3[2], cau_3[3] // 2) if cau_3 else None
        cau_3b = (cau_3[0], cau_3[1] + cau_3[3] // 2, cau_3[2], cau_3[3] // 2) if cau_3 else None

        return {
            "câu_2a": cau_2a,
            "câu_2b": cau_2b,
            "câu_2c": cau_2c,
            "câu_2d": cau_2d,
            "câu_3": cau_3,
            "câu_3a": cau_3a,
            "câu_3b": cau_3b
        }

    def detect_mcq_cells(self, page_front: pymupdf.Page) -> list[tuple[float, float, float, float]]:
        """
        Fallback phát hiện tọa độ MCQ (points) nếu chưa dùng dynamic layout.
        """
        mcq_rects = []
        base_x = 112.8
        step_x = (578.0 - base_x) / 5.0
        for i in range(5):
            mcq_rects.append((base_x + i * step_x, 194.0, base_x + (i + 1) * step_x, 214.0))
        return mcq_rects

    def extract_essay_regions(self, page_front: pymupdf.Page, page_back: pymupdf.Page, has_4_subparts_c1: bool = False) -> dict:
        """
        Fallback phân vùng làm bài tự luận theo tọa độ PDF.
        """
        regions = {
            "câu_2a": (18.0, 82.0, 297.0, 376.0),
            "câu_2b": (298.0, 82.0, 578.0, 376.0),
            "câu_3a": (18.0, 415.0, 578.0, 600.0),
            "câu_3b": (18.0, 600.0, 578.0, 770.0),
        }
        if has_4_subparts_c1:
            regions["câu_1a"] = (18.0, 475.0, 297.0, 615.0)
            regions["câu_1b"] = (298.0, 475.0, 578.0, 615.0)
            regions["câu_1c"] = (18.0, 615.0, 297.0, 768.0)
            regions["câu_1d"] = (298.0, 615.0, 578.0, 768.0)
        else:
            regions["câu_1a"] = (18.0, 500.0, 297.0, 765.0)
            regions["câu_1b"] = (298.0, 500.0, 578.0, 765.0)

        return regions

    def stamp_score_and_comment(
        self,
        page: pymupdf.Page,
        score: float,
        comment: str,
        layout_cfg: dict,
        dynamic_score_rect: pymupdf.Rect = None,
        dynamic_comment_rect: pymupdf.Rect = None,
        ai_boxes: dict = None
    ):
        """
        Đóng dấu điểm đỏ căn giữa và lời nhận xét màu xanh đen vào trang mặt trước.
        Ưu tiên:
        1. Tọa độ Bounding Box trực tiếp từ Gemini VLM (ai_boxes)
        2. Tọa độ động (dynamic_rect) tự phát hiện bằng OpenCV
        3. Tọa độ cố định trong file cấu hình layout_cfg
        """
        score_cfg = layout_cfg.get("score_box", {})
        comment_cfg = layout_cfg.get("comment_box", {})

        score_rect = None
        comment_rect = None

        if ai_boxes and isinstance(ai_boxes, dict):
            box_d = ai_boxes.get("box_diem")
            box_lp = ai_boxes.get("box_loi_phe")
            if box_d and len(box_d) == 4:
                score_rect = convert_norm_box_to_rect(box_d, page)
            if box_lp and len(box_lp) == 4:
                comment_rect = convert_norm_box_to_rect(box_lp, page)

        if score_rect is None:
            if dynamic_score_rect is not None:
                score_rect = dynamic_score_rect
            else:
                score_rect = pymupdf.Rect(*score_cfg.get("rect", [29.0, 114.0, 128.0, 148.0]))

        if comment_rect is None:
            if dynamic_comment_rect is not None:
                comment_rect = dynamic_comment_rect
            else:
                comment_rect = pymupdf.Rect(*comment_cfg.get("rect", [138.0, 112.0, 560.0, 146.0]))

        # Dịch lùi xuống 1 cm (1 cm = 72 / 2.54 ~ 28.35 pt trong hệ tọa độ PDF)
        offset_cm = layout_cfg.get("offset_y_cm", 1.0)
        offset_y = offset_cm * (72.0 / 2.54)
        if offset_y != 0:
            score_rect = pymupdf.Rect(
                score_rect.x0,
                score_rect.y0 + offset_y,
                score_rect.x1,
                score_rect.y1 + offset_y
            )
            comment_rect = pymupdf.Rect(
                comment_rect.x0,
                comment_rect.y0 + offset_y,
                comment_rect.x1,
                comment_rect.y1 + offset_y
            )

        # Đảm bảo chiều cao tối thiểu cho ô điểm (để font 24 không bị tràn box) và ô nhận xét
        if score_rect.height < 42.0:
            score_rect = pymupdf.Rect(
                score_rect.x0,
                score_rect.y0,
                score_rect.x1,
                score_rect.y0 + 45.0
            )
        if comment_rect.height < 40.0:
            comment_rect = pymupdf.Rect(
                comment_rect.x0,
                comment_rect.y0,
                comment_rect.x1,
                comment_rect.y0 + 50.0
            )

        font_bold = score_cfg.get("font", "C:/Windows/Fonts/arialbd.ttf")
        font_regular = comment_cfg.get("font", "C:/Windows/Fonts/arial.ttf")

        score_color = tuple(score_cfg.get("color", [0.85, 0.0, 0.0]))
        comment_color = tuple(comment_cfg.get("color", [0.0, 0.18, 0.65]))

        score_str = f"{score:.2f}".rstrip("0").rstrip(".")

        # Ghi điểm số đỏ căn giữa
        res_score = page.insert_textbox(
            score_rect,
            score_str,
            fontname="score_font",
            fontfile=font_bold if os.path.exists(font_bold) else None,
            fontsize=score_cfg.get("fontsize", 24),
            color=score_color,
            align=pymupdf.TEXT_ALIGN_CENTER
        )
        if res_score < 0:
            fallback_score_rect = pymupdf.Rect(score_rect.x0 - 15, score_rect.y0, score_rect.x1 + 15, score_rect.y0 + 50)
            page.insert_textbox(
                fallback_score_rect,
                score_str,
                fontname="score_font",
                fontfile=font_bold if os.path.exists(font_bold) else None,
                fontsize=20,
                color=score_color,
                align=pymupdf.TEXT_ALIGN_CENTER
            )

        # Ghi nhận xét màu xanh đen căn trái
        res_comment = page.insert_textbox(
            comment_rect,
            comment,
            fontname="comment_font",
            fontfile=font_regular if os.path.exists(font_regular) else None,
            fontsize=comment_cfg.get("fontsize", 9.5),
            color=comment_color,
            align=pymupdf.TEXT_ALIGN_LEFT
        )
        if res_comment < 0:
            fallback_comment_rect = pymupdf.Rect(comment_rect.x0, comment_rect.y0, comment_rect.x1 + 20, comment_rect.y0 + 65)
            page.insert_textbox(
                fallback_comment_rect,
                comment,
                fontname="comment_font",
                fontfile=font_regular if os.path.exists(font_regular) else None,
                fontsize=8.5,
                color=comment_color,
                align=pymupdf.TEXT_ALIGN_LEFT
            )

    def stamp_question_badges(
        self,
        page_front: pymupdf.Page,
        page_back: pymupdf.Page,
        front_layout: dict,
        back_layout: dict,
        mcq_student: dict,
        mcq_rubric: dict,
        essay_data: dict,
        essay_rubric: dict
    ):
        """
        Dập con dấu kết luận [ĐÚNG] / [SAI] / [ĐÚNG 1 PHẦN] kèm điểm số và lời ghi chú sư phạm
        trực tiếp vào từng ô câu hỏi trên bài làm của học sinh (PDF).
        """
        font_bold = "C:/Windows/Fonts/arialbd.ttf"

        def _stamp_badge(page, box_target, text, status="dung", offset_y=0, note=""):
            if not box_target:
                return
            if isinstance(box_target, pymupdf.Rect):
                x2 = box_target.x1 - 6
                x1 = max(box_target.x0 + 6, x2 - 105)
                y2 = box_target.y1 - 6 - offset_y
                y1 = y2 - 15
            elif isinstance(box_target, (list, tuple)) and len(box_target) == 4:
                bx, by, bw, bh = box_target
                x2 = (bx + bw) / self.zoom - 6
                x1 = x2 - 105
                y2 = (by + bh) / self.zoom - 6 - offset_y
                y1 = y2 - 15
            else:
                return

            rect = pymupdf.Rect(x1, y1, x2, y2)

            if status == "dung":
                fill_c = (0.92, 0.98, 0.92)
                stroke_c = (0.15, 0.65, 0.2)
                text_c = (0.1, 0.5, 0.15)
            elif status == "sai":
                fill_c = (0.99, 0.92, 0.92)
                stroke_c = (0.85, 0.15, 0.15)
                text_c = (0.8, 0.1, 0.1)
            else:  # part
                fill_c = (1.0, 0.96, 0.88)
                stroke_c = (0.85, 0.5, 0.0)
                text_c = (0.75, 0.4, 0.0)

            page.draw_rect(rect, color=stroke_c, fill=fill_c, width=0.8, radius=0.25)
            page.insert_textbox(
                rect,
                text,
                fontname="badge_font",
                fontfile=font_bold if os.path.exists(font_bold) else None,
                fontsize=7.5,
                color=text_c,
                align=pymupdf.TEXT_ALIGN_CENTER
            )

            # In lời ghi chú ngắn sư phạm trực tiếp lên bài nếu có
            if note:
                note_w = 140
                note_rect = pymupdf.Rect(max(5.0, rect.x1 - note_w), rect.y1 + 1, rect.x1, min(page.rect.height, rect.y1 + 11))
                page.insert_textbox(
                    note_rect,
                    str(note)[:40],
                    fontname="note_font",
                    fontfile=font_bold if os.path.exists(font_bold) else None,
                    fontsize=6.5,
                    color=text_c,
                    align=pymupdf.TEXT_ALIGN_RIGHT
                )

        # 1. Trắc nghiệm: Đánh dấu Đ / S trên từng ô đáp án
        mcq_cells = front_layout.get("mcq_cells", [])
        if mcq_cells and len(mcq_cells) >= 5 and mcq_rubric:
            for i, cell in enumerate(mcq_cells[:5]):
                q_idx = str(i + 1)
                st_ans = str(mcq_student.get(q_idx, "")).strip().upper()
                corr_ans = str(mcq_rubric.get(q_idx, "")).strip().upper()
                is_corr = (st_ans == corr_ans and len(st_ans) > 0)
                bx, by, bw, bh = cell
                x2 = (bx + bw) / self.zoom - 2
                x1 = x2 - 16
                y1 = by / self.zoom + 2
                y2 = y1 + 10
                rect = pymupdf.Rect(x1, y1, x2, y2)
                txt = "Đ" if is_corr else "S"
                col = (0.1, 0.6, 0.15) if is_corr else (0.85, 0.1, 0.1)
                fill_c = (0.92, 0.98, 0.92) if is_corr else (0.99, 0.92, 0.92)
                page_front.draw_rect(rect, color=col, fill=fill_c, width=0.6, radius=0.3)
                page_front.insert_textbox(
                    rect,
                    txt,
                    fontname="mcq_badge",
                    fontfile=font_bold if os.path.exists(font_bold) else None,
                    fontsize=6.5,
                    color=col,
                    align=pymupdf.TEXT_ALIGN_CENTER
                )

        def _get_score(val):
            if isinstance(val, dict):
                d = val.get("diem")
                if d is not None:
                    try:
                        return float(d)
                    except (ValueError, TypeError):
                        return 0.0
                return 0.0
            if val is not None and val != "":
                try:
                    return float(val)
                except (ValueError, TypeError):
                    return 0.0
            return 0.0

        # 2. Tự luận Trang 1 (Câu 1a, 1b, 1c, 1d)
        for q_k in ["câu_1a", "câu_1b", "câu_1c", "câu_1d"]:
            if q_k not in essay_rubric:
                continue
            q_val = essay_data.get(q_k, {})
            score = _get_score(q_val)
            max_s = float(essay_rubric.get(q_k, {}).get("max_score", 1.25))
            if score >= max_s - 1e-4:
                txt = f"+{score:.3g}đ"
                st = "dung"
            elif score > 0:
                txt = f"+{score:.3g}đ"
                st = "part"
            else:
                txt = "0đ"
                st = "sai"
            note_str = q_val.get("ghi_chu_in_bai", "") if isinstance(q_val, dict) else ""
            ai_box = q_val.get("box") if isinstance(q_val, dict) else None
            box_target = convert_norm_box_to_rect(ai_box, page_front) if (ai_box and len(ai_box) == 4) else front_layout.get(q_k)
            _stamp_badge(page_front, box_target, txt, st, note=note_str)

        # 3. Tự luận Trang 2 (Câu 2a, 2b, 2c, 2d)
        for q_k in ["câu_2a", "câu_2b", "câu_2c", "câu_2d"]:
            if q_k not in essay_rubric:
                continue
            q_val = essay_data.get(q_k, {})
            score = _get_score(q_val)
            max_s = float(essay_rubric.get(q_k, {}).get("max_score", 1.25))
            if score >= max_s - 1e-4:
                txt = f"+{score:.3g}đ"
                st = "dung"
            elif score > 0:
                txt = f"+{score:.3g}đ"
                st = "part"
            else:
                txt = "0đ"
                st = "sai"
            note_str = q_val.get("ghi_chu_in_bai", "") if isinstance(q_val, dict) else ""
            ai_box = q_val.get("box") if isinstance(q_val, dict) else None
            box_target = convert_norm_box_to_rect(ai_box, page_back) if (ai_box and len(ai_box) == 4) else back_layout.get(q_k)
            _stamp_badge(page_back, box_target, txt, st, note=note_str)

        # 4. Tự luận Trang 2 (Câu 3 hoặc Câu 3a, 3b)
        cau_3_box = back_layout.get("câu_3")
        if "câu_3" in essay_rubric:
            q_val = essay_data.get("câu_3") or essay_data.get("câu_3a", {})
            score = _get_score(q_val)
            max_s = float(essay_rubric.get("câu_3", {}).get("max_score", 2.5))
            if score >= max_s - 1e-4:
                txt = f"+{score:.3g}đ"
                st = "dung"
            elif score > 0:
                txt = f"+{score:.3g}đ"
                st = "part"
            else:
                txt = "0đ"
                st = "sai"
            note_str = q_val.get("ghi_chu_in_bai", "") if isinstance(q_val, dict) else ""
            ai_box = q_val.get("box") if isinstance(q_val, dict) else None
            box_target = convert_norm_box_to_rect(ai_box, page_back) if (ai_box and len(ai_box) == 4) else cau_3_box
            _stamp_badge(page_back, box_target, txt, st, note=note_str)
        else:
            for q_k, off_y, prefix in [("câu_3b", 0, "3b: "), ("câu_3a", 18, "3a: ")]:
                if q_k not in essay_rubric:
                    continue
                q_val = essay_data.get(q_k, {})
                score = _get_score(q_val)
                max_s = float(essay_rubric.get(q_k, {}).get("max_score", 1.25))
                if score >= max_s - 1e-4:
                    txt = f"{prefix}+{score:.3g}đ"
                    st = "dung"
                elif score > 0:
                    txt = f"{prefix}+{score:.3g}đ"
                    st = "part"
                else:
                    txt = f"{prefix}0đ"
                    st = "sai"
                note_str = q_val.get("ghi_chu_in_bai", "") if isinstance(q_val, dict) else ""
                ai_box = q_val.get("box") if isinstance(q_val, dict) else None
                box_target = convert_norm_box_to_rect(ai_box, page_back) if (ai_box and len(ai_box) == 4) else cau_3_box
                _stamp_badge(page_back, box_target, txt, st, offset_y=off_y, note=note_str)

    def split_student_pdf(
        self,
        doc: pymupdf.Document,
        front_page_idx: int,
        back_page_idx: int,
        out_path: str
    ):
        """
        Tách riêng bài thi 2 trang cho học sinh: Mặt trước luôn là Trang 1, Mặt sau là Trang 2.
        """
        doc_hs = pymupdf.open()
        if front_page_idx is not None and 0 <= front_page_idx < len(doc):
            doc_hs.insert_pdf(doc, from_page=front_page_idx, to_page=front_page_idx)
        if back_page_idx is not None and 0 <= back_page_idx < len(doc):
            doc_hs.insert_pdf(doc, from_page=back_page_idx, to_page=back_page_idx)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        doc_hs.save(out_path, garbage=4, deflate=True, clean=True)
        doc_hs.close()


def smart_pair_exam_pages(doc: pymupdf.Document, page_map: dict = None) -> list:
    """
    Thuật toán ghép cặp trang bài thi thông minh (Smart Exam Page Pairing):
    - Tự động nhận diện cấu trúc Trang 1 (Trắc nghiệm + Đề mục) và Trang 2 (Tự luận mở rộng).
    - Tự động phát hiện và nắn lại các bài thi bị quét đảo ngược mặt (Trang 2 trước, Trang 1 sau).
    - Tự động tách riêng các bài thi nộp đơn 1 trang (không làm lệch pha các bài tiếp theo).
    - Trả về danh sách các cặp bài: [{'idx': i, 'p_front': p1, 'p_back': p2, 'type': str}] (1-indexed).
    """
    total_pages = len(doc)
    if not page_map:
        # Nếu chưa có bản đồ trang, fallback mặc định ghép từng cặp 2 trang
        pairs = []
        for i in range(total_pages // 2):
            pairs.append({
                "idx": i,
                "p_front": 2 * i + 1,
                "p_back": 2 * i + 2,
                "type": "Mặc định (2 trang liên tiếp)"
            })
        return pairs

    pairs = []
    p = 1
    idx_counter = 0

    while p <= total_pages:
        cur = page_map.get(str(p), {})
        cur_t = cur.get("loai_trang", 1)

        if cur_t == 1:
            if p + 1 <= total_pages:
                next_info = page_map.get(str(p + 1), {})
                next_t = next_info.get("loai_trang", 2)
                if next_t == 2:
                    pairs.append({
                        "idx": idx_counter,
                        "p_front": p,
                        "p_back": p + 1,
                        "type": "Cặp chuẩn (1 -> 2)"
                    })
                    idx_counter += 1
                    p += 2
                    continue
                else:
                    # Trang tiếp theo lại là Trang 1 -> Bài hiện tại nộp đơn 1 trang!
                    pairs.append({
                        "idx": idx_counter,
                        "p_front": p,
                        "p_back": None,
                        "type": "Đơn (Chỉ có Trang 1)"
                    })
                    idx_counter += 1
                    p += 1
                    continue
            else:
                pairs.append({
                    "idx": idx_counter,
                    "p_front": p,
                    "p_back": None,
                    "type": "Đơn (Chỉ có Trang 1)"
                })
                idx_counter += 1
                p += 1
                continue

        elif cur_t == 2:
            if p + 1 <= total_pages:
                next_info = page_map.get(str(p + 1), {})
                next_t = next_info.get("loai_trang", 1)
                if next_t == 1:
                    # Bị quét lộn ngược mặt: Trang 2 trước, Trang 1 sau -> Nắn lại
                    pairs.append({
                        "idx": idx_counter,
                        "p_front": p + 1,
                        "p_back": p,
                        "type": "Đảo ngược (2 -> 1, đã nắn lại)"
                    })
                    idx_counter += 1
                    p += 2
                    continue
                else:
                    pairs.append({
                        "idx": idx_counter,
                        "p_front": None,
                        "p_back": p,
                        "type": "Đơn (Chỉ có Trang 2)"
                    })
                    idx_counter += 1
                    p += 1
                    continue
            else:
                pairs.append({
                    "idx": idx_counter,
                    "p_front": None,
                    "p_back": p,
                    "type": "Đơn (Chỉ có Trang 2)"
                })
                idx_counter += 1
                p += 1
                continue
        else:
            # Trang 0 (trang trắng / bìa rác)
            p += 1

    return pairs


