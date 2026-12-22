import re
import unicodedata


def fold_vn(text: str) -> str:
    """Chuyển chuỗi tiếng Việt sang chữ thường không dấu, gọn khoảng trắng."""
    if not text:
        return ""
    s = str(text).replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = re.sub(r"[^a-zA-Z0-9]+", " ", s).strip().lower()
    return re.sub(r"\s+", " ", s)


def normalize_student_id(raw_id: str) -> str:
    """Chuẩn hóa mã học sinh viết tay (VD: 'MQ 25/06/2013' -> 'MQ25062013', 'mq-2506' -> 'MQ2506')."""
    if not raw_id:
        return ""
    s = str(raw_id).strip().replace("đ", "D").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = re.sub(r"[^A-Za-z0-9]+", "", s).upper()
    if len(s) < 3 or s in {"NONE", "NULL", "NA", "KHONG", "CHUA"}:
        return ""
    return s


def generate_student_id(full_name: str, dob: str = "", short: bool = False) -> str:
    """
    Tự động tạo Mã HS theo quy ước: 2 chữ cái đầu của 2 từ cuối tên + ngày sinh DDMMYYYY (hoặc DDMM nếu short=True).
    Ví dụ: ('Nguyễn Minh Quân', '25/06/2013') -> 'MQ25062013' (short=True -> 'MQ2506').
    """
    words = [w for w in fold_vn(full_name).split() if w]
    if not words:
        return ""
    tail = words[-2:] if len(words) >= 2 else words
    initials = "".join(w[0].upper() for w in tail if w)

    digits = ""
    if dob:
        parts = re.findall(r"\d+", str(dob))
        if len(parts) >= 3:
            d, m, y = int(parts[0]), int(parts[1]), parts[2]
            if len(y) == 2:
                y = "20" + y
            digits = f"{d:02d}{m:02d}" if short else f"{d:02d}{m:02d}{y}"
        elif len(parts) == 2:
            d, m = int(parts[0]), int(parts[1])
            digits = f"{d:02d}{m:02d}"
        elif len(parts) == 1:
            raw_d = parts[0]
            if len(raw_d) == 8:
                digits = raw_d[:4] if short else raw_d
            elif len(raw_d) == 4:
                digits = raw_d
    return f"{initials}{digits}" if digits else ""


def extract_roster_entry(row: dict) -> dict:
    """Chuẩn hóa 1 dòng CSV danh sách học sinh (hỗ trợ cả file cũ chỉ có Họ tên lẫn file mới có Ma_HS / Ngày sinh)."""
    if not isinstance(row, dict):
        return {"name": str(row or "").strip(), "ma_hs": "", "ma_hs_short": "", "dob": "", "group": ""}

    def _pick(*keys):
        for k in keys:
            if k in row and row[k] is not None and str(row[k]).strip():
                return str(row[k]).strip()
        # Fallback không phân biệt hoa thường
        low_map = {str(k).strip().lower(): str(v).strip() for k, v in row.items() if k and v is not None}
        for k in keys:
            v = low_map.get(k.lower(), "")
            if v:
                return v
        return ""

    name = _pick("Họ và tên", "Ho va ten", "Họ tên", "Ho ten", "Tên", "Ten", "name")
    dob = _pick("Ngày sinh", "Ngay sinh", "DOB", "dob")
    group = _pick("Nhóm lớp", "Nhom lop", "Lớp", "Lop", "group")
    raw_id = _pick("Ma_HS", "Mã HS", "Mã học sinh", "Ma hoc sinh", "ma_hs", "ID", "id")

    ma_hs = normalize_student_id(raw_id)
    if not ma_hs and name and dob:
        ma_hs = generate_student_id(name, dob, short=False)

    ma_hs_short = ""
    m_full = re.match(r"^([A-Z]{1,4})(\d{4})\d{4}$", ma_hs)
    if m_full:
        ma_hs_short = m_full.group(1) + m_full.group(2)
    elif re.match(r"^([A-Z]{1,4})(\d{4})$", ma_hs):
        ma_hs_short = ma_hs

    return {
        "name": name,
        "ma_hs": ma_hs,
        "ma_hs_short": ma_hs_short,
        "dob": dob,
        "group": group,
    }


