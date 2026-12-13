import math, os, json, urllib.request, ssl
from dotenv import load_dotenv

# BAI_HINH_12:
# Tam giac nhon ABC noi tiep (O; R=2.2), duong cao AD, BF, CE cat nhau tai H.
# a) BEHD noi tiep.
# b) AD cat (O) tai K (K != A); KE cat (O) tai I (I != K); OM ⊥ BC tai M;
#    P la tam duong tron ngoai tiep △AEF; N = CI ∩ EF.
#    Chung minh: CE^2 = CN · CI va ba diem M, N, P thang hang.

R = 2.2
def pt(deg):
    rad = math.radians(deg)
    return (R * math.cos(rad), R * math.sin(rad))

O = (0.0, 0.0)
A = pt(112)
B = pt(-158)
C = pt(-22)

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
def line_circle_other(P, Q, r):
    # P is on circle (O, r), find second intersection of line PQ with circle
    d = sub(Q, P)
    # |P + t d|^2 = r^2 => 2 t (P.d) + t^2 |d|^2 = 0 => t = -2 (P.d) / |d|^2
    t = -2.0 * dot(P, d) / dot(d, d)
    return add(P, mul(d, t))

D = proj(A, B, C)
E = proj(C, A, B)
F = proj(B, A, C)
H = intersect(B, F, C, E)
K = line_circle_other(A, D, R)
I = line_circle_other(K, E, R)
M = proj(O, B, C)
P = mul(add(A, H), 0.5) # tam duong tron ngoai tiep △AEF (cung la (AEHF) duong kinh AH)
N = intersect(C, I, E, F)

for name, Pt in [("O",O),("A",A),("B",B),("C",C),("D",D),("E",E),("F",F),("H",H),("K",K),("I",I),("M",M),("P",P),("N",N)]:
    print(f"{name}=({Pt[0]:.3f}, {Pt[1]:.3f})")

# Check b1: CE^2 == CN * CI
ce2 = dist(C, E)**2
cn_ci = dist(C, N) * dist(C, I)
print(f"CE^2 = {ce2:.6f}, CN*CI = {cn_ci:.6f}")
assert abs(ce2 - cn_ci) < 1e-6

# Check b2: M, N, P collinear AND is N midpoint of EF?
col = abs(cross(sub(N, M), sub(P, M)))
print(f"cross(M,N,P) = {col:.8f}")
print(f"NE = {dist(N,E):.6f}, NF = {dist(N,F):.6f}")
assert col < 1e-6
assert abs(dist(N,E) - dist(N,F)) < 1e-6
print("BAI_HINH_12 COORDINATE CHECKS PASSED 100%! (N IS exact midpoint of EF!)")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
base = os.getenv("APIVN_BASE_URL").rstrip("/")
key = os.getenv("APIVN_API_KEY")

prompt = """Thẩm định ngắn gọn Bài Hình 12 (Toán 9 ôn thi vào 10) để làm Vở Sơ Đồ Tư Duy 2 trang:
Đề bài: Cho tam giác ABC có ba góc nhọn nội tiếp đường tròn (O;R). Các đường cao AD, BF, CE của tam giác ABC cắt nhau tại H.
a) Chứng minh tứ giác BEHD nội tiếp.
b) Kéo dài AD cắt (O) tại K (K ≠ A). Kéo dài KE cắt (O) tại I (I ≠ K). Kẻ OM ⊥ BC tại M. Gọi P là tâm đường tròn ngoại tiếp △AEF. Gọi N là giao điểm của CI và EF. Chứng minh CE² = CN·CI và ba điểm M, N, P thẳng hàng.

Kiểm chứng tọa độ: CE² = CN·CI đúng 100%, và N chính là trung điểm của đoạn EF, trong khi MP là đường trung trực của EF (vì ME = MF = BC/2 và PE = PF).
Yêu cầu trả lời súc tích (tối đa 55 dòng):
1. Thẩm định cách chứng minh ngắn và chặt nhất cho b1 (CE² = CN·CI) và b2 (chứng minh N là trung điểm EF — ví dụ kẻ thêm EG ⊥ AC hoặc cách chứng minh trực tiếp dùng đường tròn / đối xứng / tam giác đồng dạng; chọn cách đẹp và gọn nhất cho học sinh 9+).
2. Sơ đồ phân tích đi lên thật gọn cho ý b1 và ý b2.
3. Lời giải xuôi chuẩn + barem 0,25đ (tổng 3,5đ)."""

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
out = r"d:\GitHub\SOANBAI-main\LOP9\CHUYEN_DE_9_PLUS\BAI_HINH_12\review_api_workbook.md"
with open(out, "w", encoding="utf-8") as f:
    f.write(content)
print("Saved BAI_HINH_12 review_api_workbook.md! len =", len(content))
