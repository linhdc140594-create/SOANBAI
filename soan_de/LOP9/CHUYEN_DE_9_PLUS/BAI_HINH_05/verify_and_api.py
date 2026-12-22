import os
import math
import requests
from dotenv import load_dotenv

# 1. Exact coordinate verification for BAI_HINH_05
# Circle (O; R=2.2), center O=(0,0)
# Diameter CD vertical: D=(0, R), C=(0, -R)
# Chord AB horizontal at y = -h (0 < h < R), H = (0, -h) midpoint of AB
R = 2.2
h = 1.25
O = (0.0, 0.0)
D = (0.0, R)
C = (0.0, -R)
H = (0.0, -h)
xA = -math.sqrt(R*R - h*h)
A = (xA, -h)
B = (-xA, -h)

# Pick M on segment AH (between A and H)
m = 0.85
M = (-m, -h)

# Line CM intersects circle x^2 + y^2 = R^2 at C and N
# Parametric: P(t) = C + t*(M - C) = (-m*t, -R + (R - h)*t)
dx, dy = -m, R - h
# (-m*t)^2 + (-R + dy*t)^2 = R^2 => (dx^2 + dy^2)*t^2 - 2*R*dy*t = 0
tN = (2 * R * dy) / (dx*dx + dy*dy)
N = (C[0] + tN*dx, C[1] + tN*dy)

# I = DN intersect AB (line y = -h)
# D + s*(N - D) has y = -h => R + s*(N[1] - R) = -h => s = (-h - R)/(N[1] - R)
sI = (-h - R) / (N[1] - R)
I = (D[0] + sI*(N[0] - D[0]), -h)

# K = CI intersect DM
def intersect(P1, P2, P3, P4):
    x1, y1 = P1; x2, y2 = P2; x3, y3 = P3; x4, y4 = P4
    den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
    px = ((x1*y2-y1*x2)*(x3-x4) - (x1-x2)*(x3*y4-y3*x4)) / den
    py = ((x1*y2-y1*x2)*(y3-y4) - (y1-y2)*(x3*y4-y3*x4)) / den
    return (px, py)

K = intersect(C, I, D, M)

def dist(P, Q): return math.hypot(P[0]-Q[0], P[1]-Q[1])
def angle_deg(P, V, Q):
    u = (P[0]-V[0], P[1]-V[1])
    w = (Q[0]-V[0], Q[1]-V[1])
    c = (u[0]*w[0] + u[1]*w[1]) / (math.hypot(*u)*math.hypot(*w))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))

print(f"O={O}, D={D}, C={C}, H={H}")
print(f"A=({A[0]:.3f}, {A[1]:.3f}), B=({B[0]:.3f}, {B[1]:.3f})")
print(f"M=({M[0]:.3f}, {M[1]:.3f})")
print(f"N=({N[0]:.3f}, {N[1]:.3f}) [|ON|={dist(O,N):.4f} vs R={R}]")
print(f"I=({I[0]:.3f}, {I[1]:.3f}) [check xI < xA: {I[0] < A[0]}]")
print(f"K=({K[0]:.3f}, {K[1]:.3f})")

# Check angles of triangle CDI (acute?)
print(f"Angles of CDI: C={angle_deg(D,C,I):.2f}, D={angle_deg(C,D,I):.2f}, I={angle_deg(C,I,D):.2f}")
# Check right angles at H, N, K
print(f"Right angles: DHI={angle_deg(D,H,I):.2f}, DNC={angle_deg(D,N,C):.2f}, DKI={angle_deg(D,K,I):.2f}")
# Check Part b: CM * CN == CK * CI
print(f"Part b: CM*CN = {dist(C,M)*dist(C,N):.6f}, CK*CI = {dist(C,K)*dist(C,I):.6f}")
assert abs(dist(C,M)*dist(C,N) - dist(C,K)*dist(C,I)) < 1e-9

# Check Part c: M is incenter of HKN
# Check cyclic quads: DNMH (diam DM), CKMH (diam CM), INMK (diam IM)
def check_circle_diam(P, Q, U, V, name):
    mid = ((P[0]+Q[0])/2, (P[1]+Q[1])/2)
    r = dist(P, Q)/2
    print(f"  Quad {name} (diam): |mid-U|={dist(mid,U):.4f}, |mid-V|={dist(mid,V):.4f} vs r={r:.4f}")
    assert abs(dist(mid,U) - r) < 1e-6 and abs(dist(mid,V) - r) < 1e-6

print("--- Cyclic quadrilaterals for Part c ---")
check_circle_diam(D, M, N, H, "DNMH")
check_circle_diam(C, M, K, H, "CKMH")
check_circle_diam(I, M, N, K, "INMK")

