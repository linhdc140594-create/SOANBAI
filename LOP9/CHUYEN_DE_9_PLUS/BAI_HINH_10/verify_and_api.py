import os, math, requests
from dotenv import load_dotenv

# BAI_HINH_10 exact coordinates
# Circle (O; R=1.6), O=(0,0)
# Place M on negative x-axis at (-3.0, 0) for ultra-clean symmetry!
# Line d through M cuts (O) at A, B (slope chosen so H is midpoint of AB in upper half)
R = 1.6
O = (0.0, 0.0)
M = (-3.0, 0.0)
dOM = 3.0
alpha = math.acos(R / dOM)
# Tangents MC (upper) and MD (lower)
C = (-R*math.cos(alpha), R*math.sin(alpha))
D = (-R*math.cos(alpha), -R*math.sin(alpha))
K = (-R*R / dOM, 0.0)
# Line through O perp OM is y-axis (x=0), cuts ray MC at P and ray MD at Q
# Line MC: y - 0 = (C[1] - 0)/(C[0] - M[0]) * (x - M[0])
slope_MC = C[1] / (C[0] - M[0])
P = (0.0, slope_MC * (0.0 - M[0]))
Q = (0.0, -P[1])

# Secant d through M=(-3,0) with slope 0.28: y = 0.28*(x + 3)
sl = 0.28
# Intersect with x^2 + y^2 = R^2: (1+sl^2)x^2 + 6*sl^2*x + 9*sl^2 - R^2 = 0
qa = 1 + sl*sl
qb = 6*sl*sl
qc = 9*sl*sl - R*R
disc = math.sqrt(qb*qb - 4*qa*qc)
x1 = (-qb - disc)/(2*qa)  # closer to M -> A (so M is on opposite ray of BA!)
x2 = (-qb + disc)/(2*qa)  # farther from M -> B
A = (x1, sl*(x1 + 3))
B = (x2, sl*(x2 + 3))
H = ((A[0]+B[0])/2, (A[1]+B[1])/2)

def dist(U, V): return math.hypot(U[0]-V[0], U[1]-V[1])

print(f"O={O}, M={M}, K=({K[0]:.3f},{K[1]:.3f})")
print(f"C=({C[0]:.3f},{C[1]:.3f}), D=({D[0]:.3f},{D[1]:.3f})")
print(f"P=({P[0]:.3f},{P[1]:.3f}), Q=({Q[0]:.3f},{Q[1]:.3f})")
print(f"A=({A[0]:.3f},{A[1]:.3f}), B=({B[0]:.3f},{B[1]:.3f}), H=({H[0]:.3f},{H[1]:.3f})")

# Checks
assert abs(dist(O,K)*dist(O,M) - R*R) < 1e-6
assert abs(dist(M,C)*dist(C,P) - R*R) < 1e-6
area_MPQ = 0.5 * dist(P, Q) * dist(O, M)
assert abs(area_MPQ - R * dist(M, P)) < 1e-6
print(f"Check b1: OK*OM = {dist(O,K)*dist(O,M):.4f} == R^2 = {R*R:.4f}")
print(f"Check b2: S(MPQ) = {area_MPQ:.4f} >= 2R^2 = {2*R*R:.4f} (at OM=3.0)")

# Check minimum over OM > R
min_s = min((R * (math.sqrt(om*om - R*R) + R*R/math.sqrt(om*om - R*R)), om) for om in [R*1.05 + 0.01*k for k in range(400)])
print(f"Numerical min S(MPQ) = {min_s[0]:.4f} at OM = {min_s[1]:.4f} vs R*sqrt(2) = {R*math.sqrt(2):.4f}, 2R^2 = {2*R*R:.4f}")
assert abs(min_s[0] - 2*R*R) < 1e-3 and abs(min_s[1] - R*math.sqrt(2)) < 0.02
print("BAI_HINH_10 COORDINATE & EXTREMUM CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10 (SGK GDPT 2018). Hãy thẩm định thật chặt chẽ và ngắn gọn BAI_HINH_10 (cả phần hình học và phần cực trị diện tích):
Cho đường tròn (O; R) và đường thẳng d không đi qua O cắt (O) tại A, B. Trên tia đối của tia BA lấy điểm M; qua M kẻ hai tiếp tuyến MC, MD với (O) (C, D là tiếp điểm). Gọi H là trung điểm của AB.
a) Chứng minh tứ giác OMCH nội tiếp.
b) OM cắt CD tại K. Đường thẳng qua O vuông góc với OM, cắt tia MC và MD lần lượt tại P và Q. Chứng minh OK · OM = R² và tính độ dài OM theo R sao cho diện tích tam giác MPQ nhỏ nhất.

Yêu cầu:
1. Kiểm tra chặt chẽ ý b1: MC = MD, OC = OD = R => OM là đường trung trực CD => OM ⊥ CD tại K. Xét ΔOKC ~ ΔOCM (g-g: ∠OKC = ∠OCM = 90°, ∠COM chung) => OK · OM = OC² = R².
2. Kiểm tra chặt chẽ ý b2 (cực trị diện tích S_MPQ nhỏ nhất):
   - Vì MO là phân giác ∠PMQ và MO ⊥ PQ tại O => ΔMPQ cân tại M, O là trung điểm PQ => S_MPQ = 2·S_MOP = 2·(1/2·OC·MP) = R·MP.
   - ΔMOP vuông tại O, OC ⊥ MP => ΔMCO ~ ΔOCP (g-g) => MC·CP = OC² = R² (không cần dùng công thức hệ thức lượng cũ mà chứng minh qua tam giác đồng dạng chuẩn GDPT 2018!).
   - Áp dụng BĐT AM-GM (hoặc (MC - CP)² >= 0): MP = MC + CP >= 2√(MC·CP) = 2R => S_MPQ = R·MP >= 2R².
   - Dấu "=" xảy ra <=> MC = CP = R <=> ΔMCO vuông cân tại C => OM = √(OC² + MC²) = R√2 (thỏa mãn OM > R, tồn tại duy nhất điểm M trên tia đối tia BA cách O một khoảng R√2 vì OH < R < R√2).
3. Đề xuất sơ đồ phân tích đi lên ngắn gọn cho b1) và b2), kèm lời giải xuôi chuẩn mực + barem 0,25đ."""

res = requests.post(url, headers={"Authorization": f"Bearer {key}"},
                    json={"model": model, "temperature": 0.1, "messages": [{"role": "user", "content": prompt}]}, timeout=120)
res.raise_for_status()
ans = res.json()["choices"][0]["message"]["content"]
with open(os.path.join(os.path.dirname(__file__), "review_api_workbook.md"), "w", encoding="utf-8") as f:
    f.write(ans)
print("Saved BAI_HINH_10 review_api_workbook.md! len =", len(ans))
