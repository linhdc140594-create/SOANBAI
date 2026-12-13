import math, os, json, urllib.request, ssl
from dotenv import load_dotenv

# BAI_HINH_14:
# Duong tron (O; R=2.0) duong kinh AB=2R. I tren doan OA (I != A, O).
# Tia Ix ⊥ AB cat (O) tai C. E tren cung nho BC (E != B, C).
# F = AE ∩ CI. D = BC ∩ tiep tuyen tai A cua (O).
# a) BEFI noi tiep.
# b1) AE · AF = CB · CD.
# b2) Biet AB = 2AC, tia Iy doi tia Ix cat (O) tai M. Tim GTLN cua S = 2025 · EB · EC.

R = 2.0
O = (0.0, 0.0)
A = (-R, 0.0)
B = (R, 0.0)
# Cho b2: AB = 2AC => AC = R => ∠AOC = 60° => C o goc 120°!
# Ta dung luon C o 120° (I = (-R/2, 0)) cho hinh chuan ca b1 va b2!
C = (R * math.cos(math.radians(120)), R * math.sin(math.radians(120)))
I = (C[0], 0.0)
M = (C[0], -C[1])
E = (R * math.cos(math.radians(52)), R * math.sin(math.radians(52))) # E tren cung nho BC (0°..120°)

def sub(X, Y): return (X[0]-Y[0], X[1]-Y[1])
def add(X, Y): return (X[0]+Y[0], X[1]+Y[1])
def mul(X, s): return (X[0]*s, X[1]*s)
def dot(u, v): return u[0]*v[0] + u[1]*v[1]
def cross(u, v): return u[0]*v[1] - u[1]*v[0]
def norm(u): return math.hypot(u[0], u[1])
def dist(X, Y): return norm(sub(X, Y))
def intersect(P1, P2, P3, P4):
    d1, d2 = sub(P2, P1), sub(P4, P3)
    t = cross(sub(P3, P1), d2) / cross(d1, d2)
    return add(P1, mul(d1, t))

D = intersect(B, C, A, (-R, 1.0))
F = intersect(A, E, C, I)

for name, Pt in [("O",O),("A",A),("B",B),("I",I),("C",C),("M",M),("E",E),("F",F),("D",D)]:
    print(f"{name}=({Pt[0]:.3f}, {Pt[1]:.3f})")

# Check b1: AE*AF == AI*AB == AC^2 == CB*CD
ae_af = dist(A,E)*dist(A,F)
ai_ab = dist(A,I)*dist(A,B)
ac2 = dist(A,C)**2
cb_cd = dist(C,B)*dist(C,D)
print(f"AE*AF={ae_af:.6f}, AI*AB={ai_ab:.6f}, AC^2={ac2:.6f}, CB*CD={cb_cd:.6f}")
assert abs(ae_af - ai_ab) < 1e-6 and abs(ai_ab - ac2) < 1e-6 and abs(ac2 - cb_cd) < 1e-6

# Check b2: △BCM equilateral & EB + EC == EM!
print(f"BC={dist(B,C):.6f}, BM={dist(B,M):.6f}, CM={dist(C,M):.6f}, R*sqrt(3)={R*math.sqrt(3):.6f}")
print(f"EB+EC={dist(E,B)+dist(E,C):.6f} vs EM={dist(E,M):.6f}")
assert abs(dist(E,B) + dist(E,C) - dist(E,M)) < 1e-6

# Scan E on (0°, 120°) for max EB*EC
best = max((dist((R*math.cos(math.radians(a)), R*math.sin(math.radians(a))), B) *
            dist((R*math.cos(math.radians(a)), R*math.sin(math.radians(a))), C), a)
           for a in range(1, 120))