print("--- Angle equalities for Part c ---")
print(f"At H: MHN={angle_deg(M,H,N):.2f}, MHK={angle_deg(M,H,K):.2f}, MDN={angle_deg(M,D,N):.2f}, MCK={angle_deg(M,C,K):.2f}")
print(f"At K: MKH={angle_deg(M,K,H):.2f}, MKN={angle_deg(M,K,N):.2f}, MCH={angle_deg(M,C,H):.2f}, MIN={angle_deg(M,I,N):.2f}")
print(f"At N: MNH={angle_deg(M,N,H):.2f}, MNK={angle_deg(M,N,K):.2f}")
assert abs(angle_deg(M,H,N) - angle_deg(M,H,K)) < 1e-6
assert abs(angle_deg(M,K,H) - angle_deg(M,K,N)) < 1e-6
assert abs(angle_deg(M,N,H) - angle_deg(M,N,K)) < 1e-6
print("ALL COORDINATE CHECKS PASSED 100%!")

# 2. Call APIVN (claude-sonnet-5-5) for rigorous verification & upward analysis tree
load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10 (SGK GDPT 2018). Hãy thẩm định chặt chẽ bài toán hình học sau (chú ý thứ tự đỉnh tứ giác nội tiếp và tính chặt chẽ tuyệt đối):

ĐỀ BÀI (BAI_HINH_05):
Cho đường tròn (O) và dây cung AB không đi qua tâm. Gọi H là trung điểm của AB, đường thẳng HO cắt đường tròn (O) tại hai điểm C và D (C thuộc cung nhỏ AB). Lấy điểm M thuộc đoạn AH (M khác A và H), tia CM cắt đường tròn (O) tại điểm thứ hai là N.
a) Chứng minh bốn điểm D, N, M, H cùng thuộc một đường tròn.
b) Gọi I là giao điểm của hai đường thẳng DN và AB, K là giao điểm của hai đường thẳng CI và DM. Chứng minh CM · CN = CK · CI.
c) Chứng minh điểm M là tâm của đường tròn nội tiếp tam giác HKN.

YÊU CẦU THẨM ĐỊNH:
1. Kiểm tra chặt chẽ câu b:
   - Chứng minh M là trực tâm tam giác CDI (vì IH ⊥ CD tại H và CN ⊥ DI tại N cắt nhau tại M) => DM ⊥ CI tại K => ∠CKM = 90°.
   - Xét ΔCMK ~ ΔCIN (g-g: ∠CKM = ∠CNI = 90° và ∠ICN chung) => CM·CN = CK·CI.
   - Kiểm tra xem ΔCDI có luôn là tam giác nhọn (khi M thuộc đoạn AH) để H, N, K nằm trên 3 cạnh và M nằm trong ΔCDI không?
2. Kiểm tra chặt chẽ câu c (lưu ý sửa triệt để lỗi tứ giác suy biến HKMI):
   - Chứng minh HM là phân giác trong của ∠KHN:
     + Tứ giác DNMH nội tiếp (câu a) => ∠MHN = ∠MDN (cùng chắn cung MN).
     + Tứ giác CKMH nội tiếp (∠CKM = ∠CHM = 90°) => ∠MHK = ∠MCK (cùng chắn cung MK).
     + Mà ∠MDN = ∠MCK (cùng phụ với ∠CID trong hai tam giác vuông ΔDKI và ΔCNI).
     + Suy ra ∠MHN = ∠MHK => HM là phân giác trong của ∠KHN (vì N, K nằm về hai phía đường thẳng HI).
   - Chứng minh KM là phân giác trong của ∠HKN:
     + Tứ giác CKMH nội tiếp => ∠MKH = ∠MCH (cùng chắn cung MH).
     + Tứ giác INMK nội tiếp (∠INM = ∠IKM = 90°) => ∠MKN = ∠MIN (cùng chắn cung MN).
     + Mà ∠MCH = ∠MIN (cùng phụ với ∠CDI trong hai tam giác vuông ΔCND và ΔIHD).
     + Suy ra ∠MKH = ∠MKN => KM là phân giác trong của ∠HKN (vì H, N nằm về hai phía đường thẳng DK).
   - Suy ra M là giao điểm hai đường phân giác trong của ΔHKN => M là tâm đường tròn nội tiếp ΔHKN.
3. Trình bày ngắn gọn sơ đồ phân tích đi lên (từ dưới lên trên) cho câu b và câu c, cùng lời giải xuôi chuẩn mực + barem 0,25đ."""

res = requests.post(url, headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={"model": model, "temperature": 0.1, "messages": [{"role": "user", "content": prompt}]}, timeout=120)
res.raise_for_status()
ans = res.json()["choices"][0]["message"]["content"]
out_path = os.path.join(os.path.dirname(__file__), "review_api_workbook.md")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ans)
print("Saved API review to review_api_workbook.md! Length:", len(ans))
