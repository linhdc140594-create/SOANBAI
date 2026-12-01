import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = os.getenv('APIVN_BASE_URL', 'https://apivn.vn/v1').rstrip('/') + '/chat/completions'
key = os.getenv('APIVN_API_KEY')
model = os.getenv('APIVN_MODEL', 'claude-sonnet-5-5')

headers = {
    'Authorization': f'Bearer {key}',
    'Content-Type': 'application/json'
}

prompt = """Bạn là chuyên gia tổ chức thi và biên soạn đáp án môn Toán 9 THCS chuẩn chương trình GDPT 2018 (sách Kết nối tri thức & Cánh diều).
Hãy thẩm định và viết lời giải chi tiết từng bước kèm thang điểm (barem) chuẩn mực chia nhỏ tới 0,25 điểm cho bài toán hình học sau:

ĐỀ BÀI:
Cho nửa đường tròn tâm $O$, bán kính $R$, đường kính $AB$. Lấy điểm $C$ trên nửa đường tròn sao cho $CA > CB$ ($C$ khác $A$ và $B$). Tiếp tuyến tại $A$ và $C$ của nửa đường tròn cắt nhau tại $D$. Gọi $H$ là giao điểm của $OD$ và $AC$.
a) (1,25 điểm) Chứng minh bốn điểm $A, D, C, O$ cùng thuộc một đường tròn.
b) (1,25 điểm) Chứng minh $OD \\perp AC$ tại $H$ và $OH \\cdot OD = R^2$.

YÊU CẦU:
1. Trình bày lời giải sư phạm mạch lạc, chặt chẽ, chính xác tuyệt đối theo SGK Toán 9 mới.
2. Barem điểm chi tiết đến 0,25đ cho cả câu a và câu b (tổng 2,5 điểm).
3. Chỉ ra các lỗi học sinh lớp 9 thường gặp khi làm bài này.
"""

payload = {
    "model": model,
    "messages": [
        {"role": "user", "content": prompt}
    ],
    "temperature": 0.2
}

try:
    res = requests.post(url, headers=headers, json=payload, timeout=60)
    res.raise_for_status()
    ans = res.json()['choices'][0]['message']['content']
    out_path = os.path.join(os.path.dirname(__file__), 'review_api_cau13.md')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(ans)
    print("API consultation succeeded! Output saved to review_api_cau13.md")
except Exception as e:
    print("API Error:", e)
