"""
CHẤM GỘP NHIỀU LỚP TỰ ĐỘNG (MULTI-CLASS AUTO-SPLITTER & GRADER)
----------------------------------------------------------------
Cho phép giáo viên quét gộp nhiều lớp / nhiều khối cuối ngày vào 1 file PDF duy nhất
đặt trong `QuanLyChamThi/SCAN_GOP/`:
  1. Pha 1 (Siêu tốc, chỉ cắt 28% dải đầu trang):
     - Đọc Tiêu đề (Khối, Tuần, Buổi, Thi thử) + Mã HS + Họ và tên + Mặt trang (1/2/trắng).
     - Ghép cặp thông minh Mặt 1 + Mặt 2 (chống lệch trang dây chuyền nếu có tờ lẻ/trang trắng).
     - Định tuyến Nhóm lớp bằng 3 tầng:
       (1) Khớp Ma_HS qua toàn bộ danh_sach_*.csv của khối
       (2) Khớp Họ tên qua toàn bộ danh_sach_*.csv của khối
       (3) Suy luận theo hàng xóm liền kề trong xấp scan (vì bài cùng lớp xếp liền nhau)
     - Tách vật lý thành từng file PDF chuẩn `<PREFIX>_000X.pdf` đặt đúng vào:
       `QuanLyChamThi/LOP_<K>/Tuan_<WW>/Buoi_<BB>/file_scan/`
  2. Pha 2 (Chấm độc lập 100% chất lượng gốc):
     - Gọi `cham_thi_offline.py --scan <split_pdf>` cho từng file đã tách
       (giữ nguyên 100% chất lượng chấm, dập điểm XeLaTeX, tự học Ma_HS, đồng bộ 2 nhánh Google Drive).
     - Lưu trữ file scan gộp gốc vào `SCAN_GOP/DA_XU_LY/` để không bị chấm lặp.
"""

import os
import re
import io
import csv
import sys
import json
import time
import shutil
import base64
import argparse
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

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, REPO_ROOT)

from src.student_id import extract_roster_entry, fold_vn, match_student_by_id, normalize_student_id
from src.drive_sync import canonicalize_class_group


def load_grade_rosters(grade_num: str) -> list:
    """Nạp toàn bộ danh sách học sinh của mọi nhóm lớp trong 1 khối (kèm Ma_HS & nhóm lớp chuẩn)."""
    grade_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", f"LOP_{grade_num}")
    if not os.path.isdir(grade_dir):
        return []
    entries = []
    seen = set()
    for fn in sorted(os.listdir(grade_dir)):
        if not (fn.lower().startswith("danh_sach") and fn.lower().endswith(".csv")):
            continue
        base_tag = os.path.splitext(fn)[0].replace("danh_sach_", "").replace("danh_sach", "")
        if base_tag.lower() in ("", "hoc_sinh", "lop"):
            file_grp = ""
        else:
            file_grp = canonicalize_class_group(grade_num, base_tag)
        fpath = os.path.join(grade_dir, fn)
        try:
            with open(fpath, "r", encoding="utf-8-sig", errors="ignore") as f:
                for row in csv.DictReader(f):
                    ent = extract_roster_entry(row)
                    if not ent.get("name"):
                        continue
                    raw_grp = ent.get("group", "")
                    grp = canonicalize_class_group(grade_num, raw_grp) if (raw_grp and not raw_grp.isdigit()) else file_grp
                    if not grp or grp == "Bai_Le":
                        continue
                    ent["group"] = grp
                    key = (fold_vn(ent["name"]), ent.get("ma_hs", ""), grp)
                    if key not in seen:
                        seen.add(key)
                        entries.append(ent)
        except Exception:
            continue
    return entries


