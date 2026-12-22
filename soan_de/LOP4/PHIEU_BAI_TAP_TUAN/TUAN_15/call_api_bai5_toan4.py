# -*- coding: utf-8 -*-
import os
import json
import requests
from dotenv import load_dotenv

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(CUR_DIR, "..", "..", ".."))
load_dotenv(os.path.join(REPO_ROOT, ".env"))

url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

prompt = r"""Bạn là chuyên gia biên soạn đề Toán Tiểu học nâng cao (Toán lớp 4, Học kì 1, chương trình GDPT 2018 - Kết nối tri thức / Cánh diều).
Hãy thiết kế và thẩm định chặt chẽ **7 bài toán Hình học tư duy (Bài 5 - 1,0 điểm)** cho 7 mã đề (1501, 1502, 1503, 1504, 1505, 1506, 1507) của Phiếu Bài Tập Tuần 15 Toán Lớp 4 (chủ đề: Hai đường thẳng song song, vuông góc, hình chữ nhật, hình vuông, chu vi và diện tích).

RÀNG BUỘC BẮT BUỘC:
1. KIẾN THỨC CHUẨN LỚP 4 HK1:
   - CHỈ dùng số tự nhiên (TUYỆT ĐỐI KHÔNG dùng số thập phân, không dùng phân số phức tạp, không dùng công thức diện tích tam giác/hình thang/hình tròn của lớp 5).
   - CHỈ dùng kiến thức: hai đường thẳng song song/vuông góc, hình chữ nhật, hình vuông, chu vi & diện tích hình chữ nhật/hình vuông, bài toán tổng-hiệu / cắt ghép / dịch chuyển đoạn thẳng.
   - Đề bài ngắn gọn (3-5 dòng khi đặt trong cột rộng 60% trang A4 bên cạnh hình vẽ TikZ), dễ hiểu với học sinh lớp 4 khá-giỏi, lời giải tối đa 4-6 dòng (vừa vặn trong 7 dòng kẻ chấm).
2. MỖI MÃ ĐỀ 1 DẠNG TƯ DUY KHÁC NHAU (đều có hình vẽ minh họa rõ ràng):
   - **1501:** Mảnh vườn hình chữ nhật có 2 lối đi hình chữ nhật cắt nhau vuông góc hình chữ thập (song song với các cạnh). Tính diện tích phần trồng hoa (phần tô đậm) bằng mẹo dồn lối đi hoặc bù trừ phần giao.
   - **1502:** Hình bậc thang (gồm các cạnh vuông góc và song song) cho chiều rộng tổng và chiều cao tổng (không cho từng bậc nhỏ) -> yêu cầu tính CHU VI (mẹo đẩy các đoạn thẳng song song về hình chữ nhật bao ngoài) — hoặc cho đủ kích thước các bậc để tính cả chu vi bằng mẹo đẩy cạnh và diện tích. Hãy chọn kiểu chỉ cần hỏi 1 yêu cầu sắc sảo (hoặc 2 ý ngắn) để vừa 7 dòng kẻ!
   - **1503:** Hình chữ nhật lớn $ABCD$ được ghép khít bởi 5 hình chữ nhật nhỏ hoàn toàn giống nhau (ví dụ: 2 hình nằm ngang xếp chồng cạnh 3 hình dựng đứng, hoặc 3 hình dựng đứng bên trên + 2 hình nằm ngang bên dưới). Biết 1 kích thước hoặc chu vi hình lớn $ABCD$, tính diện tích hình chữ nhật lớn $ABCD$. (Nhớ kiểm tra tỉ lệ cạnh dài/rộng của hình nhỏ phải là số tự nhiên ĐẸP!).
   - **1504:** Hình vuông ban đầu được mở rộng một cạnh thêm $a\text{ cm}$ và cạnh kề thêm $a\text{ cm}$ (hoặc mở rộng về 1 phía / 2 phía thành hình chữ nhật/hình vuông lớn), biết phần diện tích tăng thêm (tô đậm) là $S\text{ cm}^2$. Tính diện tích hình vuông ban đầu (vẽ hình chia phần tăng thêm rõ ràng).
   - **1505:** Khung tranh / lối đi bao quanh hình chữ nhật (hoặc hình vuông): Một mảnh đất hình chữ nhật bên ngoài có lối đi rộng đều $d\text{ m}$ chạy xung quanh phía trong (hoặc phía ngoài), tô đậm phần lối đi (hoặc phần vườn bên trong). Tính diện tích phần tô đậm (học sinh dễ nhầm chỉ trừ $1$ lần $d$ thay vì $2 \times d$!).
   - **1506:** Hình chữ U (hoặc hình chữ C) tạo từ hình chữ nhật bị khoét lõm một hình chữ nhật ở giữa 1 cạnh (tất cả các góc đều là góc vuông). Yêu cầu tính CHU VI và DIỆN TÍCH phần tô đậm (mẹo tư duy: khi khoét lõm ở giữa cạnh thì diện tích giảm đi nhưng chu vi lại TĂNG thêm 2 lần chiều sâu vết lõm!).
   - **1507:** Hai hình vuông (hoặc 1 hình vuông và 1 hình chữ nhật) xếp chồng lên nhau một phần, phần chồng nhau là hình vuông nhỏ (tô đậm hoặc để trắng). Cho cạnh các hình, tính diện tích toàn bộ phần hình phủ (nguyên lý bù trừ: $S_1 + S_2 - S_{\text{chung}}$) hoặc diện tích phần không chồng nhau ($S_1 + S_2 - 2 \times S_{\text{chung}}$).

3. KIỂM CHỨNG TOÁN HỌC TUYỆT ĐỐI:
   - Mọi phép tính phải ra SỐ TỰ NHIÊN ĐẸP, hợp lý hình học (tỉ lệ các đoạn thẳng trên hình đúng thực tế).
   - Trả về đúng cấu trúc Markdown rõ ràng gồm cho mỗi mã đề (1501 -> 1507):
     + Đề bài (văn phong Toán 4 chuẩn mực, sẵn sàng đưa vào LaTeX)
     + Mô tả chi tiết hình vẽ & kích thước trên hình (các đỉnh, số đo, phần tô đậm)
     + Lời giải chi tiết từng bước kèm barem 1,0 điểm (chia đến 0,25đ)
     + Kiểm chứng lại toàn bộ phép tính.
"""

headers = {
    "Authorization": f"Bearer {key}",
    "Content-Type": "application/json",
}
payload = {
    "model": model,
    "messages": [{"role": "user", "content": prompt}],
    "temperature": 0.25,
}

print(f"Calling API {url} with model={model}...")
res = requests.post(url, headers=headers, json=payload, timeout=120)
res.raise_for_status()
ans = res.json()["choices"][0]["message"]["content"]

out_path = os.path.join(CUR_DIR, "review_api_bai5_toan4.md")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ans)
print(f"SUCCESS! Saved API response ({len(ans)} chars) to {out_path}")
