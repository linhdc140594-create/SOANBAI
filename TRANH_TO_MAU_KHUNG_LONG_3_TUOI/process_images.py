# -*- coding: utf-8 -*-
import os
import glob
from PIL import Image, ImageOps, ImageFilter
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(CUR_DIR, "images")
os.makedirs(IMAGES_DIR, exist_ok=True)

def clean_coloring_page(input_path, output_path, target_width=1800):
    """
    Tối ưu hóa ảnh tô màu cho bé 3 tuổi:
    - Chuyển sang ảnh grayscale
    - Khử hoàn toàn bóng xám / nhiễu
    - Tăng cường nét viền đen đậm, rõ nét
    - Đảm bảo nền trắng tinh khiết 100% (RGB: 255, 255, 255)
    """
    img = Image.open(input_path).convert("L")
    
    # Resize nếu ảnh quá lớn hoặc quá nhỏ
    w, h = img.size
    if w != target_width:
        new_h = int(h * (target_width / w))
        img = img.resize((target_width, new_h), Image.Resampling.LANCZOS)
    
    arr = np.array(img, dtype=np.float32)
    
    # Tách nét đen và nền trắng
    # Giá trị < 190 đưa về đen (0), > 230 đưa về trắng (255)
    # Tăng độ dày nét vẽ nhẹ bằng bộ lọc min nếu cần
    arr_clean = np.where(arr < 200, 0, 255).astype(np.uint8)
    
    clean_img = Image.fromarray(arr_clean)
    # Làm mượt đường biên nhẹ để in ra không bị răng cưa
    clean_img = clean_img.filter(ImageFilter.SMOOTH_MORE)
    arr_smooth = np.array(clean_img)
    arr_final = np.where(arr_smooth < 210, 0, 255).astype(np.uint8)
    
    final_img = Image.fromarray(arr_final).convert("RGB")
    final_img.save(output_path, "PNG", dpi=(300, 300))
    print(f"Processed: {output_path}")

if __name__ == "__main__":
    print("Image cleaner utility ready.")