def identify_class_for_paper(grade_num: str, raw_name: str, raw_ma_hs: str, grade_entries: list) -> tuple:
    """
    Trả về (group_code, matched_name, confidence_reason).
    Ví dụ: ('9KT', 'Phan Hiếu Khang', 'ma_hs') hoặc ('', '', 'unmatched').
    """
    if not grade_entries:
        return "", raw_name, "no_roster"

    # 1. Ưu tiên tuyệt đối: Khớp theo Ma_HS
    norm_id = _normalize_id_flexible(raw_ma_hs)
    if norm_id:
        hit = match_student_by_id(norm_id, grade_entries)
        if hit and hit.get("group"):
            return hit["group"], hit["name"], "ma_hs"

    # 2. Khớp theo Họ tên (exact full name -> unique 2-word suffix)
    fk = fold_vn(raw_name)
    if fk and len(fk) >= 2:
        exact_hits = [e for e in grade_entries if fold_vn(e["name"]) == fk]
        exact_groups = sorted(set(e["group"] for e in exact_hits))
        if len(exact_groups) == 1:
            return exact_groups[0], exact_hits[0]["name"], "ho_ten_exact"

        words = fk.split()
        if len(words) >= 2:
            s2 = " ".join(words[-2:])
            s2_hits = [
                e for e in grade_entries
                if len(fold_vn(e["name"]).split()) >= 2 and " ".join(fold_vn(e["name"]).split()[-2:]) == s2
            ]
            s2_groups = sorted(set(e["group"] for e in s2_hits))
            if len(s2_groups) == 1:
                return s2_groups[0], s2_hits[0]["name"], "ho_ten_suffix2"

    return "", raw_name, "unmatched"


def _normalize_id_flexible(raw: str) -> str:
    """Chuẩn hóa Mã HS kể cả khi học sinh viết ngược ngày sinh trước, chữ cái sau (VD: 03/01/2014 ĐKN -> DKN03012014)."""
    norm = normalize_student_id(raw)
    if norm:
        return norm
    s = fold_vn(raw or "").upper()
    s = re.sub(r"[^A-Z0-9]", "", s)
    m = re.match(r"^(\d{4,8})([A-Z]{1,6})$", s)
    if m:
        return normalize_student_id(m.group(2) + m.group(1))
    return ""


def _strip_to_b64(page: pymupdf.Page) -> str:
    """Ghép 24% dải ĐẦU TRANG (Họ tên, Mã HS, Mã đề - Mặt, Khung điểm) + 12% dải CHÂN TRANG (TOÁN X - TUẦN Y - BUỔI Z)."""
    rect = page.rect
    clip_top = pymupdf.Rect(rect.x0, rect.y0, rect.x1, rect.y0 + rect.height * 0.24)
    clip_bot = pymupdf.Rect(rect.x0, rect.y0 + rect.height * 0.88, rect.x1, rect.y1)
    pix_top = page.get_pixmap(dpi=130, clip=clip_top)
    pix_bot = page.get_pixmap(dpi=130, clip=clip_bot)
    im_top = Image.frombytes("RGB", [pix_top.width, pix_top.height], pix_top.samples)
    im_bot = Image.frombytes("RGB", [pix_bot.width, pix_bot.height], pix_bot.samples)

    w = max(im_top.width, im_bot.width)
    sep_h = 8
    comb = Image.new("RGB", (w, im_top.height + sep_h + im_bot.height), (40, 40, 40))
    comb.paste(im_top, (0, 0))
    comb.paste(im_bot, (0, im_top.height + sep_h))

    if comb.width > 1200:
        r = 1200.0 / comb.width
        comb = comb.resize((1200, max(1, int(comb.height * r))), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    comb.save(buf, format="JPEG", quality=82)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


HEADER_PROMPT = """Ảnh này ghép 2 dải của CÙNG 1 TRANG bài thi Toán: phần TRÊN là đầu trang, phần DƯỚI (ngăn bởi vạch tối) là chân trang.
Trả về DUY NHẤT JSON:
{
  "side": "1" nếu là mặt trước (góc phải ghi dạng '102 - 1' hoặc 'Trang 1/2' HOẶC có khung 'Điểm số | Lời nhận xét của thầy cô'), "2" nếu là mặt sau (góc phải ghi dạng '102 - 2' hoặc 'Trang 2/2' và KHÔNG có khung 'Điểm số'), "blank" nếu trang hoàn toàn trắng/không có đề,
  "grade": số khối lớp đọc ở đầu trang HOẶC chân trang (VD: "TOÁN 7 - TUẦN 14 - BUỔI 2" -> "7"; nếu không thấy thì ""),
  "is_thi_thu": true nếu tiêu đề ghi THI THỬ / KHẢO SÁT VÀO 10, ngược lại false,
  "tuan": số tuần nguyên đọc ở đầu trang HOẶC chân trang (VD: "14"; không thấy thì ""),
  "buoi": số buổi nguyên đọc ở đầu trang HOẶC chân trang (VD: "2"; không thấy thì ""),
  "ho_va_ten": họ và tên viết tay trên trang (nếu trống thì ""),
  "ma_hoc_sinh": mã HS viết tay gồm chữ cái viết tắt + ngày tháng năm sinh ghép liền không dấu cách, luôn đưa chữ cái lên trước rồi đến số DDMMYYYY (VD: ô ghi 'NĐGN | 25 | 09 | 2014' -> 'NDGN25092014'; ô ghi '03/01/2014 | Đ | K | N' -> 'DKN03012014'; 'Tên: TTV Ngày sinh: 05/07/2013' -> 'TTV05072013'; trống thì "")
}"""


def inspect_scan_headers(pdf_path: str, client: OpenAI, model: str, workers: int = 6) -> list:
    doc = pymupdf.open(pdf_path)
    total = len(doc)
    strips = [(i, _strip_to_b64(doc[i])) for i in range(total)]
    doc.close()

    def _ask(item):
        idx, b64 = item
        for attempt in range(3):
            try:
                resp = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": [
                        {"type": "image_url", "image_url": {"url": b64}},
                        {"type": "text", "text": HEADER_PROMPT}
                    ]}],
                    temperature=0.0,
                    timeout=45.0
                )
                txt = (resp.choices[0].message.content or "").strip()
                m = re.search(r"\{[\s\S]*\}", txt)
                d = json.loads(m.group(0), strict=False) if m else {}
                d["page_idx"] = idx
                return d
            except Exception as e:
                if attempt == 2:
                    return {"page_idx": idx, "side": "1" if idx % 2 == 0 else "2", "error": str(e)}
                time.sleep(1.5 + attempt)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(workers, max(1, total))) as ex:
        for r in ex.map(_ask, strips):
            results.append(r)
    results.sort(key=lambda x: x["page_idx"])
    return results


