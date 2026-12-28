import os
import re
import csv
import sys
import json
import time
import shutil
import argparse
import subprocess
import unicodedata
import pymupdf

if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

DEFAULT_LOCAL_DRIVE_ROOT = r"G:\My Drive\DIEM THI"
DEFAULT_CLOUD_ROOT_ID = "1OpbQF2sz8SJEzDo4xwFMUWvPDyqDfgu4"
DEFAULT_SCHOOL_YEAR = "2026-2027"
DEFAULT_PORTFOLIO_ROOT_NAME = "HO_SO_HOC_SINH"

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(REPO_ROOT, "configs", "drive_index.json")


def _load_index() -> dict:
    if os.path.exists(INDEX_PATH):
        try:
            with open(INDEX_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "local_root": DEFAULT_LOCAL_DRIVE_ROOT,
        "cloud_root_id": DEFAULT_CLOUD_ROOT_ID,
        "school_year": DEFAULT_SCHOOL_YEAR,
        "folders": {},
        "shared_groups": {}
    }


def _save_index(idx: dict):
    os.makedirs(os.path.dirname(INDEX_PATH), exist_ok=True)
    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=2)


def canonicalize_class_group(lop_num: str, raw_scan_or_group: str = None, is_thi_thu: bool = False) -> str:
    """Chuẩn hóa tên nhóm lớp thống nhất giữa mọi tuần (VD: 6_KT/KT/6KT -> 6KT; HA_TAN/HT -> 9HT; TTS -> 7TS; KR/DH/MS/MH -> xKR)."""
    if is_thi_thu:
        return f"{lop_num}_THI_THU"
    if not raw_scan_or_group:
        return "Bai_Le"

    base = os.path.splitext(os.path.basename(str(raw_scan_or_group)))[0]
    # Bỏ các hậu tố số scan lặp như _0001, _0001_0001, 0001
    prefix = re.sub(r"(?:[_\-\s]*\d+)+$", "", base).strip().upper()
    prefix = re.sub(r"[\-\s]+", "_", prefix).strip("_")
    if not prefix or prefix in ["SCAN", "FILE", "ONLINE", "BAI_LE"]:
        return "Bai_Le"

    # Bỏ tiền tố số khối nếu viết kiểu 6_KT, 7_KT, 9_HT, 6KT, 7TS...
    m_grade = re.match(rf"^{re.escape(str(lop_num))}_?([A-Z][A-Z0-9_]*)$", prefix)
    core = m_grade.group(1) if m_grade else prefix

    alias_map = {
        "KT": "KT",
        "KIM_THANH": "KT",
        "TS": "TS",
        "TTS": "TS",
        "TAY_SON": "TS",
        "HT": "HT",
        "HA_TAN": "HT",
        "LOP_HA_TAN": "HT",
        "KR": "KR",
        "DH": "KR",
        "MS": "KR",
        "MH": "KR",
        "MINH_SON": "KR",
        "DUCTHINH": "KR",
        "THONG_HUY": "KR",
        "HUY_THONG": "KR",
        "MP": "MP",
    }
    norm_core = alias_map.get(core, core)
    if lop_num == "KHAC":
        return norm_core
    if norm_core.startswith(str(lop_num)):
        return norm_core
    return f"{lop_num}{norm_core}"


def resolve_drive_route(
    source_path: str,
    exam_info: dict = None,
    scan_name: str = None,
    custom_group: str = None,
    school_year: str = None
) -> dict:
    """
    Tự động định tuyến bài chấm theo cây thư mục chuẩn:
      <Năm học> / <Tuần> / <Khối> / <Nhóm lớp_Buổi>
    Ví dụ:
      - LOP_9/Tuan_14/Buoi_01 + ht_0001  -> 2026-2027 / Tuan_14 / LOP_9 / 9HT_Buoi_01
      - LOP_9_THI_THU/BUOI_2 + Scan_0001 -> 2026-2027 / Thi_Thu / LOP_9 / 9_THI_THU_Buoi_02
      - LOP_3/TUAN_14/FILE (Toán 4)      -> 2026-2027 / Tuan_14 / LOP_4 / Bai_Le
    """
    norm = os.path.abspath(source_path).replace("\\", "/")
    sy = school_year or os.getenv("DRIVE_SCHOOL_YEAR", DEFAULT_SCHOOL_YEAR)

    is_thi_thu = "thi_thu" in norm.lower()
    tuan_m = re.search(r"Tuan_(\d+)", norm, re.IGNORECASE)
    buoi_m = re.search(r"Buoi_(\d+)", norm, re.IGNORECASE)
    lop_path_m = re.search(r"LOP_(\d+)", norm, re.IGNORECASE)

    # Ưu tiên Khối từ exam_info.subject nếu là bài lẻ (VD: Toán 4 đang đặt trong LOP_3)
    lop_num = None
    if exam_info and exam_info.get("subject"):
        sub_m = re.search(r"Toán\s*(\d+)", str(exam_info["subject"]), re.IGNORECASE)
        if sub_m:
            lop_num = sub_m.group(1)
    if not lop_num and lop_path_m:
        lop_num = lop_path_m.group(1)
    if not lop_num:
        lop_num = "KHAC"

    grade_folder = f"LOP_{lop_num}" if lop_num != "KHAC" else "KHAC"

    # Xác định nhóm lớp đã chuẩn hóa
    if custom_group:
        group_folder = custom_group
    else:
        group_folder = canonicalize_class_group(lop_num, scan_name, is_thi_thu=is_thi_thu)

    # Xác định thư mục Tuần (cấp 2), Nhóm lớp_Buổi (cấp 4) và tiền tố file theo buổi
    if tuan_m:
        week_folder = f"Tuan_{int(tuan_m.group(1)):02d}"
    elif is_thi_thu:
        week_folder = "Thi_Thu"
    else:
        week_folder = "Khac"

    if buoi_m:
        buoi_num = int(buoi_m.group(1))
        buoi_str = f"Buoi_{buoi_num:02d}"
        class_session_folder = f"{group_folder}_{buoi_str}"
        session_file_prefix = f"{week_folder}_{buoi_str}"
        if tuan_m:
            session_code = f"{int(tuan_m.group(1)):02d}{buoi_num:02d}"
        elif is_thi_thu:
            session_code = f"TT{buoi_num:02d}"
        else:
            session_code = f"B{buoi_num:02d}"
    else:
        class_session_folder = group_folder
        session_file_prefix = week_folder
        if tuan_m:
            session_code = f"{int(tuan_m.group(1)):02d}01"
        elif is_thi_thu:
            session_code = "TT01"
        else:
            session_code = "0101"

    return {
        "school_year": sy,
        "week": week_folder,
        "grade": grade_folder,
        "group": group_folder,
        "session": class_session_folder,
        "session_file_prefix": session_file_prefix,
        "session_code": session_code,
        "has_explicit_buoi": bool(buoi_m),
        "week_num": int(tuan_m.group(1)) if tuan_m else None,
        "parts": [sy, week_folder, grade_folder, class_session_folder],
        "rel_path": os.path.join(sy, week_folder, grade_folder, class_session_folder)
    }