print(f"Max EB*EC = {best[0]:.6f} at angle {best[1]}° vs R^2 = {R*R:.6f}")
assert abs(best[0] - R*R) < 1e-4
print("BAI_HINH_14 COORDINATE & EXTREMUM CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
base = os.getenv("APIVN_BASE_URL").rstrip("/")
key = os.getenv("APIVN_API_KEY")

prompt = """Thẩm định ngắn gọn Bài Hình 14 (Toán 9 ôn thi vào 10) để làm Vở Sơ Đồ Tư Duy 2 trang:
Đề bài: Cho đường tròn (O) đường kính AB = 2R, trên đoạn OA lấy điểm I (I ≠ A, O). Vẽ tia Ix ⊥ AB cắt (O) tại C. Lấy E trên cung nhỏ BC (E ≠ B, C), AE cắt CI tại F, D là giao điểm của BC với tiếp tuyến tại A của (O;R).
a) Chứng minh tứ giác BEFI nội tiếp.
b) Chứng minh AE·AF = CB·CD. Biết AB = 2AC, tia Iy đối tia Ix cắt (O) tại M. Tìm GTLN của S = 2025·EB·EC.

Hướng giải đã kiểm tọa độ (đúng 100%):
- b1: △AIF ~ △AEB (g-g) => AE·AF = AI·AB. △AIC ~ △ACB (g-g) => AC² = AI·AB. △ACB ~ △DCA (g-g, cùng phụ ∠ABC) => AC² = CB·CD. Suy ra AE·AF = CB·CD. (Hoàn toàn dùng tam giác đồng dạng chuẩn GDPT 2018!).
- b2: Vì AB = 2AC = 2R => AC = R = OA = OC => △OAC đều => ∠AOC = 60°, I trung điểm OA => CM là dây đối xứng qua AB => CM = BC = BM = R√3 => △BCM đều!
  Lấy J thuộc đoạn EM sao cho EJ = EC. Vì ∠CEM = ∠CBM = 60° => △EJC đều => CJ = CE = EJ và ∠JCE = 60° = ∠BCM => ∠BCJ = ∠MCE. Xét △BCJ = △MCE (c-g-c) => BJ = ME? Không, xét △BJC và △EMC? Kiểm tra: BC = MC, JC = EC, ∠BCJ = ∠MCE => △BCJ = △MCE (c-g-c) => BJ = ME? Chú ý thứ tự: nếu lấy J ∈ EM sao cho EJ = EB (hay EJ = EC): lấy J ∈ đoạn EM sao cho EJ = EC => △EJC đều => CE = CJ = EJ; lại có CB = CM và ∠BCE = ∠BCJ + ∠JCE? Phải kiểm tra thứ tự tia!
  Hoặc lấy J trên đoạn EM sao cho EJ = EC: tia CJ nằm giữa CB và CE vì E thuộc cung nhỏ BC => ∠BCJ = ∠BCE - 60°? Khoan: ∠BCM = 60°, ∠ECJ = 60° => ∠BCJ = ∠BCM - ∠MCJ = 60° - ∠MCJ = ∠ECJ - ∠MCJ = ∠ECM!
  Khi đó △CBJ = △CME (c-g-c: CB=CM, ∠BCJ=∠MCE, CJ=CE) => BJ = ME? Không: đỉnh tương ứng là C->C, B->M, J->E => **BJ = ME** hay **MJ = BE**?! Đỉnh tương ứng: C->C, B->M, J->E => BJ = ME?! Sai! Phải là △CMJ = △CBE (c-g-c: CM = CB, ∠MCJ = ∠BCE? Không, ∠MCJ + ∠JCB = 60°, ∠BCE = ∠BCJ + 60° => sai!).
  Chính xác: ∠MCJ = 60° - ∠BCJ? Ta có thứ tự tia từ C là CB, CM, CE (vì B, E, C, M theo thứ tự B - E - C - M trên đường tròn!). Vậy tia CM nằm giữa CB và CE? KHÔNG! Thứ tự ngược chiều kim đồng hồ trên (O) là: B(0°), E(52°), C(120°), A(180°), M(240°)!
  Vậy thứ tự tia từ C nhìn sang cung B-M-A-E là: CE (về 52°), CB (về 0°), CM (về 240°)! Tức tia CB nằm giữa CE và CM!
  Hãy kiểm tra chặt chẽ cách chứng minh EB + EC = EM (với J ∈ đoạn EM sao cho EJ = EC) và suy ra EB·EC ≤ (EB+EC)²/4 = EM²/4 ≤ (2R)²/4 = R² => S ≤ 2025·R² (dấu "=" ⇔ EM là đường kính ⇔ E chính giữa cung nhỏ BC).

Yêu cầu trả lời súc tích (tối đa 55 dòng):
1. Kiểm tra thật chính xác thứ tự tia và cặp tam giác bằng nhau để chứng minh EB + EC = EM (không được nhầm thứ tự đỉnh!).
2. Sơ đồ phân tích đi lên gọn cho b1 và b2.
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
out = r"d:\GitHub\SOANBAI-main\LOP9\CHUYEN_DE_9_PLUS\BAI_HINH_14\review_api_workbook.md"
with open(out, "w", encoding="utf-8") as f:
    f.write(content)
print("Saved BAI_HINH_14 review_api_workbook.md! len =", len(content))
