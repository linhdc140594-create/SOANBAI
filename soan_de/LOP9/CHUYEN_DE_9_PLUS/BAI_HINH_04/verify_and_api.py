import os
import math
import requests
from dotenv import load_dotenv

# Exact coordinate check for BAI_HINH_04
# Acute triangle ABC with AB < AC
# Choose clean coordinates for a well-proportioned acute triangle
B = (-1.8, 0.0)
C = (2.2, 0.0)
A = (-0.55, 2.75)

def foot(P, U, V):
    ux, uy = V[0]-U[0], V[1]-U[1]
    t = ((P[0]-U[0])*ux + (P[1]-U[1])*uy) / (ux*ux + uy*uy)
    return (U[0] + t*ux, U[1] + t*uy)

def dist(P, Q):
    return math.hypot(P[0]-Q[0], P[1]-Q[1])

def angle_deg(P, V, Q):
    u = (P[0]-V[0], P[1]-V[1])
    w = (Q[0]-V[0], Q[1]-V[1])
    dot = u[0]*w[0] + u[1]*w[1]
    c = dot / (math.hypot(*u)*math.hypot(*w))
    return math.degrees(math.acos(max(-1, min(1, c))))

I = foot(A, B, C)
K = foot(B, A, C)
L = foot(C, A, B)

# Orthocenter H: x = A[0], on line BK
t_h = (A[0] - B[0]) / (K[0] - B[0])
H = (A[0], B[1] + t_h * (K[1] - B[1]))

# Verify H also lies on CL
t_cl = (H[0] - C[0]) / (L[0] - C[0])
y_cl = C[1] + t_cl * (L[1] - C[1])

print(f"A={A}, B={B}, C={C}")
print(f"I=({I[0]:.3f}, {I[1]:.3f})")
print(f"K=({K[0]:.3f}, {K[1]:.3f})")
print(f"L=({L[0]:.3f}, {L[1]:.3f})")
print(f"H=({H[0]:.3f}, {H[1]:.3f}) [check CL y={y_cl:.3f}]")
print(f"AB={dist(A,B):.3f} < AC={dist(A,C):.3f}, BC={dist(B,C):.3f}")
print(f"Angles of ABC: A={angle_deg(B,A,C):.2f}, B={angle_deg(A,B,C):.2f}, C={angle_deg(A,C,B):.2f}")

# Check part b
print("--- Part b ---")
print(f"AKL = {angle_deg(A,K,L):.2f}, AHL = {angle_deg(A,H,L):.2f}")
print(f"IKC = {angle_deg(I,K,C):.2f}, IHC = {angle_deg(I,H,C):.2f}")
print(f"LKB = {angle_deg(L,K,B):.2f}, IKB = {angle_deg(I,K,B):.2f}")

# Check part c
print("--- Part c ---")
print(f"LIH = {angle_deg(L,I,H):.2f}, LBH = {angle_deg(L,B,H):.2f}")
print(f"KIH = {angle_deg(K,I,H):.2f}, KCH = {angle_deg(K,C,H):.2f}")
print(f"ILH = {angle_deg(I,L,H):.2f}, KLH = {angle_deg(K,L,H):.2f}")

# Distance from H to sides of triangle IKL (inradius of IKL)
def pt_line_dist(P, U, V):
    return abs((V[1]-U[1])*P[0] - (V[0]-U[0])*P[1] + V[0]*U[1] - V[1]*U[0]) / dist(U, V)

r_IK = pt_line_dist(H, I, K)
r_KL = pt_line_dist(H, K, L)
r_LI = pt_line_dist(H, L, I)
print(f"Inradius of IKL from H: d(H,IK)={r_IK:.4f}, d(H,KL)={r_KL:.4f}, d(H,LI)={r_LI:.4f}")

# Call API (claude-sonnet-5-5)
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '..', '..', '.env'))
url = os.getenv('APIVN_BASE_URL', 'https://apivn.vn/v1').rstrip('/') + '/chat/completions'
key = os.getenv('APIVN_API_KEY')
model = os.getenv('APIVN_MODEL', 'claude-sonnet-5-5')

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10 (SGK GDPT 2018). Hãy thẩm định chặt chẽ bài toán hình học sau:

ĐỀ BÀI (BAI_HINH_04):
Cho tam giác ABC có ba góc nhọn (AB < AC). Ba đường cao AI, BK, CL cắt nhau tại trực tâm H.
a) Chứng minh các tứ giác BIHL và CIHK nội tiếp đường tròn.
b) Chứng minh ∠AKL = ∠IKC và suy ra KB là tia phân giác của ∠LKI.
c) Chứng minh trực tâm H là tâm của đường tròn nội tiếp tam giác trực tâm IKL.

YÊU CẦU THẨM ĐỊNH:
1. Kiểm tra chặt chẽ câu b:
   - Cách chứng minh ∠AKL = ∠IKC nối tiếp trực tiếp câu a: dùng tứ giác AKHL nội tiếp (đường kính AH) => ∠AKL = ∠AHL (cùng chắn cung AL), kết hợp tứ giác CIHK nội tiếp (đã chứng minh câu a) => ∠IKC = ∠IHC (cùng chắn cung IC), và ∠AHL = ∠IHC (đối đỉnh).
   - Suy ra KB là tia phân giác của ∠LKI: cần kiểm tra kỹ điều kiện tia KB (tia KH) nằm giữa hai tia KL và KI (vì ΔABC nhọn nên H nằm trong ΔABC, K nằm giữa A và C, L thuộc cạnh AB, I thuộc cạnh BC nên hai tia KL, KI nằm về hai phía của đường thẳng BK và cùng thuộc một nửa mặt phẳng bờ AC; do ∠LKB = 90° - ∠AKL và ∠IKB = 90° - ∠IKC).
2. Kiểm tra chặt chẽ câu c:
   - So sánh 2 cách chứng minh IH là tia phân giác của ∠LIK:
     + Cách 1 (siêu ngắn, tận dụng trực tiếp cả 2 tứ giác câu a):
       * Trong tứ giác nội tiếp BIHL (câu a): ∠LIH = ∠LBH (cùng chắn cung LH).
       * Trong tứ giác nội tiếp CIHK (câu a): ∠KIH = ∠KCH (cùng chắn cung KH).
       * Mà ∠LBH = ∠KCH (vì cùng phụ với ∠BAC trong hai tam giác vuông ΔABK và ΔACL).
       * Suy ra ∠LIH = ∠KIH => IH là tia phân giác trong của ∠LIK!
     + Cách 2: chứng minh tương tự câu b (∠BIL = ∠CIK => ∠LIH = ∠KIH).
   - Nhận xét xem Cách 1 có vừa ngắn gọn, vừa chặt chẽ tuyệt đối, lại giúp học sinh thấy rõ sự kết nối trực tiếp với CẢ HAI tứ giác BIHL và CIHK ở câu a) không?
   - Lưu ý: Để kết luận H là tâm đường tròn nội tiếp ΔIKL, chỉ cần chỉ ra H là giao điểm của HAI đường phân giác trong (KH và IH) là đủ hay cần cả ba? Kiểm tra kỹ việc chỉ ra tia KH nằm trong ∠LKI và tia IH nằm trong ∠LIK.
3. Đề xuất sơ đồ phân tích đi lên (mũi tên hướng từ dưới lên trên) thật súc tích, logic chặt chẽ 100% cho câu b) và câu c) để đưa vào Vở Sơ Đồ Tư Duy 2 trang A4.
4. Trình bày lời giải xuôi chuẩn mực kèm barem điểm chia nhỏ đến 0,25đ cho cả ba câu a, b, c.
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
