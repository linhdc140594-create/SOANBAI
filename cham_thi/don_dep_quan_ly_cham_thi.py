"""
CÔNG CỤ DỌN DẸP AN TOÀN THƯ MỤC QuanLyChamThi/
----------------------------------------------
Xóa các file PDF/TeX/ảnh nặng cục bộ đã hoàn thành và đã được sao lưu trên Google Drive:
  - ket_qua/.../hoc_sinh/pdf/
  - ket_qua/.../hoc_sinh/tex/
  - ket_qua/.../anh_bai_thi/
  - file_scan/*.pdf (của các buổi đã có kết quả chấm)
  - Các thư mục PDF bài lẻ & bản cũ: FILE_GOC/, FILE_TACH/, FILE_DA_CHAM/, FILE/, PDF gộp cũ trong ket_qua/
  - SCAN_GOP/DA_XU_LY/*.pdf (giữ lại *_manifest.json)
  - cache_images/

TUYỆT ĐỐI BẢO VỆ:
  - Toàn bộ thư mục de_goc/ (đề gốc, đáp án, ma trận)
  - Toàn bộ danh_sach_*.csv (danh sách lớp + Mã HS)
  - Toàn bộ BANG_DIEM.md, gemini_cache_*.json, page_map_*.json, *_manifest.json, *.xlsx
  - Các file PDF mới chưa chấm nằm trực tiếp trong SCAN_GOP/ (ngoài DA_XU_LY/)
"""

import os
import sys
import json
import argparse

if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, REPO_ROOT)

from src.drive_sync import (
    DEFAULT_LOCAL_DRIVE_ROOT,
    resolve_drive_route,
    rewrite_bang_diem_links_to_drive,
)

PROTECTED_EXTS = {".csv", ".md", ".json", ".xlsx", ".sty", ".py"}


def _is_inside_dir(rel_parts: list, folder_name: str) -> bool:
    target = folder_name.lower()
    return any(p.lower() == target for p in rel_parts[:-1])


def collect_cleanup_targets(ql_root: str, keep_scans: bool = False) -> list:
    """Quét QuanLyChamThi/ và thu thập danh sách (file_path, category, size_bytes) an toàn để xóa."""
    targets = []
    for dp, _, fns in os.walk(ql_root):
        rel_dir = os.path.relpath(dp, ql_root)
        dir_parts = [] if rel_dir == "." else rel_dir.replace("\\", "/").split("/")
        dir_parts_low = [p.lower() for p in dir_parts]

        # 1. Bảo vệ tuyệt đối de_goc/
        if "de_goc" in dir_parts_low:
            continue

        # 2. Bảo vệ file mới chờ tách nằm ở gốc SCAN_GOP/ (không trong DA_XU_LY)
        if dir_parts_low == ["scan_gop"]:
            continue

        for fn in fns:
            fpath = os.path.join(dp, fn)
            ext = os.path.splitext(fn)[1].lower()
            if ext in PROTECTED_EXTS:
                continue

            rel_parts = dir_parts + [fn]
            cat = None

            if _is_inside_dir(rel_parts, "hoc_sinh"):
                if "pdf" in dir_parts_low:
                    cat = "hoc_sinh/pdf"
                elif "tex" in dir_parts_low:
                    cat = "hoc_sinh/tex"
                else:
                    cat = "hoc_sinh/other"
            elif _is_inside_dir(rel_parts, "anh_bai_thi") or _is_inside_dir(rel_parts, "cache_images") or _is_inside_dir(rel_parts, "_latex_tmp"):
                cat = "temp_images_latex"
            elif _is_inside_dir(rel_parts, "file_scan"):
                if keep_scans:
                    continue
                if ext == ".pdf":
                    cat = "file_scan"
            elif any(x in dir_parts_low for x in ("file_goc", "file_tach", "file_da_cham", "file")):
                if keep_scans and any(x in dir_parts_low for x in ("file_goc",)):
                    continue
                if ext in {".pdf", ".jpg", ".jpeg", ".png"}:
                    cat = "bai_le_old_pdfs"
            elif "scan_gop" in dir_parts_low and "da_xu_ly" in dir_parts_low:
                if ext == ".pdf":
                    cat = "scan_gop_da_xu_ly"
            elif "ket_qua" in dir_parts_low:
                if ext in {".pdf", ".tex", ".aux", ".log", ".out", ".jpg", ".jpeg", ".png"}:
                    cat = "ket_qua_old_artifacts"

            if cat:
                try:
                    sz = os.path.getsize(fpath)
                except OSError:
                    sz = 0
                targets.append((fpath, cat, sz))
    return targets


