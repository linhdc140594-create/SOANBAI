# -*- coding: utf-8 -*-
import os
import sys
import json
from dotenv import load_dotenv

BASE_DIR = r"d:/GitHub/SOANBAI-main/LOP9/DETHITHU/ROAD_TO_24_12/BO_10_DE_THI_THU"
sys.path.append(BASE_DIR)
import api_helper

DE_01_PATH = os.path.join(BASE_DIR, "DE_01", "De_Thi_Thu_Toan_9_De_01.tex")
with open(DE_01_PATH, "r", encoding="utf-8") as f:
    de_01_content = f.read()

prompt = f"""
Bạn là chuyên gia khảo thí và biên soạn đề thi tuyển sinh vào lớp 10 THPT môn Toán (theo chương trình GDPT 2018).
Dưới đây là Đề thi gốc Đề số 01 (Mã đề 101):
```latex
{de_01_content}
```

NHIỆM VỤ CỦA BẠN:
Biên soạn ĐỀ THI TƯƠNG ĐƯƠNG - MÃ ĐỀ 102 (Đề số 01 - Mã đề 102) với các yêu cầu khắt khe sau:
1. Giữ nguyên 100% cấu trúc, mức độ nhận thức và ma trận kiến thức chuẩn của Đề 101:
   - Phần 1 (3,0 điểm): 12 câu trắc nghiệm nhiều lựa chọn (Câu 1 đến Câu 12).
   - Phần 2 (2,0 điểm): 2 câu trắc nghiệm Đúng - Sai (Câu 13: toán thực tế HPT, Câu 14: hình học tiếp tuyến đường tròn).
   - Phần 3 (2,0 điểm): 4 câu trả lời ngắn (Câu 15: BPT bậc nhất, Câu 16: biểu thức căn thức, Câu 17: toán thực tế tỉ số lượng giác, Câu 18: quạt tròn).
   - Phần II. Tự luận (3,0 điểm):
     * Câu 19a (0,5đ): Giải hệ phương trình bậc nhất 2 ẩn (nghiệm nguyên đẹp).
     * Câu 19b (0,5đ): Rút gọn biểu thức chứa căn thức bậc hai (rút gọn ra kết quả đẹp).
     * Câu 20 (1,5đ): Bài toán hình học đường tròn tương đương câu 20 của Đề 101.
     * Câu 21a (0,25đ): Bài toán thực tế cực trị thể tích (bể nước hoặc thùng chứa hình hộp chữ nhật).
     * Câu 21b (0,25đ): Bất đẳng thức / cực trị 3 biến đối xứng phân hóa 9+ / 10 điểm.
2. Số liệu toán học phải được đổi tương đương, nghiệm nguyên đẹp, logic hoàn hảo, không có lỗi toán học.
3. Câu 20 và Câu 21 phải được giải kiểm chứng chặt chẽ, chính xác tuyệt đối.
4. Xuất ra 2 phần rõ ràng:
   PHẦN A: Toàn bộ mã nguồn LaTeX của file đề thi Mã đề 102 (từ \documentclass đến \end{{document}}), tiêu đề ghi rõ: ĐỀ THI THỬ SỐ 01 -- MÃ ĐỀ 102.
   PHẦN B: Bảng đáp án trắc nghiệm (Phần 1, 2, 3) và Lời giải chi tiết + thang điểm từng bước cho các câu tự luận 19, 20, 21.

Hãy tạo nội dung chất lượng cao nhất.
"""

print("Calling API (claude-sonnet-5-5) to generate Ma de 102...")
response = api_helper.call_api(prompt, system_prompt="You are an expert Math exam creator for Vietnamese Grade 9 students.")
print(f"API response received! Length: {len(response)} characters")

out_log = os.path.join(BASE_DIR, "DE_01", "api_generate_ma_102.txt")
with open(out_log, "w", encoding="utf-8") as f:
    f.write(response)
print(f"Saved response to {out_log}")