def _levenshtein_le1(a: str, b: str) -> bool:
    """Kiểm tra khoảng cách chỉnh sửa (edit distance) giữa 2 chuỗi số <= 1."""
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        return sum(1 for x, y in zip(a, b) if x != y) <= 1
    # Chèn/xóa 1 ký tự (VD: thiếu số 0 ở tháng: '2562013' vs '25062013')
    if la > lb:
        a, b = b, a
    i = j = diff = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            i += 1
            j += 1
        else:
            diff += 1
            if diff > 1:
                return False
            j += 1
    return True


def _split_id_parts(code: str) -> tuple:
    m = re.match(r"^([A-Z]+)(\d+)$", code or "")
    if not m:
        return "", ""
    return m.group(1), m.group(2)


def match_student_by_id(raw_id: str, roster_entries: list) -> dict | None:
    """
    Đối chiếu Mã HS học sinh viết trên bài với danh sách lớp:
      1. Khớp chính xác 100% (VD: MQ25062013 == MQ25062013)
      2. Khớp bản rút gọn 6 ký tự (VD: MQ2506 <-> MQ25062013) nếu duy nhất trong danh sách
      3. Khớp dung sai 1 chữ số (VD: viết thiếu số 0: MQ2562013 -> MQ25062013, hoặc nhầm 0/6) khi trùng chữ cái đầu & duy nhất
    """
    code = normalize_student_id(raw_id)
    if not code or len(code) < 4 or not roster_entries:
        return None

    # Chuẩn hóa đầu vào (chấp nhận cả list[dict] từ CSV lẫn list[dict] đã extract)
    entries = [
        e if ("ma_hs" in e and "name" in e) else extract_roster_entry(e)
        for e in roster_entries
        if isinstance(e, dict)
    ]
    entries = [e for e in entries if e.get("ma_hs")]
    if not entries:
        return None

    # 1. Exact match trên mã đầy đủ
    exact = [e for e in entries if e["ma_hs"] == code]
    if len(exact) == 1:
        return exact[0]

    # 2. Match mã ngắn DDMM (VD: HS ghi MQ2506 trong khi CSV lưu MQ25062013, hoặc ngược lại)
    code_p, code_d = _split_id_parts(code)
    code_short = (code_p + code_d[:4]) if (code_p and len(code_d) >= 4) else ""
    short_hits = [
        e for e in entries
        if (e.get("ma_hs_short") and (e["ma_hs_short"] == code or (code_short and e["ma_hs_short"] == code_short)))
    ]
    if len(short_hits) == 1:
        return short_hits[0]

    # 3. Dung sai 1 chữ số (viết thiếu số 0 hoặc OCR nhầm 1 số) nhưng BẮT BUỘC trùng phần chữ cái đầu
    if code_p and len(code_d) >= 4:
        fuzzy_hits = []
        for e in entries:
            ep, ed = _split_id_parts(e["ma_hs"])
            if ep != code_p:
                continue
            if _levenshtein_le1(code_d, ed):
                fuzzy_hits.append(e)
            elif len(ed) == 8 and len(code_d) <= 5 and _levenshtein_le1(code_d, ed[:4]):
                fuzzy_hits.append(e)
        if len(fuzzy_hits) == 1:
            return fuzzy_hits[0]

    return None