def update_all_bang_diem_links(ql_root: str, drive_root: str = DEFAULT_LOCAL_DRIVE_ROOT) -> int:
    """Cập nhật toàn bộ BANG_DIEM.md để link PDF trỏ sang bản trên Google Drive thay vì bản cục bộ đã xóa."""
    updated = 0
    for dp, _, fns in os.walk(ql_root):
        if "BANG_DIEM.md" not in fns:
            continue
        bd_path = os.path.join(dp, "BANG_DIEM.md")
        norm_parts = os.path.relpath(dp, ql_root).replace("\\", "/").split("/")
        if "ket_qua" in [p.lower() for p in norm_parts]:
            scan_name = os.path.basename(dp)
            buoi_dir = os.path.dirname(os.path.dirname(dp))
            route = resolve_drive_route(source_path=buoi_dir, scan_name=scan_name)
        else:
            route = resolve_drive_route(source_path=dp, scan_name=None)
        dest = os.path.join(drive_root, route["rel_path"])
        if os.path.isdir(dest):
            if rewrite_bang_diem_links_to_drive(bd_path, dest):
                updated += 1
    return updated


def prune_empty_temp_dirs(ql_root: str) -> int:
    """Xóa các thư mục rỗng tạm (hoc_sinh, pdf, tex, anh_bai_thi, cache_images, _latex_tmp) nhưng giữ lại file_scan/ & de_goc/."""
    prunable = {"hoc_sinh", "pdf", "tex", "anh_bai_thi", "cache_images", "_latex_tmp"}
    removed = 0
    for dp, _, _ in os.walk(ql_root, topdown=False):
        if os.path.basename(dp).lower() in prunable:
            try:
                if not os.listdir(dp):
                    os.rmdir(dp)
                    removed += 1
            except OSError:
                pass
    return removed


def main():
    parser = argparse.ArgumentParser(description="Dọn dẹp an toàn file PDF/TeX nặng đã sao lưu trên Google Drive trong QuanLyChamThi/")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ thống kê file sẽ xóa, không xóa thật")
    parser.add_argument("--keep-scans", action="store_true", help="Giữ lại file_scan/*.pdf và FILE_GOC/")
    parser.add_argument("--drive-root", default=DEFAULT_LOCAL_DRIVE_ROOT, help="Đường dẫn thư mục Google Drive cục bộ")
    args = parser.parse_args()

    ql_root = os.path.join(REPO_ROOT, "QuanLyChamThi")
    if not os.path.isdir(ql_root):
        print(f"[!] Không tìm thấy thư mục: {ql_root}")
        return

    if not os.path.isdir(args.drive_root):
        raise SystemExit(f"[!] DỪNG AN TOÀN: Không tìm thấy ổ Google Drive tại '{args.drive_root}'. Không xóa bất kỳ file nào!")

    targets = collect_cleanup_targets(ql_root, keep_scans=args.keep_scans)
    summary = {}
    total_bytes = 0
    for _, cat, sz in targets:
        summary.setdefault(cat, {"files": 0, "bytes": 0})
        summary[cat]["files"] += 1
        summary[cat]["bytes"] += sz
        total_bytes += sz

    print("=" * 70)
    print(f" [{'DRY-RUN' if args.dry_run else 'THỰC THI'}] DỌN DẸP QuanLyChamThi/")
    print("=" * 70)
    for cat, info in sorted(summary.items(), key=lambda kv: kv[1]["bytes"], reverse=True):
        print(f" - {cat:<25}: {info['files']:5d} file | {info['bytes'] / (1024*1024):8.2f} MB")
    print("-" * 70)
    print(f" TỔNG CỘNG                 : {len(targets):5d} file | {total_bytes / (1024*1024):8.2f} MB")

    if args.dry_run:
        print("\n[*] Chế độ --dry-run: chưa xóa file nào.")
        return

    updated_bd = update_all_bang_diem_links(ql_root, drive_root=args.drive_root)
    deleted = 0
    freed = 0
    errors = 0
    for fpath, _, sz in targets:
        try:
            os.remove(fpath)
            deleted += 1
            freed += sz
        except Exception as e:
            errors += 1
            print(f" [!] Không xóa được {fpath}: {e}")

    pruned_dirs = prune_empty_temp_dirs(ql_root)
    print(f"\n[V] Đã xóa {deleted} file, giải phóng {freed / (1024*1024):.2f} MB (lỗi: {errors}).")
    print(f"[V] Đã cập nhật link Drive trong {updated_bd} file BANG_DIEM.md và gỡ {pruned_dirs} thư mục tạm rỗng.")


if __name__ == "__main__":
    main()