def render_bang_diem_pdf(bang_diem_md_path: str, out_pdf_path: str) -> bool:
    """Chuyển BANG_DIEM.md thành 00_BANG_DIEM.pdf gọn đẹp để phụ huynh mở đọc trực tiếp trên điện thoại."""
    if not os.path.exists(bang_diem_md_path):
        return False
    try:
        lines = open(bang_diem_md_path, "r", encoding="utf-8").read().splitlines()
        title = "BẢNG ĐIỂM CHI TIẾT"
        rows = []
        headers = []
        for ln in lines:
            s = ln.strip()
            if s.startswith("# "):
                title = s[2:].strip()
            elif s.startswith("|") and s.endswith("|"):
                cells = [c.strip() for c in s.strip("|").split("|")]
                if all(re.match(r"^:?-+:?$", c) for c in cells):
                    continue
                if not headers:
                    headers = [c for c in cells if "File PDF" not in c]
                else:
                    # Drop the local file:/// PDF link column so mobile parents see a clean score table
                    clean_cells = []
                    for c in cells[:len(headers)]:
                        c = re.sub(r"\*\*([^*]+)\*\*", r"\1", c)
                        c = re.sub(r"`([^`]+)`", r"\1", c)
                        c = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", c)
                        clean_cells.append(c)
                    rows.append(clean_cells)

        if not rows:
            return False

        # Compute summary stats from score column (last column)
        scores = []
        for r in rows:
            try:
                scores.append(float(r[-1].replace(",", ".")))
            except Exception:
                pass
        stat_html = ""
        if scores:
            avg = sum(scores) / len(scores)
            stat_html = (
                f"<p class='stats'>Tổng số bài: <b>{len(scores)}</b> &nbsp;|&nbsp; "
                f"Cao nhất: <b>{max(scores):g}đ</b> &nbsp;|&nbsp; "
                f"Thấp nhất: <b>{min(scores):g}đ</b> &nbsp;|&nbsp; "
                f"Trung bình: <b>{avg:.2f}đ</b></p>"
            )

        th_html = "".join(f"<th>{h}</th>" for h in headers)
        tr_html = []
        for idx, r in enumerate(rows):
            bg = "#f7f9fc" if idx % 2 == 1 else "#ffffff"
            tds = []
            for ci, val in enumerate(r):
                cls = "num" if ci == 0 or ci >= len(headers) - 3 else "name"
                if ci == len(headers) - 1:
                    cls = "score"
                tds.append(f"<td class='{cls}'>{val}</td>")
            tr_html.append(f"<tr style='background:{bg};'>{''.join(tds)}</tr>")

        html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
