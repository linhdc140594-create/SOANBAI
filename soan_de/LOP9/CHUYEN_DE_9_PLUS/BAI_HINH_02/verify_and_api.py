import os
import math
import requests
from dotenv import load_dotenv

# Coordinate verification for BAI_HINH_02
# Circle (O; R=1.6), chord BC horizontal below O
R = 1.6
y_bc = -0.65
x_b = -math.sqrt(R*R - y_bc*y_bc)
x_c = math.sqrt(R*R - y_bc*y_bc)
O = (0.0, 0.0)
B = (x_b, y_bc)
C = (x_c, y_bc)
I = (0.0, y_bc)
# A on major arc, slightly left of top so diagram is asymmetric & clear (angle 115 deg)
ang_A = math.radians(115)
A = (R*math.cos(ang_A), R*math.sin(ang_A))
M = (-A[0], -A[1])
# Orthocenter H = A + B + C (since circumcenter O = (0,0)!)
H = (A[0]+B[0]+C[0], A[1]+B[1]+C[1])
D = (A[0], y_bc)
# Foot E of B on AC:
def foot(P, U, V):
    ux, uy = V[0]-U[0], V[1]-U[1]
    t = ((P[0]-U[0])*ux + (P[1]-U[1])*uy) / (ux*ux + uy*uy)
    return (U[0] + t*ux, U[1] + t*uy)
E = foot(B, A, C)
# Verify I is midpoint of HM
mid_HM = ((H[0]+M[0])/2, (H[1]+M[1])/2)
# Verify DH * DA == DB * DC
DH = abs(H[1] - D[1])
DA = abs(A[1] - D[1])
DB = abs(D[0] - B[0])
DC = abs(C[0] - D[0])
print(f"O={O}, A=({A[0]:.3f},{A[1]:.3f}), B=({B[0]:.3f},{B[1]:.3f}), C=({C[0]:.3f},{C[1]:.3f})")
print(f"H=({H[0]:.3f},{H[1]:.3f}), D=({D[0]:.3f},{D[1]:.3f}), E=({E[0]:.3f},{E[1]:.3f}), M=({M[0]:.3f},{M[1]:.3f}), I=({I[0]:.3f},{I[1]:.3f})")
print(f"Midpoint HM = ({mid_HM[0]:.4f}, {mid_HM[1]:.4f}) vs I = ({I[0]:.4f}, {I[1]:.4f})")
print(f"DH*DA = {DH*DA:.6f}, DB*DC = {DB*DC:.6f}, BC^2/4 = {((C[0]-B[0])**2)/4:.6f}")

# Call API (claude-sonnet-5-5)
load_dotenv()
url = os.getenv('APIVN_BASE_URL', 'https://apivn.vn/v1').rstrip('/') + '/chat/completions'
key = os.getenv('APIVN_API_KEY')
model = os.getenv('APIVN_MODEL', 'claude-sonnet-5-5')

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10 (chương trình GDPT 2018). Hãy thẩm định chặt chẽ bài toán hình học + cực trị sau:

ĐỀ BÀI (BAI_HINH_02):
Cho đường tròn (O), bán kính R (R > 0) và dây cung BC cố định. Một điểm A chuyển động trên cung lớn BC sao cho tam giác ABC có ba góc nhọn. Kẻ các đường cao AD, BE của tam giác ABC cắt nhau tại H.
a) Chứng minh rằng tứ giác DHEC nội tiếp một đường tròn.
b) Kẻ đường kính AM của đường tròn (O) và OI vuông góc với BC tại I. Chứng minh rằng I là trung điểm của HM.
c) Khi BC cố định, xác định vị trí của A trên đường tròn (O) để tích DH . DA đạt giá trị lớn nhất.

YÊU CẦU:
1. Thẩm định câu b: Kiểm tra chặt chẽ điều kiện để suy ra BHCM là hình bình hành (có cần lưu ý trường hợp đặc biệt không? Vì tam giác ABC nhọn nên B, C, H, M có thẳng hàng không?). Lưu ý chứng minh OI ⊥ BC => I là trung điểm BC theo chương trình Toán 9 GDPT 2018 (dùng tam giác OBC cân tại O có đường cao OI đồng thời là trung tuyến, không trích dẫn định lý cũ).
2. Thẩm định câu c (Cực trị):
   - So sánh cách chứng minh trực tiếp ΔDBH ∽ ΔDAC (g-g) => DH . DA = DB . DC với cách kéo dài AD cắt (O) tại K. Cách trực tiếp có hoàn toàn chặt chẽ và ngắn gọn hơn không?
   - Chứng minh bất đẳng thức DB . DC <= BC^2 / 4 không cần gọi tên "Cauchy" (dùng hằng đẳng thức (DB - DC)^2 >= 0 => 4 DB . DC <= (DB + DC)^2 = BC^2, cực kỳ chuẩn SGK GDPT 2018!).
   - Kiểm chứng chặt chẽ điều kiện dấu "=" xảy ra: DB = DC <=> D trùng I <=> AI ⊥ BC <=> AB = AC <=> A là điểm chính giữa cung lớn BC (và kiểm tra tại vị trí này tam giác ABC có thỏa mãn điều kiện 3 góc nhọn không!).
3. Đề xuất sơ đồ phân tích đi lên (mũi tên đi từ dưới lên trên) ngắn gọn, súc tích, chuẩn xác từng ký hiệu cho câu b và câu c.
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
