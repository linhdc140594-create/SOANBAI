# -*- coding: utf-8 -*-
import os
import sys
import json
from api_chunk_caller import call_api

BASE_DIR = r"d:/GitHub/SOANBAI-main/LOP9/DETHITHU/ROAD_TO_24_12/BO_10_DE_THI_THU/DE_01"

prompt_tn = """
Hãy tạo ĐỀ THI TRẮC NGHIỆM MÃ ĐỀ 102 (tương đương với Mã đề 101 của Đề thi tuyển sinh lớp 10 môn Toán).
Ma trận gồm 18 câu:
- Phần 1 (3,0 điểm): 12 câu trắc nghiệm 4 lựa chọn (A, B, C, D):
  Câu 1: Rút gọn biểu thức căn bậc hai chứa căn số (tương tự 3√8 - √50 + √2).
  Câu 2: Tỉ số lượng giác góc nhọn trong tam giác vuông (tương tự sin, cos, tan, cot).
  Câu 3: Nhận biết bất phương trình bậc nhất 1 ẩn.
  Câu 4: Tính chất liên hệ giữa thứ tự và phép cộng/nhân bất đẳng thức.
  Câu 5: Căn bậc hai số học của một số chính phương (như 64, 49, 100).
  Câu 6: Điều kiện xác định của căn thức √(ax + b).
  Câu 7: Khai căn hằng đẳng thức √(x - a)^2 với x ≥ a.
  Câu 8: Căn bậc ba số học (như ∛-64, ∛-27).
  Câu 9: Công thức độ dài cung tròn hoặc diện tích hình quạt tròn bán kính R.
  Câu 10: Vị trí tương đối của đường thẳng và đường tròn (d > R, d = R, d < R).
  Câu 11: Vị trí tương đối của hai đường tròn (cắt nhau, tiếp xúc, ngoài nhau).
  Câu 12: Góc ở tâm và số đo cung bị chắn trong đường tròn.
- Phần 2 (2,0 điểm): 2 câu Đúng - Sai (mỗi câu 4 ý a, b, c, d):
  Câu 13: Bài toán thực tế lập hệ phương trình (ví dụ: hai tổ công nhân sản xuất sản phẩm vượt mức kế hoạch, đổi số liệu nghiệm nguyên đẹp).
  Câu 14: Bài toán hình học phẳng về 2 tiếp tuyến cắt nhau của đường tròn (O; R) và hệ thức lượng.
- Phần 3 (2,0 điểm): 4 câu trả lời ngắn:
  Câu 15: Tìm nghiệm của bất phương trình bậc nhất dạng a(x + b) + c > d(x + e) + f.
  Câu 16: Rút gọn biểu thức căn thức có chứa hằng đẳng thức dạng √( (√p - q)^2 ) + √p.
  Câu 17: Bài toán thực tế bóng tòa tháp / cây cao trên mặt đất dùng tan góc nâng.
  Câu 18: Tính diện tích hình quạt tròn thực tế (như quạt giấy xòe ra góc 120° hoặc 90°).

YÊU CẦU:
1. Xuất mã nguồn LaTeX các câu từ Câu 1 đến Câu 18 theo đúng định dạng.
2. Cung cấp BẢNG ĐÁP ÁN:
   - Phần 1: Câu 1 -> 12 (A/B/C/D)
   - Phần 2: Câu 13 (a, b, c, d: Đ/S), Câu 14 (a, b, c, d: Đ/S)
   - Phần 3: Câu 15, 16, 17, 18 (Đáp số ngắn)
"""

print("Generating Part 1 (Trac nghiem Ma de 102)...")
res_tn = call_api(prompt_tn)
with open(os.path.join(BASE_DIR, "ma_102_trac_nghiem.txt"), "w", encoding="utf-8") as f:
    f.write(res_tn)
print("Part 1 saved!")
