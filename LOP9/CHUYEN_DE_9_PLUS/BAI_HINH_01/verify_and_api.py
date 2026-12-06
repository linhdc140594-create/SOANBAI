import os
import math
import requests
from dotenv import load_dotenv

# 1. Coordinate verification
C = (0.0, 0.0)
A = (0.0, 3.0)
B = (4.0, 3.0)
M = (72/25, -21/25)

for t in [1.2, 2.0, 3.0]:
    N = (t, 3.0)
    P = (M[0] + t*(-7/25), M[1] + t*(-24/25))
    I = ((N[0]+P[0])/2, (N[1]+P[1])/2)
    # Check collinearity of A, I, M via cross product (I - A) x (M - A)
    cross = (I[0]-A[0])*(M[1]-A[1]) - (I[1]-A[1])*(M[0]-A[0])
    # Parameter s such that I = A + s*(M - A)
    s = (I[0]-A[0]) / (M[0]-A[0])
    # Check angles CIN, CIP, CAN, CMP
    def dot(u, v): return u[0]*v[0] + u[1]*v[1]
    def vec(X, Y): return (Y[0]-X[0], Y[1]-X[1])
    # Check if A, C, N, I are concyclic and which order (convex vs bowtie)
    # Center of circle on diameter CN:
    O1 = ((C[0]+N[0])/2, (C[1]+N[1])/2)
    r1_C = math.hypot(C[0]-O1[0], C[1]-O1[1])
    r1_A = math.hypot(A[0]-O1[0], A[1]-O1[1])
    r1_I = math.hypot(I[0]-O1[0], I[1]-O1[1])
    # Center of circle on diameter CP:
    O2 = ((C[0]+P[0])/2, (C[1]+P[1])/2)
    r2_C = math.hypot(C[0]-O2[0], C[1]-O2[1])
    r2_M = math.hypot(M[0]-O2[0], M[1]-O2[1])
    r2_I = math.hypot(I[0]-O2[0], I[1]-O2[1])
    # Check sides of line CN for A and I:
    side_A = (N[0]-C[0])*(A[1]-C[1]) - (N[1]-C[1])*(A[0]-C[0])
    side_I = (N[0]-C[0])*(I[1]-C[1]) - (N[1]-C[1])*(I[0]-C[0])
    # Check sides of line CP for M and I:
    side_M = (P[0]-C[0])*(M[1]-C[1]) - (P[1]-C[1])*(M[0]-C[0])
    side_I2 = (P[0]-C[0])*(I[1]-C[1]) - (P[1]-C[1])*(I[0]-C[0])
    print(f"t={t}: cross(A,I,M)={cross:.6f}, s={s:.4f} (0<s<1 means I between A,M)")
    print(f"  Circle(CN): rC={r1_C:.4f}, rA={r1_A:.4f}, rI={r1_I:.4f}; side_A={side_A:.2f}, side_I={side_I:.2f} (opposite={side_A*side_I<0})")
    print(f"  Circle(CP): rC={r2_C:.4f}, rM={r2_M:.4f}, rI={r2_I:.4f}; side_M={side_M:.2f}, side_I2={side_I2:.2f} (opposite={side_M*side_I2<0})")

# 2. Call API (claude-sonnet-5-5) for rigorous verification & proof tree design
load_dotenv()
url = os.getenv('APIVN_BASE_URL', 'https://apivn.vn/v1').rstrip('/') + '/chat/completions'
key = os.getenv('APIVN_API_KEY')
model = os.getenv('APIVN_MODEL', 'claude-sonnet-5-5')

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10. Hãy thẩm định chặt chẽ bài toán hình học sau (chú ý vị trí tương đối các điểm, các tứ giác nội tiếp có đúng thứ tự đỉnh lồi không, không bị lỗi góc nội tiếp nhầm phía!):

ĐỀ BÀI (BAI_HINH_01):
Cho tam giác ABC vuông tại A. Vẽ đường tròn tâm C, bán kính CA. Từ điểm B kẻ tiếp tuyến BM với đường tròn (C; CA) (M là tiếp điểm, M và A nằm khác phía đối với đường thẳng BC).
a) Chứng minh tứ giác ACMB nội tiếp một đường tròn.
b) Lấy điểm N thuộc đoạn thẳng AB (N khác A, N khác B). Lấy điểm P thuộc tia đối của tia MB sao cho MP = AN.
   1) Chứng minh tam giác CPN là tam giác cân tại C.
   2) Chứng minh đường thẳng AM đi qua trung điểm của đoạn thẳng NP.

YÊU CẦU:
1. Kiểm chứng chặt chẽ câu b2:
   - Với I là trung điểm của NP, hãy kiểm tra xem điểm A và điểm I nằm CÙNG PHÍA hay KHÁC PHÍA đối với đường thẳng CN? Tứ giác nội tiếp đường kính CN có thứ tự 4 đỉnh là gì?
   - Điểm M và điểm I nằm CÙNG PHÍA hay KHÁC PHÍA đối với đường thẳng CP? Tứ giác nội tiếp đường kính CP có thứ tự 4 đỉnh là gì?
   - Kiểm tra xem ta nên dùng Cặp góc đối đỉnh / tổng góc 180 độ (ví dụ góc CIA + góc CIM = 180 độ hay góc NIA = góc MIP) như thế nào cho CHÍNH XÁC TUYỆT ĐỐI theo hình vẽ thực tế!
2. Đề xuất sơ đồ phân tích đi lên (Reverse Analysis Tree - mũi tên đi từ dưới lên trên, giống sách vở bài tập sơ đồ tư duy) ngắn gọn, súc tích, chính xác từng ký hiệu cho:
   - Câu a
   - Câu b1
   - Câu b2
3. Lời giải xuôi ngắn gọn, chặt chẽ tuyệt đối cho cả 3 ý.
"""

headers = {'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'}
payload = {"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0.1}

try:
    res = requests.post(url, headers=headers, json=payload, timeout=90)
    res.raise_for_status()
    ans = res.json()['choices'][0]['message']['content']
    out_path = os.path.join(os.path.dirname(__file__), 'review_api_workbook.md')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(ans)
    print("API review saved to review_api_workbook.md")
except Exception as e:
    print("API Error:", e)