def _merge_meta(m1: dict, m2: dict) -> dict:
    """Gộp thông tin từ Mặt 1 và Mặt 2 (ưu tiên Mặt 1, nếu khuyết thì lấy từ Mặt 2)."""
    out = dict(m1)
    for k in ("grade", "tuan", "buoi", "ho_va_ten", "ma_hoc_sinh"):
        if not str(out.get(k) or "").strip() and str(m2.get(k) or "").strip():
            out[k] = m2[k]
    if not out.get("is_thi_thu") and m2.get("is_thi_thu"):
        out["is_thi_thu"] = True
    return out


def pair_pages_smart(headers: list) -> list:
    """Ghép cặp thông minh Mặt 1 + Mặt 2 dựa trên kết quả nhận diện dải đầu/chân trang.
    - Tự bỏ trang trắng.
    - Tự đảo lại nếu học sinh úp ngược tờ bài (Mặt 2 trước, Mặt 1 sau -> ghép thành [Mặt 1, Mặt 2]).
    """
    papers = []
    i = 0
    n = len(headers)
    while i < n:
        h = headers[i]
        side = str(h.get("side") or "1").strip().lower()
        if side == "blank":
            i += 1
            continue
        if side == "1":
            p_front = h["page_idx"]
            p_back = None
            meta = dict(h)
            if i + 1 < n and str(headers[i + 1].get("side") or "").strip().lower() == "2":
                p_back = headers[i + 1]["page_idx"]
                meta = _merge_meta(h, headers[i + 1])
                i += 2
            else:
                i += 1
            papers.append({"p_front": p_front, "p_back": p_back, "meta": meta})
        elif side == "2":
            # Nếu trang kế tiếp là Mặt 1 (học sinh úp ngược tờ bài trong xấp scan) -> tự đảo đúng [Mặt 1, Mặt 2]
            if i + 1 < n and str(headers[i + 1].get("side") or "").strip().lower() == "1":
                h_front = headers[i + 1]
                meta = _merge_meta(h_front, h)
                papers.append({"p_front": h_front["page_idx"], "p_back": h["page_idx"], "meta": meta})
                i += 2
            else:
                papers.append({"p_front": h["page_idx"], "p_back": None, "meta": dict(h)})
                i += 1
        else:
            papers.append({"p_front": h["page_idx"], "p_back": None, "meta": dict(h)})
            i += 1
    return papers


def _next_available_scan_path(file_scan_dir: str, prefix: str) -> str:
    os.makedirs(file_scan_dir, exist_ok=True)
    for idx in range(1, 100):
        cand = os.path.join(file_scan_dir, f"{prefix}_{idx:04d}.pdf")
        if not os.path.exists(cand):
            return cand
    return os.path.join(file_scan_dir, f"{prefix}_{int(time.time())}.pdf")


