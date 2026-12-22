import os, math, requests
from dotenv import load_dotenv

# BAI_HINH_08 exact coordinates
# Circle (O; R=2.0), B=(-2,0), C=(2,0), O=(0,0)
# Acute triangle ABC with AB < AC: A=(-0.55, 3.0)
R = 2.0
O = (0.0, 0.0)
B = (-R, 0.0)
C = (R, 0.0)
A = (-0.55, 3.0)

def foot(P, U, V):
    ux, uy = V[0]-U[0], V[1]-U[1]
    t = ((P[0]-U[0])*ux + (P[1]-U[1])*uy) / (ux*ux + uy*uy)
    return (U[0] + t*ux, U[1] + t*uy)

def dist(P, Q): return math.hypot(P[0]-Q[0], P[1]-Q[1])

E = foot(C, A, B)  # E on AB, CE perp AB
D = foot(B, A, C)  # D on AC, BD perp AC
I = (A[0], 0.0)    # AI perp BC
tH = (A[0] - B[0]) / (D[0] - B[0])
H = (A[0], B[1] + tH*(D[1] - B[1]))

# Tangents AM, AN from A to (O; R)
dOA = dist(O, A)
theta_A = math.atan2(A[1], A[0])
alpha = math.acos(R / dOA)
M = (R*math.cos(theta_A + alpha), R*math.sin(theta_A + alpha))  # left tangent point
N = (R*math.cos(theta_A - alpha), R*math.sin(theta_A - alpha))  # right tangent point
K = foot(M, A, O)

print(f"A={A}, B={B}, C={C}, O={O}, I={I}")
print(f"E=({E[0]:.3f},{E[1]:.3f}), D=({D[0]:.3f},{D[1]:.3f}), H=({H[0]:.3f},{H[1]:.3f})")
print(f"M=({M[0]:.3f},{M[1]:.3f}), N=({N[0]:.3f},{N[1]:.3f}), K=({K[0]:.3f},{K[1]:.3f})")

# Part b checks
ab_be = dist(A,B)*dist(B,E)
bi_bc = dist(B,I)*dist(B,C)
ac_cd = dist(A,C)*dist(C,D)
bc2 = dist(B,C)**2
print(f"Part b: AB*BE={ab_be:.4f} vs BI*BC={bi_bc:.4f}; sum={ab_be+ac_cd:.4f} vs BC^2={bc2:.4f}")
assert abs(ab_be - bi_bc) < 1e-6 and abs(ab_be + ac_cd - bc2) < 1e-6

# Part c checks: M, H, N collinear via AK*AO = AH*AI = AE*AB = AM^2
cross = (H[0]-M[0])*(N[1]-M[1]) - (H[1]-M[1])*(N[0]-M[0])
am2 = dist(A,M)**2
ak_ao = dist(A,K)*dist(A,O)
ae_ab = dist(A,E)*dist(A,B)
ah_ai = dist(A,H)*dist(A,I)
print(f"Part c: cross(M,H,N)={cross:.8f}; AM^2={am2:.4f}, AK*AO={ak_ao:.4f}, AE*AB={ae_ab:.4f}, AH*AI={ah_ai:.4f}")
assert abs(cross) < 1e-6 and abs(am2 - ak_ao) < 1e-6 and abs(am2 - ae_ab) < 1e-6 and abs(am2 - ah_ai) < 1e-6
print("BAI_HINH_08 COORDINATE CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10. Hãy thẩm định thật chặt chẽ và ngắn gọn BAI_HINH_08:
Cho tam giác ABC nhọn (AB < AC). Đường tròn (O) đường kính BC cắt AB, AC lần lượt tại E và D; BD cắt CE tại H, AH cắt BC tại I. Từ A kẻ tiếp tuyến AM, AN của đường tròn (O) (M, N là tiếp điểm).
a) Chứng minh tứ giác AEHD nội tiếp.
b) Chứng minh AB·BE = BI·BC, từ đó suy ra AB·BE + AC·CD = BC².
c) Chứng minh ba điểm M, H, N thẳng hàng.

Yêu cầu:
1. Kiểm tra chặt chẽ ý b: ΔBIA ~ ΔBEC (g-g) => AB·BE = BI·BC; tương tự ΔCIA ~ ΔCDB => AC·CD = CI·BC; cộng lại (vì I nằm giữa B, C do ΔABC nhọn) => AB·BE + AC·CD = BC².
2. Kiểm tra chặt chẽ ý c (chứng minh M, H, N thẳng hàng):
   - Gọi K = MN ∩ AO => AO ⊥ MN tại K. Trong ΔAMO vuông tại M, đường cao MK => AM² = AK·AO.
   - Chứng minh ΔAME ~ ΔABM (g-g: ∠MAE chung, ∠AME = ∠ABM cùng chắn cung ME) => AM² = AE·AB.
   - Chứng minh ΔAEH ~ ΔAIB (g-g: ∠AEH = ∠AIB = 90°, ∠EAH chung) => AE·AB = AH·AI.
   - Suy ra AK·AO = AH·AI => ΔAKH ~ ΔAIO (c-g-c, ∠IAO chung) => ∠AKH = ∠AIO = 90° => KH ⊥ AO tại K.
   - Qua K có MN ⊥ AO và KH ⊥ AO => H ∈ MN => M, H, N thẳng hàng!
   - Lưu ý kiểm tra trường hợp đặc biệt nếu A, I, O thẳng hàng (ΔABC cân tại A, nên đề ghi thêm AB < AC thì A, I, O không thẳng hàng; nếu cân thì hiển nhiên đối xứng).
3. Đề xuất sơ đồ phân tích đi lên ngắn gọn cho b) và c), kèm lời giải xuôi chuẩn mực + barem 0,25đ."""

res = requests.post(url, headers={"Authorization": f"Bearer {key}"},
                    json={"model": model, "temperature": 0.1, "messages": [{"role": "user", "content": prompt}]}, timeout=120)
res.raise_for_status()
ans = res.json()["choices"][0]["message"]["content"]
with open(os.path.join(os.path.dirname(__file__), "review_api_workbook.md"), "w", encoding="utf-8") as f:
    f.write(ans)
print("Saved BAI_HINH_08 review_api_workbook.md! len =", len(ans))