body {{ font-family: Arial, sans-serif; font-size: 10.5pt; color: #1f2937; }}
h1 {{ font-size: 14pt; color: #1e3a8a; text-align: center; margin-bottom: 4pt; }}
.stats {{ text-align: center; font-size: 10pt; color: #374151; margin-top: 0; margin-bottom: 10pt; }}
table {{ width: 100%; border-collapse: collapse; }}
th {{ background: #1e3a8a; color: #ffffff; padding: 6pt 5pt; border: 1px solid #cbd5e1; font-size: 10pt; }}
td {{ padding: 4.5pt 5pt; border: 1px solid #cbd5e1; font-size: 10pt; }}
td.num {{ text-align: center; }}
td.name {{ text-align: left; font-weight: bold; }}
td.score {{ text-align: center; font-weight: bold; color: #b91c1c; }}
</style></head><body>
<h1>{title}</h1>
{stat_html}
<table>
<thead><tr>{th_html}</tr></thead>
<tbody>{''.join(tr_html)}</tbody>
</table>
</body></html>"""

        story = pymupdf.Story(html=html)
        writer = pymupdf.DocumentWriter(out_pdf_path)
        mediabox = pymupdf.paper_rect("a4")
        where = mediabox + (36, 36, -36, -36)
        more = 1
        while more:
            dev = writer.begin_page(mediabox)
            more, _ = story.place(where)
            story.draw(dev)
            writer.end_page()
        writer.close()
        return os.path.exists(out_pdf_path)
    except Exception as e:
        print(f" [!] Không xuất được 00_BANG_DIEM.pdf: {e}", flush=True)
        return False


def _run_gdrive(args: list, retries: int = 4) -> dict | list | str:
    """Gọi CLI gdrive có tự động retry khi gặp rate limit thoáng qua."""
    last_err = ""
    for attempt in range(retries):
        proc = subprocess.run(
            ["gdrive"] + args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60
        )
        if proc.returncode == 0:
            out = proc.stdout.strip()
            if "--json" in args:
                return json.loads(out) if out else []
            return out
        last_err = (proc.stderr or proc.stdout).strip()
        if "rateLimitExceeded" in last_err or "RATE_LIMIT_EXCEEDED" in last_err or "429" in last_err:
            wait_s = 3 + attempt * 3
            print(f" [!] Drive API rate-limit, chờ {wait_s}s...", flush=True)
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"gdrive {' '.join(args)} lỗi: {last_err}")
    raise RuntimeError(f"gdrive {' '.join(args)} thất bại sau {retries} lần thử: {last_err}")


def _find_child_folder_id(parent_id: str, name: str, wait_sec: int = 20) -> str | None:
    """Tìm folder con có tên khớp chính xác trong parent_id, có chờ Drive Desktop sync nếu vừa tạo cục bộ."""
    deadline = time.time() + wait_sec
    while True:
        items = _run_gdrive(["readonly", "ls", parent_id, "--max", "200", "--json"])
        if isinstance(items, list):
            for it in items:
                if it.get("mimeType") == "application/vnd.google-apps.folder" and it.get("name") == name:
                    return it.get("id")
        if time.time() >= deadline:
            return None
        time.sleep(2.5)


def _ensure_anyone_reader(folder_id: str, idx: dict, group_key: str) -> bool:
    """Bật quyền 'Bất kỳ ai có đường liên kết đều xem được' 1 lần duy nhất ở cấp Nhóm lớp."""
    if idx.get("shared_groups", {}).get(group_key) == folder_id:
        return True
    try:
        perms = _run_gdrive(["readonly", "permissions", folder_id, "--json"])
        if isinstance(perms, list) and any(p.get("type") == "anyone" for p in perms):
            idx.setdefault("shared_groups", {})[group_key] = folder_id
            _save_index(idx)
            return True
    except Exception:
        pass
    _run_gdrive(["mutate", "share", folder_id, "--type", "anyone", "--role", "reader", "--notify=false"])
    idx.setdefault("shared_groups", {})[group_key] = folder_id
    _save_index(idx)
    return True


def _fold_vn(text: str) -> str:
    """Chuyển tên tiếng Việt sang chữ thường không dấu, chuẩn hóa khoảng trắng để so khớp chính xác."""
    if not text:
        return ""
    s = str(text).replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = re.sub(r"[^a-zA-Z0-9]+", " ", s).strip().lower()
    return re.sub(r"\s+", " ", s)


def _has_vn_diacritics(text: str) -> bool:
    return any(ord(c) > 127 for c in str(text or ""))


def _vn_title_case(text: str) -> str:
    """Chuẩn hóa viết hoa đầu mỗi từ cho tên tiếng Việt (VD: 'KHÁNH THI' -> 'Khánh Thi')."""
    s = re.sub(r"\s+", " ", str(text or "").strip())
    if not s:
        return ""
    # Nếu toàn bộ chữ hoa hoặc toàn bộ chữ thường, chuẩn hóa lại từng từ
    letters = [c for c in s if c.isalpha()]
    if letters and (all(c.isupper() for c in letters) or all(c.islower() for c in letters)):
        return " ".join(w[0].upper() + w[1:].lower() if len(w) > 1 else w.upper() for w in s.split(" "))
    # Vẫn chuẩn hóa nếu có từ bị viết toàn chữ hoa lẻ tẻ
    out = []
    for w in s.split(" "):
        if len(w) > 1 and w.isupper():
            out.append(w[0].upper() + w[1:].lower())
        else:
            out.append(w)
    return " ".join(out)


def _sanitize_folder_name(name: str) -> str:
    """Làm sạch tên thư mục hợp lệ trên Windows & Google Drive; gom tên không đọc được vào _Chua_Ro_Ten."""
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', " ", str(name or ""))
    # Bỏ tiền tố mã đề kiểu 1401_minh_sang -> minh sang, đổi dấu _ thành khoảng trắng
    s = re.sub(r"^\s*\d{3,4}[_\-\s]+", "", s)
    s = s.replace("_", " ")
    # Bỏ hậu tố số thứ tự do trùng file kiểu 'Khiem 2' -> 'Khiem'
    s = re.sub(r"\s+\d+$", "", s)
    s = re.sub(r"\s+", " ", s).strip(" ._-")
    folded = _fold_vn(s)
    bad_exact = {
        "", "na", "n a", "unknown", "none", "null", "hoc sinh", "ghi ten",
        "khong ghi ten", "chua ghi ten", "chua dien ten", "khong dien ten",
        "khuyet ten", "trong ten", "chua co ten", "chua ro", "chua ro ten",
        "khong ro", "khong ro ten", "khong ten", "vo danh", "ten", "hs"
    }
    if (
        not folded
        or folded in bad_exact
        or folded.startswith("hoc sinh ")
        or folded.startswith("chua ro")
        or folded.startswith("chua dien")
        or folded.startswith("chua ghi")
        or folded.startswith("khuyet ten")
        or folded.startswith("khong ghi")
        or folded.startswith("khong dien")
        or folded.startswith("khong xac dinh")
        or folded.startswith("khong ro")
        or folded.startswith("khong ten")
        or folded.startswith("ghi ten")
        or len(folded.split()) > 6
        or folded.isdigit()
    ):
        return "_Chua_Ro_Ten"
    return _vn_title_case(s)


def _load_class_roster_entries(grade_folder: str, group_folder: str) -> list:
    """Nạp danh sách chuẩn (Họ tên có dấu + Mã HS nếu có) của nhóm lớp từ QuanLyChamThi/<grade>/danh_sach_*.csv."""
    from src.student_id import extract_roster_entry
    lop_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", grade_folder)
    if not os.path.isdir(lop_dir):
        return []
    lop_num = grade_folder.replace("LOP_", "")
    is_thi_thu = group_folder.upper().endswith("THI_THU")
    candidates = []
    for fn in sorted(os.listdir(lop_dir)):
        if fn.lower().startswith("danh_sach") and fn.lower().endswith(".csv"):
            candidates.append(os.path.join(lop_dir, fn))

    entries = []
    seen_key = set()
    for path in candidates:
        base_tag = os.path.splitext(os.path.basename(path))[0].replace("danh_sach_", "").replace("danh_sach", "")
        file_group = canonicalize_class_group(lop_num, base_tag) if base_tag and base_tag.lower() not in ("hoc_sinh", "lop") else ""
        try:
            with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    ent = extract_roster_entry(row)
                    raw_name = ent.get("name", "")
                    if not raw_name:
                        continue
                    row_grp_raw = ent.get("group", "")
                    row_grp = canonicalize_class_group(lop_num, row_grp_raw) if row_grp_raw and not row_grp_raw.isdigit() else file_group
                    if not is_thi_thu:
                        if row_grp and row_grp != group_folder:
                            continue
                        if not row_grp and file_group and file_group != group_folder:
                            continue
                    clean = _sanitize_folder_name(raw_name)
                    if clean == "_Chua_Ro_Ten":
                        continue
                    fk = _fold_vn(clean)
                    dedup_k = (fk, ent.get("ma_hs", ""))
                    if dedup_k not in seen_key:
                        seen_key.add(dedup_k)
                        entries.append({
                            "name": clean,
                            "ma_hs": ent.get("ma_hs", ""),
                            "ma_hs_short": ent.get("ma_hs_short", ""),
                            "group": row_grp or group_folder
                        })
        except Exception:
            continue
    return entries


def _load_class_roster_names(grade_folder: str, group_folder: str) -> list:
    """Wrapper tương thích ngược trả về danh sách họ tên chuẩn (có dấu)."""
    seen = set()
    out = []
    for e in _load_class_roster_entries(grade_folder, group_folder):
        fk = _fold_vn(e["name"])
        if fk not in seen:
            seen.add(fk)
            out.append(e["name"])
    return out


class _ClassStudentCanonicalizer:
    """
    Chuẩn hóa tên học sinh trong phạm vi 1 lớp:
      - Ưu tiên 1: Khớp cứng theo Mã HS (Ma_HS, VD: MQ25062013 / MQ2506) để chống trùng tên 100%.
      - Ưu tiên 2: Khớp tên có dấu / viết tắt họ / lược đệm Thị-Văn / lỗi OCR lẻ tẻ khi không có Mã HS.
    """
    def __init__(self, canonical_seeds: list = None, roster_entries: list = None):
        self.by_folded = {}      # folded_full -> best_display_name
        self.counts = {}         # folded_full -> số lần xuất hiện thực tế
        self.roster_set = set()  # folded_full có trong danh sách lớp chính thức
        self.suffix2_map = {}    # last_2_words_folded -> set of folded_full
        self.roster_entries = list(roster_entries or [])
        for ent in self.roster_entries:
            if isinstance(ent, dict) and ent.get("name"):
                self.register_candidate(ent["name"], is_seed=True)
        for nm in (canonical_seeds or []):
            if isinstance(nm, dict):
                if nm.get("name"):
                    self.roster_entries.append(nm)
                    self.register_candidate(nm["name"], is_seed=True)
            else:
                self.register_candidate(nm, is_seed=True)

    @staticmethod
    def _score_display(name: str, is_seed: bool = False) -> tuple:
        return (
            1 if _has_vn_diacritics(name) else 0,
            len(name.split()),
            1 if is_seed else 0,
            len(name),
        )

    @staticmethod
    def _is_abbreviated_prefix(words: list) -> bool:
        """Kiểm tra họ/đệm viết tắt kiểu 'n thu hang', 'p d vu phong', 'ng gia khiem' (KHÔNG nhầm họ 2 chữ cái thật như Lê, Vũ, Đỗ, Hồ, Hà, Lý, Võ)."""
        if len(words) < 3:
            return False
        abbr_2 = {"ng", "tr", "ph", "th", "hv", "nt", "pt", "lt"}
        prefix = words[:-2]
        return any(len(w) == 1 or w in abbr_2 for w in prefix)

    @staticmethod
    def _strip_middle_filler(words: list) -> list:
        """Bỏ chữ đệm phổ biến 'thi'/'van' ở giữa để nhận diện 'Đào Hoài An' == 'Đào Thị Hoài An'."""
        if len(words) <= 2:
            return words
        return [words[0]] + [w for w in words[1:-1] if w not in ("thi", "van")] + [words[-1]]

    def register_candidate(self, raw_name: str, is_seed: bool = False):
        clean = _sanitize_folder_name(raw_name)
        if clean == "_Chua_Ro_Ten":
            return
        fk = _fold_vn(clean)
        if not fk:
            return
        prev = self.by_folded.get(fk)
        if prev is None or self._score_display(clean, is_seed) > self._score_display(prev, False):
            self.by_folded[fk] = clean
        if is_seed:
            self.roster_set.add(fk)
        else:
            self.counts[fk] = self.counts.get(fk, 0) + 1
        words = fk.split()
        if len(words) >= 2:
            s2 = " ".join(words[-2:])
            self.suffix2_map.setdefault(s2, set()).add(fk)

    def _weight(self, fk: str) -> int:
        return self.counts.get(fk, 0) + (6 if fk in self.roster_set else 0)

    def _dominant_full_for_suffix2(self, s2: str) -> tuple:
        """Trả về (winner_fk, runner_up_weight) cho cụm 2 từ cuối s2 (chỉ xét tên đầy đủ 3+ từ không viết tắt)."""
        cluster = self.suffix2_map.get(s2, set())
        full_cands = [
            c for c in cluster
            if len(c.split()) >= 3 and not self._is_abbreviated_prefix(c.split())
        ]
        if not full_cands:
            return None, 0
        full_cands.sort(key=lambda c: (self._weight(c), len(c.split()), len(c)), reverse=True)
        winner = full_cands[0]
        runner_up = self._weight(full_cands[1]) if len(full_cands) > 1 else 0
        return winner, runner_up

    def resolve(self, raw_name: str, ma_hs: str = "") -> str:
        # Ưu tiên 1: Đối chiếu trực tiếp theo Mã HS (Ma_HS) nếu có
        if ma_hs and self.roster_entries:
            from src.student_id import match_student_by_id
            hit = match_student_by_id(ma_hs, self.roster_entries)
            if hit and hit.get("name"):
                return _sanitize_folder_name(hit["name"])

        clean = _sanitize_folder_name(raw_name)
        if clean == "_Chua_Ro_Ten":
            return "_Chua_Ro_Ten"
        fk = _fold_vn(clean)
        if not fk:
            return "_Chua_Ro_Ten"

        words = fk.split()
        if len(words) >= 2:
            s2 = " ".join(words[-2:])
            winner, runner_up = self._dominant_full_for_suffix2(s2)
            if winner:
                w_wt = self._weight(winner)
                my_wt = self._weight(fk)
                # 1. Tên 2 từ hoặc viết tắt họ ('N. Thu Hằng', 'P. Đ. Vũ Phong'): gộp vào tên chủ đạo nếu không bị tranh chấp giữa 2 học sinh thật
                if len(words) == 2 or self._is_abbreviated_prefix(words):
                    if runner_up == 0 or (w_wt >= 4 and runner_up <= 2):
                        return self.by_folded[winner]
                # 2. Tên lược chữ đệm 'Thị'/'Văn' (VD: 'Đào Hoài An' <-> 'Đào Thị Hoài An')
                elif fk != winner and self._strip_middle_filler(words) == self._strip_middle_filler(winner.split()):
                    return self.by_folded[winner]
                # 3. Lỗi OCR họ lẻ tẻ (1-2 bài, không nằm trong danh sách lớp) trong khi tên chủ đạo cùng 2 từ cuối xuất hiện >= 5 lần
                elif (
                    fk != winner
                    and fk not in self.roster_set
                    and self.counts.get(fk, 0) <= 2
                    and w_wt >= 5
                    and my_wt * 3 <= w_wt
                ):
                    return self.by_folded[winner]

        if fk in self.by_folded:
            return self.by_folded[fk]
        return clean


def _extract_name_score_from_filename(pdf_name: str) -> tuple:
    """Tách (tên, điểm) dự phòng từ tên file PDF kiểu HO_TEN_8.5.pdf hoặc HO_TEN_10_2.pdf."""
    stem = os.path.splitext(os.path.basename(pdf_name))[0]
    m = re.match(r"^(.*?)_(\d+(?:\.\d+)?)(?:_(\d+))?$", stem)
    if m:
        raw_nm = m.group(1).replace("_", " ").strip()
        sc = m.group(2)
        return raw_nm, sc
    return stem.replace("_", " ").strip(), ""


def _format_score_str(val) -> str:
    if val is None or val == "":
        return ""
    try:
        f = float(str(val).replace(",", ".").strip())
        if f == int(f):
            return str(int(f))
        return f"{f:g}"
    except Exception:
        return re.sub(r"[^0-9.]", "", str(val))


def _parse_batch_student_papers(pdf_dir: str, bang_diem_md: str = None) -> list:
    """
    Đọc danh sách bài PDF trong 1 thư mục chấm và trích xuất (pdf_path, raw_name, score_str)
    ưu tiên từ BANG_DIEM.md -> gemini_cache_*.json -> tên file PDF.
    """
    if not os.path.isdir(pdf_dir):
        return []
    pdf_files = sorted([f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")])
    if not pdf_files:
        return []

    # Tìm thư mục ket_qua/<scan> (thường là ông nội của hoc_sinh/pdf hoặc chứa BANG_DIEM.md)
    search_dirs = []
    if bang_diem_md and os.path.exists(bang_diem_md):
        search_dirs.append(os.path.dirname(os.path.abspath(bang_diem_md)))
    p1 = os.path.dirname(os.path.abspath(pdf_dir))
    p2 = os.path.dirname(p1)
    for d in [p2, p1, os.path.abspath(pdf_dir)]:
        if d not in search_dirs and os.path.isdir(d):
            search_dirs.append(d)

    # 1. Đọc BANG_DIEM.md (nếu có)
    bd_map = {}  # pdf_filename_lower -> (name, score)
    bd_path = bang_diem_md if (bang_diem_md and os.path.exists(bang_diem_md)) else None
    if not bd_path:
        for d in search_dirs:
            cand = os.path.join(d, "BANG_DIEM.md")
            if os.path.exists(cand):
                bd_path = cand
                break
    if bd_path:
        try:
            with open(bd_path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if not line.startswith("|") or ".pdf" not in line.lower():
                        continue
                    cols = [c.strip() for c in line.strip().strip("|").split("|")]
                    if len(cols) < 4:
                        continue
                    m_pdf = re.search(r"\[([^\]]+\.pdf)\]", cols[-1], re.IGNORECASE)
                    if not m_pdf:
                        continue
                    fn = m_pdf.group(1).strip()
                    # Hỗ trợ bảng 5 cột (cũ), 6 cột (có Mã HS), và 8 cột (cham_bai_le)
                    ma_hs_col = ""
                    if len(cols) >= 8:
                        nm = cols[2].replace("**", "").strip()
                        sc = cols[6].replace("**", "").strip()
                    elif len(cols) == 6:
                        ma_hs_col = cols[1].replace("`", "").replace("**", "").strip()
                        nm = cols[2].replace("**", "").strip()
                        sc = cols[4].replace("**", "").strip()
                    else:
                        nm = cols[1].replace("**", "").strip()
                        sc = cols[3].replace("**", "").strip()
                    bd_map[fn.lower()] = (nm, _format_score_str(sc), ma_hs_col)
        except Exception:
            pass

    # 2. Đọc gemini_cache_*.json (nếu có)
    cache_by_pdf = {}   # pdf_filename_lower -> (name, score, ma_hs)
    cache_by_stem = {}  # folded_ten_rut_gon -> list of (name, score, ma_hs)
    for d in search_dirs:
        try:
            for fn in os.listdir(d):
                if fn.lower().startswith("gemini_cache") and fn.lower().endswith(".json"):
                    cpath = os.path.join(d, fn)
                    data = json.load(open(cpath, "r", encoding="utf-8", errors="ignore"))
                    if isinstance(data, dict):
                        for k, rec in data.items():
                            if not isinstance(rec, dict):
                                continue
                            nm = (rec.get("ho_va_ten_chuan") or rec.get("ho_va_ten") or "").strip()
                            sc = _format_score_str(rec.get("tong_diem_final", rec.get("tong_diem")))
                            mhs = (rec.get("ma_hoc_sinh_chuan") or rec.get("ma_hoc_sinh") or "").strip()
                            pf = (rec.get("pdf_file") or "").strip()
                            if pf:
                                cache_by_pdf[pf.lower()] = (nm, sc, mhs)
                            elif str(k).lower().endswith(".pdf"):
                                cache_by_pdf[str(k).lower()] = (nm, sc, mhs)
                            trg = rec.get("ten_rut_gon") or ""
                            if trg and nm:
                                cache_by_stem.setdefault(_fold_vn(trg), []).append((nm, sc, mhs))
                            elif nm:
                                cache_by_stem.setdefault(_fold_vn(nm), []).append((nm, sc, mhs))
                    break
        except Exception:
            continue

    items = []
    for fn in pdf_files:
        full_pdf = os.path.join(pdf_dir, fn)
        fn_low = fn.lower()
        raw_nm, sc, mhs = "", "", ""
        if fn_low in bd_map:
            raw_nm, sc, mhs = bd_map[fn_low]
            if not mhs and fn_low in cache_by_pdf:
                mhs = cache_by_pdf[fn_low][2]
        elif fn_low in cache_by_pdf:
            raw_nm, sc, mhs = cache_by_pdf[fn_low]
        else:
            fn_nm, fn_sc = _extract_name_score_from_filename(fn)
            sc = _format_score_str(fn_sc)
            fk_stem = _fold_vn(fn_nm)
            cands = cache_by_stem.get(fk_stem, [])
            if cands:
                # Ưu tiên bản ghi khớp điểm, nếu không lấy bản đầu tiên có dấu
                picked_rec = next((c for c in cands if c[1] == sc), cands[0])
                raw_nm, mhs = picked_rec[0], picked_rec[2]
            else:
                raw_nm = fn_nm
        items.append({
            "pdf_path": full_pdf,
            "orig_file": fn,
            "raw_name": raw_nm,
            "ma_hs": mhs,
            "score_str": _format_score_str(sc),
        })
    return items


def sync_student_portfolios(
    pdf_dir: str,
    route: dict,
    bang_diem_md: str = None,
    local_root: str = None,
    canonicalizer: _ClassStudentCanonicalizer = None,
    dry_run: bool = False
) -> dict:
    """
    Đồng bộ bài chấm vào thư mục hồ sơ riêng từng học sinh:
      G:\\My Drive\\DIEM THI\\HO_SO_HOC_SINH\\<Năm học>\\<Khối>\\<Lớp>\\<Họ và tên>\\<Buổi>_<Điểm>d.pdf
    """
    idx = _load_index()
    root_dir = local_root or os.getenv("DRIVE_LOCAL_ROOT") or idx.get("local_root") or DEFAULT_LOCAL_DRIVE_ROOT
    class_portfolio_dir = os.path.join(
        root_dir,
        DEFAULT_PORTFOLIO_ROOT_NAME,
        route["school_year"],
        route["grade"],
        route["group"]
    )

    items = _parse_batch_student_papers(pdf_dir, bang_diem_md=bang_diem_md)
    if not items:
        return {"class_dir": class_portfolio_dir, "copied": 0, "students": 0}

    if canonicalizer is None:
        roster_entries = _load_class_roster_entries(route["grade"], route["group"])
        existing_seeds = []
        if os.path.isdir(class_portfolio_dir):
            for existing in os.listdir(class_portfolio_dir):
                if os.path.isdir(os.path.join(class_portfolio_dir, existing)) and not existing.startswith("_"):
                    existing_seeds.append(existing)
        canonicalizer = _ClassStudentCanonicalizer(canonical_seeds=existing_seeds, roster_entries=roster_entries)
        for it in items:
            canonicalizer.register_candidate(it["raw_name"])

    default_session_code = route.get("session_code") or "0101"
    has_explicit_buoi = route.get("has_explicit_buoi", True)
    week_num = route.get("week_num")
    copied = 0
    students_touched = set()
    used_targets = {}        # (student_folder, base_filename) -> count within same batch
    student_seq = {}         # student_folder -> next sequential sheet index when no buoi/code

    for it in items:
        student_folder = canonicalizer.resolve(it["raw_name"], ma_hs=it.get("ma_hs", ""))
        students_touched.add(student_folder)
        name_slug = _fold_vn(student_folder).upper().replace(" ", "_") or "CHUA_RO_TEN"
        sc = it["score_str"]

        # Xác định mã WWBB chính xác: nếu thư mục không có Buoi_XX (bài lẻ nhiều phiếu), ưu tiên lấy từ tên file gốc (VD: 1402_... -> 1402; 503_... trong Tuần 14 -> 1403)
        item_code = default_session_code
        if not has_explicit_buoi and week_num is not None:
            orig_stem = os.path.splitext(it.get("orig_file") or "")[0]
            m4 = re.match(r"^(\d{4})(?:[_\-\s]|$)", orig_stem)
            m3 = re.match(r"^\d(\d{2})(?:[_\-\s]|$)", orig_stem)
            if m4 and int(m4.group(1)[:2]) == week_num and int(m4.group(1)[2:]) >= 1:
                item_code = m4.group(1)
            elif m3 and 1 <= int(m3.group(1)) <= 20:
                item_code = f"{week_num:02d}{int(m3.group(1)):02d}"
            else:
                seq = student_seq.get(student_folder, 0) + 1
                student_seq[student_folder] = seq
                item_code = f"{week_num:02d}{seq:02d}"

        base_fname = f"{item_code}_{name_slug}_{sc}" if sc else f"{item_code}_{name_slug}"
        key = (student_folder, base_fname)
        cnt = used_targets.get(key, 0) + 1
        used_targets[key] = cnt
        target_fname = f"{base_fname}.pdf" if cnt == 1 else f"{base_fname}_{cnt}.pdf"

        st_dir = os.path.join(class_portfolio_dir, student_folder)
        target_path = os.path.join(st_dir, target_fname)
        if not dry_run:
            os.makedirs(st_dir, exist_ok=True)
            shutil.copy2(it["pdf_path"], target_path)
        copied += 1

    return {
        "class_dir": class_portfolio_dir,
        "copied": copied,
        "students": len(students_touched),
        "student_names": sorted(students_touched)
    }


def backfill_all_student_portfolios(local_root: str = None, school_year: str = None, dry_run: bool = False) -> dict:
    """
    Quét toàn bộ các buổi đã chấm trong QuanLyChamThi/ và gom vào:
      G:\\My Drive\\DIEM THI\\HO_SO_HOC_SINH\\<Năm học>\\<Khối>\\<Lớp>\\<Họ và tên>\\<Tuần_Buổi>_<Điểm>d.pdf
    Tự động gộp alias lớp (6_KT/KT->6KT, HA_TAN->9HT...), loại đợt chấm trùng của cùng 1 buổi (giữ bản mới nhất),
    và chuẩn hóa tên có dấu thống nhất trên toàn bộ các tuần của mỗi lớp.
    """
    ql_root = os.path.join(REPO_ROOT, "QuanLyChamThi")
    raw_batches = []

    for dp, dn, fn in os.walk(ql_root):
        if os.path.basename(dp) == "pdf" and os.path.basename(os.path.dirname(dp)) == "hoc_sinh":
            pdfs = [f for f in fn if f.lower().endswith(".pdf")]
            if not pdfs:
                continue
            scan_dir = os.path.dirname(os.path.dirname(dp))  # .../ket_qua/<scan>
            scan_name = os.path.basename(scan_dir)
            buoi_dir = os.path.dirname(os.path.dirname(scan_dir))
            bd_md = os.path.join(scan_dir, "BANG_DIEM.md")
            route = resolve_drive_route(
                source_path=buoi_dir,
                scan_name=scan_name,
                school_year=school_year
            )
            latest_mtime = max(os.path.getmtime(os.path.join(dp, f)) for f in pdfs)
            raw_batches.append({
                "pdf_dir": dp,
                "bang_diem_md": bd_md if os.path.exists(bd_md) else None,
                "route": route,
                "pdf_count": len(pdfs),
                "mtime": latest_mtime,
                "scan_name": scan_name,
            })

    # Thêm các thư mục bài lẻ (VD: QuanLyChamThi/LOP_3/TUAN_14/FILE)
    loose_dir = os.path.join(ql_root, "LOP_3", "TUAN_14", "FILE")
    if os.path.isdir(loose_dir):
        pdfs = [f for f in os.listdir(loose_dir) if f.lower().endswith(".pdf")]
        if pdfs:
            bd_md = os.path.join(ql_root, "LOP_3", "TUAN_14", "BANG_DIEM.md")
            route = resolve_drive_route(
                source_path=loose_dir,
                exam_info={"subject": "Toán 4"},
                scan_name=None,
                school_year=school_year
            )
            raw_batches.append({
                "pdf_dir": loose_dir,
                "bang_diem_md": bd_md if os.path.exists(bd_md) else None,
                "route": route,
                "pdf_count": len(pdfs),
                "mtime": max(os.path.getmtime(os.path.join(loose_dir, f)) for f in pdfs),
                "scan_name": "FILE",
            })

    # Khử trùng đợt chấm lặp của cùng (grade, group, session_file_prefix)
    # Ngoại lệ: giữ nguyên các nhóm kèm riêng (xKR) nếu khác scan_name (VD: MS_0001 và MH_0001 đều là 7KR nhưng khác học sinh)
    dedup_map = {}
    for b in raw_batches:
        r = b["route"]
        if r["group"].endswith("KR"):
            dkey = (r["grade"], r["group"], r["session_file_prefix"], b["scan_name"].upper())
        else:
            dkey = (r["grade"], r["group"], r["session_file_prefix"])
        prev = dedup_map.get(dkey)
        if prev is None or (b["mtime"], b["pdf_count"]) > (prev["mtime"], prev["pdf_count"]):
            dedup_map[dkey] = b

    batches = sorted(
        dedup_map.values(),
        key=lambda x: (x["route"]["grade"], x["route"]["group"], x["route"]["session_file_prefix"])
    )

    # Nhóm theo (grade, group) để xây 1 bộ chuẩn hóa tên thống nhất cho toàn năm học của lớp đó
    by_class = {}
    for b in batches:
        ckey = (b["route"]["grade"], b["route"]["group"])
        by_class.setdefault(ckey, []).append(b)

    total_pdfs = 0
    class_summary = {}
    for (grade, group), cb in sorted(by_class.items()):
        roster_entries = _load_class_roster_entries(grade, group)
        canon = _ClassStudentCanonicalizer(roster_entries=roster_entries)
        for b in cb:
            for it in _parse_batch_student_papers(b["pdf_dir"], bang_diem_md=b["bang_diem_md"]):
                canon.register_candidate(it["raw_name"])

        cls_copied = 0
        cls_students = set()
        for b in cb:
            res = sync_student_portfolios(
                pdf_dir=b["pdf_dir"],
                route=b["route"],
                bang_diem_md=b["bang_diem_md"],
                local_root=local_root,
                canonicalizer=canon,
                dry_run=dry_run
            )
            cls_copied += res["copied"]
            cls_students.update(res.get("student_names", []))
        total_pdfs += cls_copied
        class_summary[f"{grade}/{group}"] = {
            "batches": len(cb),
            "students": len(cls_students),
            "pdfs": cls_copied,
            "sample_students": sorted(cls_students)[:6]
        }

    return {
        "dry_run": dry_run,
        "batches_scanned": len(raw_batches),
        "batches_synced": len(batches),
        "classes": len(class_summary),
        "total_pdfs": total_pdfs,
        "by_class": class_summary
    }


def sync_graded_folder_to_drive(
    pdf_dir: str,
    bang_diem_md: str = None,
    source_path: str = None,
    exam_info: dict = None,
    scan_name: str = None,
    custom_group: str = None,
    share_anyone: bool = True,
    wait_sync_sec: int = 25,
    sync_portfolios: bool = True
) -> dict:
    """
    Quy trình đồng bộ lai siêu tốc (Hybrid G:\\ + gdrive):
      1. Định tuyến cây thư mục: G:\\My Drive\\DIEM THI\\<Năm học>\\<Tuần>\\<Khối>\\<Nhóm lớp_Buổi>\\
      2. Copy toàn bộ PDF bài chấm + xuất 00_BANG_DIEM.pdf vào ổ G:\\ (Drive Desktop tự đẩy file nền 0 tốn quota upload)
      3. Đồng bộ song song vào hồ sơ từng học sinh: HO_SO_HOC_SINH\\<Năm học>\\<Khối>\\<Lớp>\\<Họ và tên>\\<Buổi>_<Điểm>d.pdf
      4. Tra cứu Folder ID trên Google Drive qua `gdrive`, lưu cache `configs/drive_index.json`
      5. Bật quyền chia sẻ xem riêng cho từng thư mục lớp/buổi (tránh lộ chéo bài giữa các lớp trong cùng khối/tuần)
      6. Trả về link Google Drive chuẩn `https://drive.google.com/drive/folders/<ID>`
    """
    idx = _load_index()
    local_root = os.getenv("DRIVE_LOCAL_ROOT") or idx.get("local_root") or DEFAULT_LOCAL_DRIVE_ROOT
    cloud_root_id = os.getenv("DRIVE_CLOUD_ROOT_ID") or idx.get("cloud_root_id") or DEFAULT_CLOUD_ROOT_ID

    if not os.path.exists(local_root):
        raise FileNotFoundError(f"Không tìm thấy thư mục Google Drive cục bộ: {local_root}")

    route = resolve_drive_route(
        source_path=source_path or pdf_dir,
        exam_info=exam_info,
        scan_name=scan_name,
        custom_group=custom_group,
        school_year=idx.get("school_year", DEFAULT_SCHOOL_YEAR)
    )
    local_dest = os.path.join(local_root, route["rel_path"])
    os.makedirs(local_dest, exist_ok=True)

    # 1. Copy tất cả file PDF bài chấm (loại bỏ file cũ nếu điểm đã thay đổi sau chấm lại)
    src_pdfs = sorted([f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")])
    copied = 0
    for fn in src_pdfs:
        shutil.copy2(os.path.join(pdf_dir, fn), os.path.join(local_dest, fn))
        copied += 1

    # 2. Xuất 00_BANG_DIEM.pdf (dễ xem trên điện thoại) + copy 00_BANG_DIEM.md
    if bang_diem_md and os.path.exists(bang_diem_md):
        shutil.copy2(bang_diem_md, os.path.join(local_dest, "00_BANG_DIEM.md"))
        render_bang_diem_pdf(bang_diem_md, os.path.join(local_dest, "00_BANG_DIEM.pdf"))

    # 2b. Đồng bộ song song vào thư mục hồ sơ từng học sinh (HO_SO_HOC_SINH/Năm học/Khối/Lớp/Họ và tên/)
    portfolio_res = {"copied": 0, "students": 0, "class_dir": ""}
    if sync_portfolios:
        try:
            portfolio_res = sync_student_portfolios(
                pdf_dir=pdf_dir,
                route=route,
                bang_diem_md=bang_diem_md,
                local_root=local_root
            )
        except Exception as pe:
            print(f" [!] Cảnh báo đồng bộ HO_SO_HOC_SINH: {pe}", flush=True)

    # 3. Tra cứu Folder ID: ưu tiên cache configs/drive_index.json; nếu gọi được gdrive CLI thì tự tra luôn
    parent_id = cloud_root_id
    nearest_parent_key = ""
    nearest_parent_id = cloud_root_id
    missing_parts = []
    cur_key = ""
    group_folder_id = None
    group_key = ""
    cloud_resolved = True

    for level_idx, part in enumerate(route["parts"]):
        cur_key = f"{cur_key}/{part}" if cur_key else part
        fid = idx.get("folders", {}).get(cur_key)
        if not fid:
            if wait_sync_sec > 0:
                try:
                    fid = _find_child_folder_id(parent_id, part, wait_sec=wait_sync_sec)
                except Exception:
                    fid = None
            if fid:
                idx.setdefault("folders", {})[cur_key] = fid
                _save_index(idx)
            else:
                cloud_resolved = False
                missing_parts = route["parts"][level_idx:]
                break
        parent_id = fid
        nearest_parent_key = cur_key
        nearest_parent_id = fid
        if level_idx == 3:  # Cấp Nhóm lớp_Buổi (VD: 2026-2027/Tuan_14/LOP_9/9HT_Buoi_01)
            group_folder_id = fid
            group_key = cur_key

    route_key = "/".join(route["parts"])
    session_folder_id = parent_id if cloud_resolved else None
    shared_ok = False
    if cloud_resolved and share_anyone and session_folder_id:
        if idx.get("shared_groups", {}).get(route_key) == session_folder_id:
            shared_ok = True
        elif wait_sync_sec > 0:
            try:
                shared_ok = _ensure_anyone_reader(session_folder_id, idx, group_key or route_key)
            except Exception:
                pass

    session_url = f"https://drive.google.com/drive/folders/{session_folder_id}" if session_folder_id else ""
    group_url = f"https://drive.google.com/drive/folders/{group_folder_id}" if group_folder_id else ""

    # Ghi nhận link Drive vào BANG_DIEM.md gốc (nếu đã có link)
    if session_url and bang_diem_md and os.path.exists(bang_diem_md):
        inject_drive_link_into_md(bang_diem_md, session_url, local_dest=local_dest)

    return {
        "route": route["rel_path"],
        "route_key": route_key,
        "route_parts": route["parts"],
        "local_dest": local_dest,
        "bang_diem_md": os.path.abspath(bang_diem_md) if bang_diem_md else "",
        "copied_pdfs": copied,
        "portfolio_copied": portfolio_res.get("copied", 0),
        "portfolio_students": portfolio_res.get("students", 0),
        "portfolio_class_dir": portfolio_res.get("class_dir", ""),
        "session_id": session_folder_id,
        "session_url": session_url,
        "group_id": group_folder_id,
        "group_url": group_url,
        "shared_anyone": shared_ok,
        "cloud_resolved": cloud_resolved,
        "nearest_parent_key": nearest_parent_key or "DIEM THI",
        "nearest_parent_id": nearest_parent_id,
        "missing_parts": missing_parts
    }


def inject_drive_link_into_md(bang_diem_md: str, session_url: str, local_dest: str = None) -> bool:
    """Chèn hoặc cập nhật dòng Link Google Drive buổi học trong BANG_DIEM.md và đồng bộ sang 00_BANG_DIEM.md."""
    if not bang_diem_md or not os.path.exists(bang_diem_md) or not session_url:
        return False
    try:
        with open(bang_diem_md, "r", encoding="utf-8") as f:
            md_txt = f.read()
        link_line = f"- **Link Google Drive buổi học:** {session_url}\n"
        if "Link Google Drive buổi học:" in md_txt:
            md_txt = re.sub(
                r"- \*\*Link Google Drive buổi học:\*\*.*\n(- \*\*Link thư mục chung của lớp:\*\*.*\n)?",
                link_line,
                md_txt
            )
        else:
            lines = md_txt.splitlines(True)
            out = []
            inserted = False
            for ln in lines:
                out.append(ln)
                if not inserted and ln.startswith("# "):
                    out.append(link_line)
                    inserted = True
            if not inserted:
                out.insert(0, link_line)
            md_txt = "".join(out)
        with open(bang_diem_md, "w", encoding="utf-8") as f:
            f.write(md_txt)
        if local_dest and os.path.isdir(local_dest):
            shutil.copy2(bang_diem_md, os.path.join(local_dest, "00_BANG_DIEM.md"))
        return True
    except Exception:
        return False


def register_drive_folder(
    route_key: str,
    folder_id: str,
    extra_folders: dict = None,
    bang_diem_md: str = None,
    local_dest: str = None,
    shared: bool = True
) -> dict:
    """Lưu Folder ID mới (sau khi tra bằng gdrive CLI) vào configs/drive_index.json và cập nhật BANG_DIEM.md."""
    idx = _load_index()
    folders = idx.setdefault("folders", {})
    if extra_folders:
        for k, v in extra_folders.items():
            if k and v:
                folders[k] = v
    folders[route_key] = folder_id
    if shared:
        idx.setdefault("shared_groups", {})[route_key] = folder_id
    _save_index(idx)

    session_url = f"https://drive.google.com/drive/folders/{folder_id}"
    if bang_diem_md:
        inject_drive_link_into_md(bang_diem_md, session_url, local_dest=local_dest)
    return {
        "route_key": route_key,
        "session_id": folder_id,
        "session_url": session_url,
        "shared_anyone": shared
    }


def rewrite_bang_diem_links_to_drive(bang_diem_md: str, local_dest: str) -> bool:
    """Cập nhật link file:/// trong BANG_DIEM.md trỏ sang thư mục trên G:\\My Drive\\DIEM THI\\... sau khi dọn bản cục bộ."""
    if not bang_diem_md or not os.path.exists(bang_diem_md) or not local_dest or not os.path.isdir(local_dest):
        return False
    try:
        with open(bang_diem_md, "r", encoding="utf-8") as f:
            txt = f.read()
        abs_dest = os.path.abspath(local_dest)
        dest_uri_base = "file:///" + abs_dest.replace("\\", "/").replace(" ", "%20")

        # Cập nhật dòng Thư mục PDF bài chấm / Thư mục PDF đã dập điểm
        txt = re.sub(
            r"(- \*\*Thư mục PDF (?:bài chấm|đã dập điểm):\*\* )`[^`]+`",
            lambda m: f"{m.group(1)}`{abs_dest}`",
            txt
        )

        # Cập nhật từng link [TEN_FILE.pdf](file:///...) nếu file tồn tại trong local_dest
        def _repl_link(m):
            fname = m.group(1)
            if os.path.isfile(os.path.join(abs_dest, fname)):
                return f"[{fname}]({dest_uri_base}/{fname.replace(' ', '%20')})"
            return m.group(0)

        txt = re.sub(r"\[([^\]]+\.pdf)\]\(file:///[^)]+\)", _repl_link, txt, flags=re.IGNORECASE)
        with open(bang_diem_md, "w", encoding="utf-8") as f:
            f.write(txt)
        return True
    except Exception:
        return False


def _is_protected_path(path: str) -> bool:
    """Chặn tuyệt đối việc xóa nhầm thư mục/file quan trọng (de_goc, danh_sach CSV, BANG_DIEM, cache JSON)."""
    norm = os.path.abspath(path).replace("\\", "/").lower()
    if "/de_goc/" in norm or norm.endswith("/de_goc"):
        return True
    base = os.path.basename(norm)
    if base.endswith((".csv", ".md", ".json", ".xlsx")):
        return True
    return False


def cleanup_local_after_drive_sync(
    d_res: dict,
    pdf_dir: str = None,
    tex_dir: str = None,
    bg_temp_dir: str = None,
    scan_pdf: str = None,
    extra_files: list = None,
    extra_dirs: list = None,
    delete_scan: bool = True,
    bang_diem_md: str = None
) -> dict:
    """
    Tự động dọn dẹp các file nặng cục bộ (PDF bài chấm, file .tex tạm, ảnh nền tạm, file scan gốc)
    SAU KHI xác minh 100% file PDF đã được copy nguyên vẹn sang Google Drive cục bộ (G:\\My Drive\\DIEM THI\\...).
    Giữ lại toàn bộ dữ liệu nhẹ quan trọng: BANG_DIEM.md, gemini_cache_*.json, de_goc/, danh_sach_*.csv.
    """
    if not d_res or not isinstance(d_res, dict):
        return {"cleaned": False, "reason": "Không có kết quả đồng bộ Google Drive"}
    local_dest = d_res.get("local_dest")
    if not local_dest or not os.path.isdir(local_dest):
        return {"cleaned": False, "reason": "Thư mục đích trên Google Drive không tồn tại"}
    if int(d_res.get("copied_pdfs", 0) or 0) <= 0:
        return {"cleaned": False, "reason": "Chưa copy được file PDF nào sang Google Drive"}

    # Cổng an toàn bắt buộc: đối chiếu 100% file PDF nguồn đã tồn tại nguyên vẹn trên Drive
    if pdf_dir and os.path.isdir(pdf_dir):
        src_pdfs = [f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")]
        if not src_pdfs:
            return {"cleaned": False, "reason": "Thư mục pdf_dir trống"}
        for fn in src_pdfs:
            src_f = os.path.join(pdf_dir, fn)
            dst_f = os.path.join(local_dest, fn)
            if not os.path.isfile(dst_f):
                return {"cleaned": False, "reason": f"Thiếu file trên Drive: {fn}"}
            src_sz = os.path.getsize(src_f)
            dst_sz = os.path.getsize(dst_f)
            if dst_sz <= 0 or dst_sz != src_sz:
                return {"cleaned": False, "reason": f"Kích thước không khớp trên Drive: {fn}"}

    # Cập nhật link BANG_DIEM.md trỏ sang Drive trước khi xóa bản cục bộ
    if bang_diem_md and os.path.exists(bang_diem_md):
        rewrite_bang_diem_links_to_drive(bang_diem_md, local_dest)

    removed_files = 0
    freed_bytes = 0
    removed_scan = False

    def _safe_remove_file(fpath: str):
        nonlocal removed_files, freed_bytes
        if not fpath or not os.path.isfile(fpath) or _is_protected_path(fpath):
            return False
        try:
            sz = os.path.getsize(fpath)
            os.remove(fpath)
            removed_files += 1
            freed_bytes += sz
            return True
        except Exception:
            return False

    def _safe_remove_dir_contents(dpath: str, remove_empty_dir: bool = True):
        if not dpath or not os.path.isdir(dpath) or _is_protected_path(dpath):
            return
        for dp, _, fns in os.walk(dpath, topdown=False):
            for fn in fns:
                _safe_remove_file(os.path.join(dp, fn))
            if remove_empty_dir:
                try:
                    if not os.listdir(dp):
                        os.rmdir(dp)
                except Exception:
                    pass

    # 1. Xóa toàn bộ PDF bài chấm cục bộ (đã kiểm chứng trên Drive)
    if pdf_dir and os.path.isdir(pdf_dir):
        _safe_remove_dir_contents(pdf_dir, remove_empty_dir=True)
        # Nếu thư mục cha hoc_sinh đã trống sau khi dọn pdf + tex thì gỡ luôn sau bước 2

    # 2. Xóa thư mục TeX trung gian & ảnh nền tạm
    if tex_dir and os.path.isdir(tex_dir):
        _safe_remove_dir_contents(tex_dir, remove_empty_dir=True)
    if bg_temp_dir and os.path.isdir(bg_temp_dir):
        _safe_remove_dir_contents(bg_temp_dir, remove_empty_dir=True)

    # Dọn thư mục cha hoc_sinh nếu đã rỗng
    if pdf_dir:
        parent_hs = os.path.dirname(os.path.abspath(pdf_dir))
        if os.path.basename(parent_hs) == "hoc_sinh" and os.path.isdir(parent_hs):
            try:
                if not os.listdir(parent_hs):
                    os.rmdir(parent_hs)
            except Exception:
                pass

    # 3. Xóa file scan PDF gốc (nếu được bật và không nằm trong de_goc)
    if delete_scan and scan_pdf and os.path.isfile(scan_pdf):
        if _safe_remove_file(scan_pdf):
            removed_scan = True

    # 4. Xóa các file / thư mục phụ trợ nếu được chỉ định
    for ef in (extra_files or []):
        _safe_remove_file(ef)
    for ed in (extra_dirs or []):
        _safe_remove_dir_contents(ed, remove_empty_dir=False)

    return {
        "cleaned": True,
        "removed_files": removed_files,
        "freed_mb": round(freed_bytes / (1024 * 1024), 2),
        "removed_scan": removed_scan,
        "local_dest": local_dest
    }


def format_drive_status_lines(d_res: dict) -> str:
    """Định dạng dòng báo cáo Drive chuẩn ở bước cuối của cham_thi_offline.py / cham_bai_le.py."""
    if not d_res:
        return ""
    pf_line = ""
    if d_res.get("portfolio_copied"):
        pf_line = (
            f" -> 👤 Đã cập nhật Hồ sơ học sinh: {d_res['portfolio_copied']} bài / "
            f"{d_res.get('portfolio_students', 0)} học sinh ({d_res.get('portfolio_class_dir', '')})\n"
        )
    if d_res.get("session_url") and d_res.get("shared_anyone"):
        return f" -> 🔗 Link Google Drive ({d_res['route']}): {d_res['session_url']}\n{pf_line}"
    if d_res.get("session_url"):
        return (
            f" -> 🔗 Link Google Drive ({d_res['route']}): {d_res['session_url']}\n"
            f"{pf_line}"
            f" -> [DRIVE_SHARE_PENDING] session_id={d_res['session_id']} | route_key={d_res['route_key']} | bang_diem={d_res.get('bang_diem_md', '')} | local_dest={d_res.get('local_dest', '')}\n"
        )
    missing_str = "/".join(d_res.get("missing_parts") or [])
    return (
        f" -> ☁️ Đã đồng bộ cục bộ Google Drive: {d_res['local_dest']} ({d_res['copied_pdfs']} PDFs + 00_BANG_DIEM.pdf)\n"
        f"{pf_line}"
        f" -> [DRIVE_LINK_PENDING] route_key={d_res['route_key']} | parent_id={d_res['nearest_parent_id']} | missing={missing_str} | bang_diem={d_res.get('bang_diem_md', '')} | local_dest={d_res['local_dest']}\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Đồng bộ bài chấm sang Google Drive (G:\\ + gdrive) và trả về link chia sẻ")
    parser.add_argument("--register", action="store_true", help="Lưu Folder ID mới vào configs/drive_index.json và ghi link vào BANG_DIEM.md")
    parser.add_argument("--backfill-students", action="store_true", help="Quét toàn bộ bài đã chấm trong QuanLyChamThi gom vào HO_SO_HOC_SINH/<Năm học>/<Khối>/<Lớp>/<Họ và tên>/")
    parser.add_argument("--dry-run", action="store_true", help="Chạy thử không copy file (dùng cùng --backfill-students)")
    parser.add_argument("--route-key", default=None, help="Khóa đường dẫn Drive (VD: 2026-2027/Tuan_15/LOP_9/9HT_Buoi_01)")
    parser.add_argument("--folder-id", default=None, help="Google Drive Folder ID của thư mục lớp/buổi")
    parser.add_argument("--extra", action="append", default=[], help="Lưu thêm các thư mục trung gian dạng key=id (có thể truyền nhiều lần)")
    parser.add_argument("--local-dest", default=None, help="Đường dẫn thư mục trên ổ G:\\ để cập nhật 00_BANG_DIEM.md")
    parser.add_argument("--pdf-dir", default=None, help="Thư mục chứa các file PDF bài chấm")
    parser.add_argument("--bang-diem", default=None, help="Đường dẫn file BANG_DIEM.md")
    parser.add_argument("--source-path", default=None, help="Đường dẫn buổi thi để định tuyến tự động")
    parser.add_argument("--scan-name", default=None, help="Tên file scan (VD: ht_0001.pdf) để nhận diện nhóm lớp")
    parser.add_argument("--subject", default=None, help="Tên môn/khối (VD: 'Toán 4')")
    parser.add_argument("--group", default=None, help="Ghi đè tên nhóm lớp (tùy chọn)")
    parser.add_argument("--no-share", action="store_true", help="Không tự bật quyền chia sẻ công khai")
    parser.add_argument("--wait", type=int, default=0, help="Thời gian chờ Drive Desktop đồng bộ mỗi tầng thư mục (giây)")
    args = parser.parse_args()

    if args.backfill_students:
        res = backfill_all_student_portfolios(dry_run=args.dry_run)
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif args.register:
        if not args.route_key or not args.folder_id:
            raise SystemExit("Cần truyền --route-key và --folder-id khi dùng --register")
        extra_map = {}
        for item in args.extra:
            if "=" in item:
                k, v = item.split("=", 1)
                extra_map[k.strip()] = v.strip()
        res = register_drive_folder(
            route_key=args.route_key,
            folder_id=args.folder_id,
            extra_folders=extra_map,
            bang_diem_md=args.bang_diem,
            local_dest=args.local_dest,
            shared=not args.no_share
        )
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        if not args.pdf_dir:
            raise SystemExit("Cần truyền --pdf-dir khi chạy chế độ đồng bộ")
        info = {"subject": args.subject} if args.subject else None
        res = sync_graded_folder_to_drive(
            pdf_dir=args.pdf_dir,
            bang_diem_md=args.bang_diem,
            source_path=args.source_path,
            exam_info=info,
            scan_name=args.scan_name,
            custom_group=args.group,
            share_anyone=not args.no_share,
            wait_sync_sec=args.wait
        )
        print(json.dumps(res, ensure_ascii=False, indent=2))
