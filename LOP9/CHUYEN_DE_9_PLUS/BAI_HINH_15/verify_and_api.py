import math, os, json, urllib.request, ssl
from dotenv import load_dotenv

# BAI_HINH_15:
# Tam giac PQR nhon, duong tron (O) duong kinh QR cat PQ, PR tai D, E.
# H = QE ∩ DR.
# 1) Tinh ∠QDR va ∠QER.
# 2a) I trung diem PH. Chung minh ID la tiep tuyen cua (O).
# 2b) M trung diem HR. Chung minh IM ⊥ OM.

R = 2.0
O = (0.0, 0.0)
Q = (-R, 0.0)
Rc = (R, 0.0) # dinh R
P = (-0.55, 2.85)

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

D = proj(Rc, P, Q)
E = proj(Q, P, Rc)
H = intersect(Q, E, D, Rc)
F = proj(P, Q, Rc) # chan duong cao tu P
I = mul(add(P, H), 0.5)
M = mul(add(H, Rc), 0.5)

for name, Pt in [("O",O),("Q",Q),("R",Rc),("P",P),("D",D),("E",E),("H",H),("F",F),("I",I),("M",M)]:
    print(f"{name}=({Pt[0]:.3f}, {Pt[1]:.3f})")

ang_IDO = angle_deg(I, D, O)
ang_IMO = angle_deg(I, M, O)
print(f"∠IDO = {ang_IDO:.2f}°, ∠IMO = {ang_IMO:.2f}°")
assert abs(ang_IDO - 90.0) < 1e-6
assert abs(ang_IMO - 90.0) < 1e-6
print("BAI_HINH_15 COORDINATE CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
base = os.getenv("APIVN_BASE_URL").rstrip("/")
key = os.getenv("APIVN_API_KEY")

prompt = """Thẩm định ngắn gọn Bài Hình 15 (Toán 9 ôn thi vào 10) để làm Vở Sơ Đồ Tư Duy 2 trang:
Đề bài: Cho tam giác PQR nhọn, đường tròn tâm O đường kính QR cắt PQ, PR lần lượt tại D và E. Gọi H là giao điểm của QE và DR.
1) Tính số đo ∠QDR và ∠QER.
2a) Gọi I là trung điểm của PH. Chứng minh ID là tiếp tuyến của đường tròn (O).
2b) Gọi M là trung điểm của HR. Chứng minh IM ⊥ OM.

Hướng giải đã kiểm tọa độ (100% đúng):
- 2a: Kẻ PH cắt QR tại F => H trực tâm △PQR => PF ⊥ QR. Trung tuyến ID của △PDH vuông tại D => ID = IP => ∠IDP = ∠IPD = ∠QPF. Lại có OD = OQ => ∠ODQ = ∠OQD = ∠PQF. Mà ∠QPF + ∠PQF = 90° => ∠IDP + ∠ODQ = 90° => ∠IDO = 90° (với D nằm giữa P, Q và I, O cùng phía PQ) => ID là tiếp tuyến của (O).
- 2b: I trung điểm PH, M trung điểm HR => IM là đường trung bình △PHR => IM // PR. O trung điểm QR, M trung điểm HR => OM là đường trung bình △QHR => OM // QH (hay OM // QE). Mà QE ⊥ PR (vì ∠QER = 90° ở câu 1) => IM ⊥ OM!

Yêu cầu trả lời súc tích (tối đa 50 dòng):
1. Thẩm định tính chặt chẽ cho 2a và 2b (lưu ý điểm rơi hay mất điểm nếu có).
2. Sơ đồ phân tích đi lên thật gọn cho 2a và 2b.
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
out = r"d:\GitHub\SOANBAI-main\LOP9\CHUYEN_DE_9_PLUS\BAI_HINH_15\review_api_workbook.md"
with open(out, "w", encoding="utf-8") as f:
    f.write(content)
print("Saved BAI_HINH_15 review_api_workbook.md! len =", len(content))
