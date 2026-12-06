import os
import math
import requests
from dotenv import load_dotenv

# Exact coordinate check for BAI_HINH_03
# Circle (O; R=1.6), diameter BC horizontal: B=(-1.6, 0), C=(1.6, 0), O=(0,0)
R = 1.6
O = (0.0, 0.0)
B = (-R, 0.0)
C = (R, 0.0)
# Acute triangle ABC with AB < AC: choose A=(-0.55, 2.35)
A = (-0.55, 2.35)

def foot(P, U, V):
    ux, uy = V[0]-U[0], V[1]-U[1]
    t = ((P[0]-U[0])*ux + (P[1]-U[1])*uy) / (ux*ux + uy*uy)
    return (U[0] + t*ux, U[1] + t*uy)

D = foot(C, A, B)
E = foot(B, A, C)
F = (A[0], 0.0) # foot of A on BC
# H is intersection of x = A[0] and line BE:
t_h = (A[0] - B[0]) / (E[0] - B[0])
H = (A[0], B[1] + t_h*(E[1] - B[1]))
I = ((A[0]+H[0])/2, (A[1]+H[1])/2)

def angle_deg(P, V, Q):
    u = (P[0]-V[0], P[1]-V[1])
    w = (Q[0]-V[0], Q[1]-V[1])
    dot = u[0]*w[0] + u[1]*w[1]
    c = dot / (math.hypot(*u)*math.hypot(*w))
    return math.degrees(math.acos(max(-1, min(1, c))))

print(f"A={A}, B={B}, C={C}, O={O}")
print(f"D=({D[0]:.3f},{D[1]:.3f}), E=({E[0]:.3f},{E[1]:.3f}), H=({H[0]:.3f},{H[1]:.3f}), I=({I[0]:.3f},{I[1]:.3f}), F=({F[0]:.3f},{F[1]:.3f})")
print(f"Check |OD|={math.hypot(*D):.4f}, |OE|={math.hypot(*E):.4f} (R={R})")
print(f"Check acute angles: A={angle_deg(B,A,C):.1f}, B={angle_deg(A,B,C):.1f}, C={angle_deg(A,C,B):.1f}")
print(f"Check angle IEO = {angle_deg(I,E,O):.2f} deg")
print(f"Check angle IEH = {angle_deg(I,E,H):.2f} deg, angle HEO = {angle_deg(H,E,O):.2f} deg, sum = {angle_deg(I,E,H)+angle_deg(H,E,O):.2f} deg")
print(f"Check angle IHE = {angle_deg(I,H,E):.2f} deg, angle BHF = {angle_deg(B,H,F):.2f} deg")
print(f"Check angle HEO = {angle_deg(H,E,O):.2f} deg, angle OBE = {angle_deg(O,B,E):.2f} deg, angle HBF = {angle_deg(H,B,F):.2f} deg")
print(f"Check angle OEC = {angle_deg(O,E,C):.2f} deg (NOT equal to HEO!)")

# Call API (claude-sonnet-5-5)
load_dotenv()
url = os.getenv('APIVN_BASE_URL', 'https://apivn.vn/v1').rstrip('/') + '/chat/completions'
key = os.getenv('APIVN_API_KEY')
model = os.getenv('APIVN_MODEL', 'claude-sonnet-5-5')

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10 (SGK GDPT 2018). Hãy thẩm định chặt chẽ bài toán hình học sau:

ĐỀ BÀI (BAI_HINH_03):
Cho tam giác ABC có ba góc nhọn (AB < AC). Vẽ đường tròn (O) đường kính BC. Đường tròn (O) cắt các cạnh AB, AC lần lượt tại D và E (D khác B, E khác C). Gọi H là giao điểm của BE và CD.
a) Chứng minh bốn điểm A, D, H, E cùng nằm trên một đường tròn. Xác định vị trí tâm I của đường tròn đó.
b) Chứng minh AE . AC = AB . AD và tam giác ADE đồng dạng với tam giác ACB.
c) Gọi I là trung điểm của AH. Chứng minh IE là tiếp tuyến của đường tròn (O) đường kính BC.

YÊU CẦU:
1. Thẩm định chặt chẽ câu b (cả 2 ý: AE.AC = AB.AD và ΔADE ∽ ΔACB) — có lưu ý thứ tự đỉnh tương ứng nào học sinh hay sai không?
2. Thẩm định chặt chẽ câu c:
   - Kiểm tra cách phân tích góc ∠IEO = ∠IEH + ∠HEO = 90° (nhờ tia EH nằm giữa EI và EO; dùng ΔIEH cân tại I, ΔOBE cân tại O, và gọi F = AH ∩ BC => AH ⊥ BC tại F => ΔBHF vuông tại F).
   - So sánh với cách dùng góc ∠IEA + ∠CEO = 90° (hay ∠IEB + ∠OEB = 90°). Cách nào ngắn gọn, chặt chẽ và trực quan nhất cho sơ đồ phân tích đi lên?
   - Kiểm tra xem tia EH (tức tia EB) có LUÔN nằm giữa tia EI và tia EO khi tam giác ABC nhọn không?
3. Đề xuất sơ đồ phân tích đi lên (mũi tên đi từ dưới lên trên) ngắn gọn, súc tích, chuẩn xác 100% cho câu b và câu c.
4. Lời giải xuôi chuẩn mực kèm barem điểm chia nhỏ 0,25đ cho câu b và câu c.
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
