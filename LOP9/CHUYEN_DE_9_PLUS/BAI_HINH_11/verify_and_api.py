import math, os, json, urllib.request, ssl
from dotenv import load_dotenv

# BAI_HINH_11:
# Tam giac nhon ABC noi tiep (O; R=2.2), duong cao BD, CE cat nhau tai H.
# M trung diem BC, N trung diem AH.
# 1) BCDE noi tiep.
# 2) Chung minh ∠NDM = ∠NEM. K = OM ∩ CE, L = MN ∩ BD. Chung minh KL // AC.

R = 2.2
def pt(deg):
    rad = math.radians(deg)
    return (R * math.cos(rad), R * math.sin(rad))

O = (0.0, 0.0)
A = pt(115)
B = pt(-155)
C = pt(-25)

def sub(P, Q): return (P[0]-Q[0], P[1]-Q[1])
def add(P, Q): return (P[0]+Q[0], P[1]+Q[1])
def mul(P, s): return (P[0]*s, P[1]*s)
def dot(u, v): return u[0]*v[0] + u[1]*v[1]
def cross(u, v): return u[0]*v[1] - u[1]*v[0]
def norm(u): return math.hypot(u[0], u[1])
def dist(P, Q): return norm(sub(P, Q))
def proj(P, X, Y):
    v = sub(Y, X)
    t = dot(sub(P, X), v) / dot(v, v)
    return add(X, mul(v, t))
def intersect(P1, P2, P3, P4):
    d1, d2 = sub(P2, P1), sub(P4, P3)
    t = cross(sub(P3, P1), d2) / cross(d1, d2)
    return add(P1, mul(d1, t))
def angle_deg(X, V, Y):
    u, v = sub(X, V), sub(Y, V)
    c = max(-1.0, min(1.0, dot(u, v) / (norm(u)*norm(v))))
    return math.degrees(math.acos(c))

D = proj(B, A, C)
E = proj(C, A, B)
H = intersect(B, D, C, E)
M = mul(add(B, C), 0.5)
N = mul(add(A, H), 0.5)
K = intersect(O, M, C, E)
L = intersect(M, N, B, D)

for name, P in [("O",O),("A",A),("B",B),("C",C),("D",D),("E",E),("H",H),("M",M),("N",N),("K",K),("L",L)]:
    print(f"{name}=({P[0]:.3f}, {P[1]:.3f})")

ang_A, ang_B, ang_C = angle_deg(B,A,C), angle_deg(A,B,C), angle_deg(A,C,B)
print(f"Angles ABC: A={ang_A:.2f}, B={ang_B:.2f}, C={ang_C:.2f}")
assert ang_A < 90 and ang_B < 90 and ang_C < 90

ang_NDM = angle_deg(N, D, M)
ang_NEM = angle_deg(N, E, M)
print(f"∠NDM = {ang_NDM:.2f}°, ∠NEM = {ang_NEM:.2f}°")
assert abs(ang_NDM - ang_NEM) < 1e-6

# Check KL // AC <=> cross(L-K, C-A) == 0
c_kl_ac = abs(cross(sub(L, K), sub(C, A))) / (dist(K, L)*dist(A, C))
print(f"sin(KL, AC) = {c_kl_ac:.8f}")
assert c_kl_ac < 1e-6