def is_plausible_student_id_for_name(raw_id: str, full_name: str) -> bool:
    """
    Kiểm tra chặt chẽ trước khi tự động học & lưu Ma_HS vào CSV:
      1. Đúng mẫu <1-4 chữ cái><DDMM> hoặc <1-4 chữ cái><DDMMYYYY>
      2. Ngày (01..31), tháng (01..12), năm (nếu có: 2005..2022) hợp lệ
      3. Phần chữ cái khớp chữ cái đầu của Họ tên (2 từ cuối, toàn bộ họ tên, hoặc họ+tên)
    """
    code = normalize_student_id(raw_id)
    if not code or not full_name:
        return False
    m = re.match(r"^([A-Z]{1,4})(\d{4})(\d{4})?$", code)
    if not m:
        return False
    letters, ddmm, yyyy = m.group(1), m.group(2), m.group(3)
    day, month = int(ddmm[:2]), int(ddmm[2:])
    if not (1 <= day <= 31 and 1 <= month <= 12):
        return False
    if yyyy:
        yr = int(yyyy)
        if not (2005 <= yr <= 2022):
            return False

    words = [w for w in fold_vn(full_name).split() if w]
    if not words:
        return False
    all_init = "".join(w[0].upper() for w in words)
    tail2_init = "".join(w[0].upper() for w in words[-2:]) if len(words) >= 2 else all_init
    tail3_init = "".join(w[0].upper() for w in words[-3:]) if len(words) >= 3 else all_init
    first_last = (words[0][0] + words[-1][0]).upper() if len(words) >= 2 else all_init
    valid_prefixes = {all_init, tail2_init, tail3_init, first_last, words[-1][0].upper()}
    return letters in valid_prefixes


def auto_learn_ids_to_roster_csv(csv_path: str, learned_pairs: list) -> list:
    """
    Tự động học & bổ sung cột Ma_HS vào file danh_sach_*.csv cho các học sinh
    đã khớp danh sách lớp và có ghi Mã HS hợp lệ trên bài thi (KHÔNG ghi đè mã đã có sẵn).
    learned_pairs: list of (student_name_in_roster, raw_ma_hs)
    Trả về danh sách [(name, ma_hs), ...] vừa học mới.
    """
    import csv
    import os
    if not csv_path or not os.path.exists(csv_path) or not learned_pairs:
        return []

    try:
        with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            fieldnames = list(reader.fieldnames or [])
            rows = list(reader)
    except Exception:
        return []

    if not rows or not fieldnames:
        return []

    # Chuẩn bị cột Ma_HS (giữ tên cột hiện có nếu đã tồn tại)
    id_col = next((c for c in fieldnames if c.strip().lower() in ("ma_hs", "mã hs", "mã học sinh")), None)
    if not id_col:
        id_col = "Ma_HS"
        fieldnames.append(id_col)

    name_col = next((c for c in fieldnames if c.strip().lower() in ("họ và tên", "ho va ten", "họ tên", "tên")), fieldnames[0])

    # Lập bản đồ tên chuẩn hóa -> index dòng & tập mã đã dùng
    used_ids = set()
    row_by_folded = {}
    for idx, row in enumerate(rows):
        nm = (row.get(name_col) or "").strip()
        if nm:
            row_by_folded[fold_vn(nm)] = idx
        ex_id = normalize_student_id(row.get(id_col, ""))
        if ex_id:
            used_ids.add(ex_id)

    newly_learned = []
    for st_name, raw_id in learned_pairs:
        code = normalize_student_id(raw_id)
        if not code or code in used_ids:
            continue
        fk = fold_vn(st_name)
        if fk not in row_by_folded:
            continue
        r_idx = row_by_folded[fk]
        row = rows[r_idx]
        if normalize_student_id(row.get(id_col, "")):
            continue  # Không ghi đè mã đã xác nhận trước đó
        real_name = (row.get(name_col) or st_name).strip()
        if not is_plausible_student_id_for_name(code, real_name):
            continue
        row[id_col] = code
        used_ids.add(code)
        newly_learned.append((real_name, code))

    if newly_learned:
        try:
            with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                for row in rows:
                    writer.writerow({k: row.get(k, "") for k in fieldnames})
        except Exception:
            return []

    return newly_learned

