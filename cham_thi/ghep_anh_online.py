"""
================================================================================
TIỆN ÍCH GHÉP ẢNH BÀI THI HỌC SINH ONLINE THÀNH FILE SCAN PDF CHUẨN (CHAMTHI)
- Tự động xoay thẳng theo cảm biến điện thoại (Fix EXIF Orientation).
- Tự động xoay dọc khổ A4 (Portrait) nếu ảnh bị chụp nằm ngang.
- Tự động căn chỉnh và chèn ảnh vừa vặn trang A4, tránh méo hình.
- Xuất ra 1 file PDF scan duy nhất (2 trang / học sinh) sẵn sàng cho Bước 2.
================================================================================
"""

import os
import sys
import argparse
from PIL import Image, ImageOps
import pymupdf

if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
if sys.stderr:
    try:
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

SUPPORTED_EXTS = ('.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tiff')

def fix_orientation(img: Image.Image) -> Image.Image:
    """Tự động xoay đúng chiều theo cờ EXIF của điện thoại."""
    try:
        img = ImageOps.exif_transpose(img)
    except Exception:
        pass
    # Nếu ảnh vẫn nằm ngang (chiều rộng > chiều cao), xoay 270 độ để thành khổ dọc
    if img.width > img.height:
        img = img.rotate(270, expand=True)
    return img

def fit_image_to_a4(page: pymupdf.Page, img_path: str, a4_w: float = 595.0, a4_h: float = 842.0):
    """
    Chèn ảnh vào trang A4 sao cho giữ nguyên tỷ lệ (aspect ratio),
    căn giữa trang, không bị méo và nén dung lượng tối ưu.
    """
    with Image.open(img_path) as raw_img:
        img = fix_orientation(raw_img)
        w, h = img.size

        # Tính tỷ lệ thu phóng vừa vặn khung A4 (với lề nhỏ 10pt)
        margin = 10.0
        max_w = a4_w - 2 * margin
        max_h = a4_h - 2 * margin

        scale = min(max_w / w, max_h / h)
        final_w = w * scale
        final_h = h * scale

        # Tọa độ căn giữa trang
        x0 = (a4_w - final_w) / 2.0
        y0 = (a4_h - final_h) / 2.0
        x1 = x0 + final_w
        y1 = y0 + final_h

        # Nén JPEG tối ưu trước khi nạp vào PDF
        temp_file = f"_temp_crop_{os.path.basename(img_path)}.jpg"
        img.convert("RGB").save(temp_file, format="JPEG", quality=85, optimize=True)

        try:
            page.insert_image(pymupdf.Rect(x0, y0, x1, y1), filename=temp_file)
        finally:
            if os.path.exists(temp_file):
                try:
                    os.remove(temp_file)
                except Exception:
                    pass

def convert_images_to_pdf(input_dir: str, output_pdf: str):
    """Gom toàn bộ ảnh trong thư mục và ghép thành file PDF scan chuẩn A4."""
    if not os.path.isdir(input_dir):
        print(f"[!] Thư mục '{input_dir}' không tồn tại!")
        return False

    # Lấy danh sách ảnh và sắp xếp thứ tự tự nhiên (01, 02, ..., p1, p2)
    files = [f for f in os.listdir(input_dir) if os.path.splitext(f)[1].lower() in SUPPORTED_EXTS]
    
    import re
    def natural_sort_key(s):
        return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]
    
    files.sort(key=natural_sort_key)

    if not files:
        print(f"[!] Không tìm thấy file ảnh hợp lệ nào trong '{input_dir}'!")
        return False

    print(f"[*] Đã tìm thấy {len(files)} ảnh bài làm trong '{input_dir}'")
    print(f"[*] Đang xử lý chuẩn hóa EXIF, khổ A4 và ghép PDF...")

    doc = pymupdf.open()
    A4_W, A4_H = 595.0, 842.0

    for idx, fname in enumerate(files):
        img_path = os.path.join(input_dir, fname)
        page = doc.new_page(width=A4_W, height=A4_H)
        fit_image_to_a4(page, img_path, a4_w=A4_W, a4_h=A4_H)
        print(f"  -> [Trang {idx+1:02d}/{len(files):02d}] {fname}")

    os.makedirs(os.path.dirname(os.path.abspath(output_pdf)), exist_ok=True)
    doc.save(output_pdf)
    doc.close()

    print(f"\n[OK] GHÉP THÀNH CÔNG!")
    print(f" -> File PDF đầu ra: {output_pdf}")
    print(f" -> Tổng số trang: {len(files)} trang ({len(files)//2} học sinh)")
    print(f" -> Bạn có thể bắt đầu chấm bằng lệnh:")
    print(f'    python cham_thi_offline.py --scan "{output_pdf}" --action review')
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ghép ảnh bài thi học sinh online thành file scan PDF chuẩn A4.")
    parser.add_argument("--input", "-i", type=str, default="anh_online", help="Thư mục chứa ảnh bài làm của học sinh")
    parser.add_argument("--output", "-o", type=str, default="scan_online.pdf", help="Đường dẫn file PDF xuất ra")
    args = parser.parse_args()

    convert_images_to_pdf(args.input, args.output)
