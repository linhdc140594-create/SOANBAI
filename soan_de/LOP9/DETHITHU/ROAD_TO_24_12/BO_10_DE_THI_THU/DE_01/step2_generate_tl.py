# -*- coding: utf-8 -*-
import os
import sys
import json
from api_chunk_caller import call_api

BASE_DIR = r"d:/GitHub/SOANBAI-main/LOP9/DETHITHU/ROAD_TO_24_12/BO_10_DE_THI_THU/DE_01"

prompt_tl = """
Hãy tạo PHẦN TỰ LUẬN MÃ ĐỀ 102 (tương đương với Mã đề 101 của Đề thi tuyển sinh lớp 10 môn Toán) và giải chi tiết từng bước.
Ma trận gồm 3 câu (3,0 điểm):

1. Câu 19 (1,0 điểm):
   a) (0,5 điểm): Giải hệ phương trình bậc nhất 2 ẩn (nghiệm nguyên đẹp, ví dụ x=3, y=-2 hoặc x=1, y=4, khác Đề 101).
   b) (0,5 điểm): Cho biểu thức B = ( (√x)/(√x - 2) - (2√x)/(√x + 2) + (4√x - 8)/(x - 4) ) : (√x + 1)/(√x + 2) với x > 0, x ≠ 4, x ≠ 1 (hoặc dạng tương tự có mẫu x - a^2). Yêu cầu rút gọn biểu thức B.

2. Câu 20 (1,5 điểm) - Hình học đường tròn:
   Cho đường tròn (O; R), đường kính AB. Trên tiếp tuyến của (O) tại B, lấy điểm M (M ≠ B). Từ M kẻ tiếp tuyến thứ hai MC với (O) (C là tiếp điểm). Kẻ CH ⊥ AB tại H (H ∈ AB). Đoạn thẳng MA cắt (O) tại K (K ≠ A) và cắt CH tại N.
   a) (0,75 điểm): Chứng minh bốn điểm B, M, C, O cùng thuộc một đường tròn.
   b) (0,75 điểm): Chứng minh MB² = MK · MA và N là trung điểm của đoạn thẳng CH.
   (Hãy chứng minh chặt chẽ từng bước).

3. Câu 21 (0,5 điểm) - Phân hóa 9+ / 10 điểm:
   a) (0,25 điểm): Một hộ gia đình muốn xây dựng một bể nước ngầm không có nắp đậy dạng hình hộp chữ nhật có đáy hình vuông, thể tích V = 108 m³ (hoặc V = 4 m³, hoặc V = 500 m³). Tìm các kích thước đáy và chiều sâu để diện tích vật liệu xây dựng (gồm đáy và 4 mặt bên) là nhỏ nhất. (Giải bằng BĐT AM-GM/Cô-si cho 3 số dương, kiểm chứng dấu bằng).
   b) (0,25 điểm): Cho ba số thực dương a, b, c thỏa mãn a + b + c ≤ 3 (hoặc a + b + c ≤ 6). Tìm giá trị nhỏ nhất của biểu thức:
      Q = a² + b² + c² + 2/a + 2/b + 2/c (hoặc biến thể tương đương).
      (Giải chi tiết từng bước, kiểm chứng điểm rơi).

YÊU CẦU:
1. Đề bài bằng mã nguồn LaTeX chuẩn cho Câu 19, Câu 20, Câu 21.
2. Lời giải chi tiết và thang điểm (barem) chia nhỏ đến 0,25đ cho từng ý.
"""

print("Generating Part 2 (Tu luan Ma de 102)...")
res_tl = call_api(prompt_tl)
with open(os.path.join(BASE_DIR, "ma_102_tu_luan.txt"), "w", encoding="utf-8") as f:
    f.write(res_tl)
print("Part 2 saved!")