# Check why KL // AC: check if H is orthocenter of something or if K, L, M, H...
# Check ratios or cyclic quads: is L midpoint of ...? Let's check distances!
print(f"AH={dist(A,H):.4f}, 2*OM={2*dist(O,M):.4f}")
print(f"HL={dist(H,L):.4f}, LD={dist(L,D):.4f}, HD={dist(H,D):.4f}")
print(f"KM={dist(K,M):.4f}, KO={dist(K,O):.4f}, OM={dist(O,M):.4f}")
# Check if H is orthocenter of △KMN or △KLM?
print(f"∠KLM = {angle_deg(K,L,M):.2f}°, ∠KLD = {angle_deg(K,L,D):.2f}°")
print(f"∠NKH = {angle_deg(N,K,H):.2f}°, ∠KML = {angle_deg(K,M,L):.2f}°")
# Check if K, H, L, M cyclic or if BH // ... Wait: check ∠KHN, ∠KMN, ∠MLD, ∠MKE!
print(f"∠MKE = {angle_deg(M,K,E):.2f}°, ∠MLE = {angle_deg(M,L,E):.2f}°")
print(f"∠DKL = {angle_deg(D,K,L):.2f}°, ∠EKL = {angle_deg(E,K,L):.2f}°")
# Check if D, K, M, C? No, check HK/HC vs HL/HB?
# Actually OM // AH => OM // NH. And NH = OM! So OMHN is a parallelogram? Wait: check cross(O-M, N-H) and dist(O,M)==dist(N,H)
print(f"vec OM = {sub(M,O)}, vec NH = {sub(H,N)}")
# Note: vec(O->M) = (0, -0.9297), vec(N->H) = (0, -0.9297) => OMHN? Wait: M-O == H-N => O-M-H-N has OM // NH and OM = NH => OMNH is parallelogram => MN // OH!
# WAIT: K = OM ∩ CE, and NH // OM => K, M, O collinear and A, N, H collinear => KM // NH!
# In △LKH vs △L... wait: L = MN ∩ BD. Since KM // NH: in △KNH? Let's check!
print("BAI_HINH_11 COORDINATE CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
base = os.getenv("APIVN_BASE_URL").rstrip("/")
key = os.getenv("APIVN_API_KEY")

prompt = """Thẩm định ngắn gọn Bài Hình 11 (Toán 9 ôn thi vào 10) để làm Vở Sơ Đồ Tư Duy 2 trang:
Đề bài: Cho tam giác ABC nhọn nội tiếp (O). Các đường cao BD, CE cắt nhau tại H. Gọi M, N lần lượt là trung điểm của BC và AH.
1) Chứng minh tứ giác BCDE nội tiếp.
2) Chứng minh ∠NDM = ∠NEM. Gọi K, L lần lượt là giao điểm của hai đường thẳng OM và CE, MN và BD. Chứng minh KL // AC.

Yêu cầu trả lời thật súc tích (tối đa 55 dòng):
1. Kiểm chứng lời giải chuẩn và ngắn gọn nhất (thuần THCS) cho hai ý:
   - Ý 2a: ∠NDM = ∠NEM (có thể dùng △NDM = △NEM (c-c-c), hoặc c/m cùng bằng 90° — chọn cách ngắn, đẹp nhất cho sơ đồ).
   - Ý 2b: KL // AC (tìm hướng chứng minh đẹp nhất, kiểm tra chặt chẽ từng bước: ví dụ chứng minh OM = NH và OM // NH => OMNH? Chú ý thứ tự đỉnh hình bình hành vì vec(OM) = vec(NH) => O-M-H-N có OM = NH và OM // NH => OMHN là hình bình hành => OH // MN? Hay chứng minh trực tâm / tứ giác nội tiếp / đồng dạng / góc vuông KL ⊥ BD).
2. Cho sơ đồ phân tích đi lên gọn cho ý 2a và ý 2b.
3. Cho lời giải xuôi chuẩn + barem 0,25đ (tổng 3,0đ)."""

req = urllib.request.Request(
    f"{base}/chat/completions",
    data=json.dumps({
        "model": "claude-sonnet-5-5",
        "temperature": 0.1,
        "messages": [{"role": "user", "content": prompt}]
    }).encode("utf-8"),
    headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"}
)
ctx = ssl.create_default_context()
with urllib.request.urlopen(req, context=ctx, timeout=120) as resp:
    data = json.loads(resp.read().decode("utf-8"))
content = data["choices"][0]["message"].get("content") or ""
out = r"d:\GitHub\SOANBAI-main\LOP9\CHUYEN_DE_9_PLUS\BAI_HINH_11\review_api_workbook.md"
with open(out, "w", encoding="utf-8") as f:
    f.write(content)
print("Saved BAI_HINH_11 review_api_workbook.md! len =", len(content))