def split_multiclass_pdf(pdf_path: str, client: OpenAI, model: str, workers: int = 6) -> dict:
    print(f"\n[*] Pha 1: Đang đọc dải tiêu đề phân loại file gộp: {os.path.basename(pdf_path)}...", flush=True)
    t0 = time.perf_counter()
    headers = inspect_scan_headers(pdf_path, client, model, workers=workers)
    papers = pair_pages_smart(headers)
    print(f"[*] Nhận diện {len(papers)} bài thi từ {len(headers)} trang trong {time.perf_counter() - t0:.1f}s.", flush=True)

    roster_cache = {}
    for p in papers:
        m = p["meta"]
        grade = re.sub(r"\D", "", str(m.get("grade") or ""))
        is_tt = bool(m.get("is_thi_thu"))
        tuan = re.sub(r"\D", "", str(m.get("tuan") or ""))
        buoi = re.sub(r"\D", "", str(m.get("buoi") or ""))
        p["grade"] = grade
        p["is_thi_thu"] = is_tt
        p["tuan"] = int(tuan) if tuan else None
        p["buoi"] = int(buoi) if buoi else None

        if is_tt and grade:
            p["group"] = f"{grade}_THI_THU"
            p["matched_name"] = m.get("ho_va_ten") or ""
            p["reason"] = "thi_thu"
        elif grade:
            if grade not in roster_cache:
                roster_cache[grade] = load_grade_rosters(grade)
            grp, m_name, reason = identify_class_for_paper(
                grade, m.get("ho_va_ten", ""), m.get("ma_hoc_sinh", ""), roster_cache[grade]
            )
            p["group"] = grp
            p["matched_name"] = m_name
            p["reason"] = reason
        else:
            p["group"] = ""
            p["matched_name"] = m.get("ho_va_ten") or ""
            p["reason"] = "no_grade"

    # Bước khử mờ: suy luận theo hàng xóm gần nhất trong CÙNG xấp (grade, tuan, buoi)
    # 1) Kế thừa grade/tuan/buoi nếu 1 tờ bị mất góc tiêu đề/chân trang
    for idx, p in enumerate(papers):
        if not p["grade"]:
            for dist in range(1, 5):
                for j in (idx - dist, idx + dist):
                    if 0 <= j < len(papers) and papers[j]["grade"]:
                        p["grade"] = papers[j]["grade"]
                        p["tuan"] = p["tuan"] or papers[j]["tuan"]
                        p["buoi"] = p["buoi"] or papers[j]["buoi"]
                        break
                if p["grade"]:
                    break

    # 2) Định tuyến nhóm lớp theo lân cận trái/phải trong cùng (grade, tuan, buoi)
    for idx, p in enumerate(papers):
        if p["group"]:
            continue
        left_grp = left_dist = None
        for j in range(idx - 1, -1, -1):
            nb = papers[j]
            if nb["grade"] != p["grade"] or nb["tuan"] != p["tuan"] or nb["buoi"] != p["buoi"]:
                break
            if nb["group"] and nb["reason"] not in ("suy_luan_theo_xap", "fallback_chua_ro"):
                left_grp, left_dist = nb["group"], idx - j
                break
        right_grp = right_dist = None
        for j in range(idx + 1, len(papers)):
            nb = papers[j]
            if nb["grade"] != p["grade"] or nb["tuan"] != p["tuan"] or nb["buoi"] != p["buoi"]:
                break
            if nb["group"] and nb["reason"] not in ("suy_luan_theo_xap", "fallback_chua_ro"):
                right_grp, right_dist = nb["group"], j - idx
                break

        chosen = ""
        if left_grp and right_grp:
            chosen = left_grp if left_dist <= right_dist else right_grp
        elif left_grp:
            chosen = left_grp
        elif right_grp:
            chosen = right_grp

        if chosen:
            p["group"] = chosen
            p["reason"] = "suy_luan_theo_xap"
        else:
            p["group"] = f"{p['grade']}CHUA_RO_LOP" if p["grade"] else "CHUA_RO_LOP"
            p["reason"] = "fallback_chua_ro"

    # Gom nhóm theo (target_buoi_dir, group)
    buckets = {}
    for p in papers:
        grade = p["grade"] or "KHAC"
        if p["is_thi_thu"]:
            buoi_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", f"LOP_{grade}_THI_THU", f"BUOI_{p['buoi'] or 1}")
        elif p["tuan"] and p["buoi"]:
            buoi_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", f"LOP_{grade}", f"Tuan_{p['tuan']:02d}", f"Buoi_{p['buoi']:02d}")
        elif p["tuan"]:
            buoi_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", f"LOP_{grade}", f"Tuan_{p['tuan']:02d}")
        else:
            buoi_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", "SCAN_GOP", "CHUA_PHAN_LOAI")
        bkey = (buoi_dir, p["group"])
        buckets.setdefault(bkey, []).append(p)

    # Tách vật lý thành các file PDF chuẩn trong từng thư mục file_scan
    src_doc = pymupdf.open(pdf_path)
    created_scans = []
    for (buoi_dir, group), plist in sorted(buckets.items()):
        # Lấy prefix ngắn gọn chuẩn cho file scan (VD: '9KT' -> 'KT', '8TS' -> 'TS', '9_THI_THU' -> 'Scan')
        if "THI_THU" in group:
            prefix = "Scan"
        else:
            prefix = re.sub(r"^\d+", "", group) or group
        file_scan_dir = os.path.join(buoi_dir, "file_scan")
        out_pdf = _next_available_scan_path(file_scan_dir, prefix)

        out_doc = pymupdf.open()
        inferred_cnt = 0
        for p in plist:
            out_doc.insert_pdf(src_doc, from_page=p["p_front"], to_page=p["p_front"])
            if p["p_back"] is not None:
                out_doc.insert_pdf(src_doc, from_page=p["p_back"], to_page=p["p_back"])
            else:
                out_doc.new_page(width=595, height=842)
            if p["reason"] == "suy_luan_theo_xap":
                inferred_cnt += 1
        out_doc.save(out_pdf, garbage=4, deflate=True)
        out_doc.close()

        rel_out = os.path.relpath(out_pdf, REPO_ROOT)
        note = f" (gồm {inferred_cnt} bài suy luận theo xấp)" if inferred_cnt else ""
        print(f" -> [TÁCH XONG] {group:<10} | {len(plist):2d} bài | {rel_out}{note}", flush=True)
        created_scans.append({
            "group": group,
            "buoi_dir": buoi_dir,
            "scan_pdf": out_pdf,
            "paper_count": len(plist),
            "inferred_count": inferred_cnt,
            "students": [p["matched_name"] or p["meta"].get("ho_va_ten", "") for p in plist]
        })
    src_doc.close()
    manifest_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", "SCAN_GOP", "DA_XU_LY")
    os.makedirs(manifest_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(pdf_path))[0]
    manifest_path = os.path.join(manifest_dir, f"{stem}_manifest.json")
    try:
        with open(manifest_path, "w", encoding="utf-8") as mf:
            json.dump({
                "source_pdf": pdf_path,
                "total_pages": len(headers),
                "total_papers": len(papers),
                "splits": created_scans,
                "papers": [
                    {
                        "pages": [p["p_front"] + 1, (p["p_back"] + 1) if p["p_back"] is not None else None],
                        "grade": p["grade"],
                        "tuan": p["tuan"],
                        "buoi": p["buoi"],
                        "group": p["group"],
                        "reason": p["reason"],
                        "raw_name": p["meta"].get("ho_va_ten", ""),
                        "ma_hs": p["meta"].get("ma_hoc_sinh", ""),
                        "matched_name": p["matched_name"],
                    }
                    for p in papers
                ],
            }, mf, ensure_ascii=False, indent=2)
    except Exception:
        pass
    return {"source_pdf": pdf_path, "total_papers": len(papers), "splits": created_scans}


