import math, os, json, urllib.request, ssl
from dotenv import load_dotenv

# BAI_HINH_13:
# Nua duong tron (O; R=2.2) duong kinh AB=2R. Tiep tuyen Ax, By cung phia nua duong tron.
# I trung diem AO. P in Ax, Q in By sao cho ∠PIQ = 90°. H hinh chieu I len PQ.
# 1) APHI noi tiep.
# 2) M = AH ∩ PI, N = BH ∩ IQ. Chung minh MN // AB.

R = 2.2
O = (0.0, 0.0)
A = (-R, 0.0)
B = (R, 0.0)
I = (-R/2.0, 0.0)
# AP * BQ = AI * BI = (R/2)*(3R/2) = 3R^2/4
yP = 2.6
yQ = (3.0 * R * R) / (4.0 * yP)
P = (-R, yP)
Q = (R, yQ)

def sub(X, Y): return (X[0]-Y[0], X[1]-Y[1])
def add(X, Y): return (X[0]+Y[0], X[1]+Y[1])
def mul(X, s): return (X[0]*s, X[1]*s)
def dot(u, v): return u[0]*v[0] + u[1]*v[1]
def cross(u, v): return u[0]*v[1] - u[1]*v[0]
def norm(u): return math.hypot(u[0], u[1])
def proj(Pt, X, Y):
    v = sub(Y, X)
    t = dot(sub(Pt, X), v) / dot(v, v)
    return add(X, mul(v, t))
def intersect(P1, P2, P3, P4):
    d1, d2 = sub(P2, P1), sub(P4, P3)
    t = cross(sub(P3, P1), d2) / cross(d1, d2)
    return add(P1, mul(d1, t))
def angle_deg(X, V, Y):
    u, v = sub(X, V), sub(Y, V)
    c = max(-1.0, min(1.0, dot(u, v) / (norm(u)*norm(v))))
    return math.degrees(math.acos(c))

H = proj(I, P, Q)
M = intersect(A, H, P, I)
N = intersect(B, H, I, Q)

for name, Pt in [("O",O),("A",A),("B",B),("I",I),("P",P),("Q",Q),("H",H),("M",M),("N",N)]:
    print(f"{name}=({Pt[0]:.3f}, {Pt[1]:.3f})")

print(f"∠PIQ = {angle_deg(P,I,Q):.2f}°, ∠AHB = {angle_deg(A,H,B):.2f}°, |OH|={norm(H):.4f} vs R={R}")
print(f"yM = {M[1]:.6f}, yN = {N[1]:.6f} (MN // AB!)")
print(f"∠IMN = {angle_deg(I,M,N):.2f}°, ∠IHN = {angle_deg(I,H,N):.2f}°, ∠IQB = {angle_deg(I,Q,B):.2f}°, ∠AIM = {angle_deg(A,I,M):.2f}°")
assert abs(angle_deg(P,I,Q) - 90.0) < 1e-6
assert abs(angle_deg(A,H,B) - 90.0) < 1e-6
assert abs(norm(H) - R) < 1e-6
assert abs(M[1] - N[1]) < 1e-6
print("BAI_HINH_13 COORDINATE CHECKS PASSED 100%! (H lies on (O) AND ∠AHB=90° AND MN // AB!)")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
base = os.getenv("APIVN_BASE_URL").rstrip("/")
key = os.getenv("APIVN_API_KEY")

prompt = """Thẩm định ngắn gọn Bài Hình 13 (Toán 9 ôn thi vào 10) để làm Vở Sơ Đồ Tư Duy 2 trang:
Đề bài: Cho nửa đường tròn tâm O đường kính AB = 2R. Trên nửa mặt phẳng bờ AB cùng phía nửa đường tròn vẽ hai tia tiếp tuyến Ax, By. Gọi I là trung điểm AO. Lấy P ∈ Ax, Q ∈ By sao cho ∠PIQ = 90°. Gọi H là hình chiếu vuông góc của I lên PQ.
1) Chứng minh tứ giác APHI nội tiếp.
2) Gọi M = AH ∩ PI, N = BH ∩ IQ. Chứng minh MN // AB.

Hướng chia 2 trang cực đẹp (đã kiểm tọa độ 100%):
- Trang 1 (bước đệm): Chứng minh ∠AHB = 90° (từ đó IMHN nội tiếp đường tròn đường kính MN). Cụ thể: APHI nội tiếp => ∠AHI = ∠API; BQHI nội tiếp => ∠BHI = ∠BQI. Lại có ∠API + ∠BQI = ∠API + ∠AIP = 90° (vì △PAI ~ △IBQ hoặc ∠PIQ = 90° => ∠AIP + ∠BIQ = 90° => ∠BQI = ∠AIP). Suy ra ∠AHB = ∠AHI + ∠BHI = 90° (và H thuộc nửa đường tròn (O)).
- Trang 2 (đích): Chứng minh MN // AB. Vì ∠MIN = 90° và ∠MHN = ∠AHB = 90° => IMHN nội tiếp (đường kính MN) => ∠IMN = ∠IHN (cùng chắn cung IN). Mà ∠IHN = ∠IHB = ∠IQB (tứ giác BQHI nội tiếp) và ∠IQB = ∠AIP = ∠AIM (cùng phụ ∠BIQ). Suy ra ∠IMN = ∠AIM (so le trong) => MN // AB!

Yêu cầu trả lời súc tích (tối đa 55 dòng):
1. Thẩm định độ chặt chẽ của toàn bộ chuỗi lập luận trên (kiểm tra vị trí điểm M, N nằm trong đoạn PI, IQ và tia HI nằm giữa HA, HB; vị trí góc so le trong).
2. Sơ đồ phân tích đi lên gọn cho Trang 1 (chứng minh ∠AHB = 90° & IMHN nội tiếp) và Trang 2 (chứng minh MN // AB).
3. Lời giải xuôi chuẩn + barem 0,25đ (tổng 3,0đ)."""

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
out = r"d:\GitHub\SOANBAI-main\LOP9\CHUYEN_DE_9_PLUS\BAI_HINH_13\review_api_workbook.md"
with open(out, "w", encoding="utf-8") as f:
    f.write(content)
print("Saved BAI_HINH_13 review_api_workbook.md! len =", len(content))