def main():
    parser = argparse.ArgumentParser(description="Tự động tách & chấm 1 file scan gộp nhiều lớp từ QuanLyChamThi/SCAN_GOP")
    parser.add_argument("--scan", default=None, help="Đường dẫn 1 file PDF scan gộp cụ thể")
    parser.add_argument("--dir", default=os.path.join(REPO_ROOT, "QuanLyChamThi", "SCAN_GOP"), help="Thư mục chứa các file scan gộp (mặc định: QuanLyChamThi/SCAN_GOP)")
    parser.add_argument("--split-only", action="store_true", help="Chỉ tách file về đúng thư mục lớp, chưa chấm")
    parser.add_argument("--workers", type=int, default=4, help="Số luồng chấm AI song song")
    parser.add_argument("--no-archive", action="store_true", help="Không di chuyển file gốc sang SCAN_GOP/DA_XU_LY sau khi tách")
    parser.add_argument("--keep-local", action="store_true", help="Giữ lại các file PDF cục bộ sau khi chấm & đồng bộ Google Drive (mặc định tự động xóa)")
    args = parser.parse_args()

    for _env_cand in (os.path.join(REPO_ROOT, ".env"), os.path.join(os.path.dirname(REPO_ROOT), ".env")):
        if os.path.exists(_env_cand):
            load_dotenv(_env_cand, override=True)
            break
    else:
        load_dotenv(override=True)
    client = OpenAI(
        base_url=os.getenv("OPENAI_BASE_URL", "https://apivn.vn/v1"),
        api_key=os.getenv("OPENAI_API_KEY"),
        timeout=90.0
    )
    model = os.getenv("OPENAI_MODEL", "gemini-3.8-flash")

    scan_files = []
    if args.scan:
        scan_files.append(os.path.abspath(args.scan))
    elif os.path.isdir(args.dir):
        for fn in sorted(os.listdir(args.dir)):
            fp = os.path.join(args.dir, fn)
            if os.path.isfile(fp) and fn.lower().endswith(".pdf"):
                scan_files.append(fp)

    if not scan_files:
        print(f"[!] Không tìm thấy file PDF nào cần xử lý trong: {args.dir}")
        return

    all_splits = []
    archived_pdfs = []
    archive_dir = os.path.join(REPO_ROOT, "QuanLyChamThi", "SCAN_GOP", "DA_XU_LY")
    os.makedirs(archive_dir, exist_ok=True)

    for sp in scan_files:
        res = split_multiclass_pdf(sp, client, model, workers=max(4, args.workers))
        all_splits.extend(res["splits"])
        if not args.no_archive and os.path.dirname(os.path.abspath(sp)) == os.path.abspath(os.path.join(REPO_ROOT, "QuanLyChamThi", "SCAN_GOP")):
            dst_arch = os.path.join(archive_dir, os.path.basename(sp))
            if os.path.exists(dst_arch):
                stem, ext = os.path.splitext(os.path.basename(sp))
                dst_arch = os.path.join(archive_dir, f"{stem}_{int(time.time())}{ext}")
            shutil.move(sp, dst_arch)
            archived_pdfs.append(dst_arch)
            print(f"[*] Đã lưu trữ file scan gộp gốc vào: {os.path.relpath(dst_arch, REPO_ROOT)}", flush=True)

    if args.split_only:
        print("\n[HOÀN TẤT PHA 1 - CHỈ TÁCH FILE]")
        return

    print(f"\n[*] Pha 2: Bắt đầu chấm độc lập từng lớp ({len(all_splits)} lớp đã tách)...", flush=True)
    all_ok = True
    for idx, item in enumerate(all_splits, 1):
        print(f"\n{'='*70}\n [LỚP {idx}/{len(all_splits)}] {item['group']} ({item['paper_count']} bài) -> {item['scan_pdf']}\n{'='*70}", flush=True)
        if "CHUA_RO_LOP" in item["group"] or "CHUA_PHAN_LOAI" in item["buoi_dir"]:
            print(" [!] Bỏ qua chấm tự động phần chưa rõ lớp — vui lòng kiểm tra file đã tách.", flush=True)
            all_ok = False
            continue
        cmd = [sys.executable, os.path.join(REPO_ROOT, "cham_thi_offline.py"), "--scan", item["scan_pdf"], "--workers", str(args.workers)]
        if args.keep_local:
            cmd.append("--keep-local")
        proc = subprocess.run(cmd, cwd=REPO_ROOT)
        if proc.returncode != 0:
            all_ok = False

    # Sau khi toàn bộ các lớp tách ra đã chấm & đồng bộ Google Drive thành công, dọn file scan gộp gốc trong DA_XU_LY (giữ lại *_manifest.json)
    if all_ok and not args.keep_local and archived_pdfs:
        freed = 0
        removed = 0
        for ap in archived_pdfs:
            if os.path.isfile(ap):
                try:
                    freed += os.path.getsize(ap)
                    os.remove(ap)
                    removed += 1
                except Exception:
                    pass
        if removed:
            print(f"\n[*] 🧹 Đã tự động dọn {removed} file scan gộp gốc ({freed / (1024*1024):.2f} MB) trong SCAN_GOP/DA_XU_LY (giữ lại manifest.json).", flush=True)


if __name__ == "__main__":
    main()
