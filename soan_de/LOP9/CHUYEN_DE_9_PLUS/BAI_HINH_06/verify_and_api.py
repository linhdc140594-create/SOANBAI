import os, math, requests
from dotenv import load_dotenv

# BAI_HINH_06 exact coordinates
# Circle (O; R=2.0), B=(-2,0), C=(2,0), O=(0,0)
# Acute triangle ABC with AB < AC: A=(-0.55, 2.75)
O = (0.0, 0.0)
B = (-2.0, 0.0)
C = (2.0, 0.0)
A = (-0.55, 2.75)

def foot(P, U, V):
    ux, uy = V[0]-U[0], V[1]-U[1]
    t = ((P[0]-U[0])*ux + (P[1]-U[1])*uy) / (ux*ux + uy*uy)
    return (U[0] + t*ux, U[1] + t*uy)

def dist(P, Q): return math.hypot(P[0]-Q[0], P[1]-Q[1])
def angle_deg(P, V, Q):
    u = (P[0]-V[0], P[1]-V[1])
    w = (Q[0]-V[0], Q[1]-V[1])
    c = (u[0]*w[0] + u[1]*w[1]) / (math.hypot(*u)*math.hypot(*w))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))

E = foot(C, A, B)  # CE perp AB => E on circle(BC)
F = foot(B, A, C)  # BF perp AC => F on circle(BC)
D = foot(A, B, C)  # AD perp BC
# H = BF intersect CE => x = A[0], on line BF
tH = (A[0] - B[0]) / (F[0] - B[0])
H = (A[0], B[1] + tH*(F[1] - B[1]))
K = ((A[0]+H[0])/2, (A[1]+H[1])/2)

print(f"A={A}, B={B}, C={C}, O={O}")
print(f"E=({E[0]:.3f}, {E[1]:.3f}) [|OE|={dist(O,E):.4f}]")
print(f"F=({F[0]:.3f}, {F[1]:.3f}) [|OF|={dist(O,F):.4f}]")
print(f"D=({D[0]:.3f}, {D[1]:.3f}), H=({H[0]:.3f}, {H[1]:.3f}), K=({K[0]:.3f}, {K[1]:.3f})")
print(f"Angles ABC: A={angle_deg(B,A,C):.2f}, B={angle_deg(A,B,C):.2f}, C={angle_deg(A,C,B):.2f}")
print(f"Part b: KEO={angle_deg(K,E,O):.2f}, KFO={angle_deg(K,F,O):.2f}, KDO={angle_deg(K,D,O):.2f}")
assert abs(angle_deg(K,E,O) - 90) < 1e-6
assert abs(angle_deg(K,F,O) - 90) < 1e-6
assert abs(angle_deg(K,D,O) - 90) < 1e-6
# Circle on diameter OK
M_OK = ((O[0]+K[0])/2, (O[1]+K[1])/2)
r_OK = dist(O, K)/2
for name, pt in [("D",D),("E",E),("F",F)]:
    assert abs(dist(M_OK, pt) - r_OK) < 1e-6
print(f"Part c: OK midpoint=({M_OK[0]:.3f},{M_OK[1]:.3f}), r_OK={r_OK:.4f}; KE={dist(K,E):.4f}, KF={dist(K,F):.4f}")
print("BAI_HINH_06 COORDINATE CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10. Hãy thẩm định thật chặt chẽ và ngắn gọn BAI_HINH_06:
Cho ΔABC có ba góc nhọn (AB < AC), đường tròn (O) đường kính BC cắt AB, AC lần lượt tại E, F (E ≠ B, F ≠ C). Gọi H là giao điểm của BF và CE, đoạn AH cắt BC tại D.
a) Chứng minh tứ giác AEHF nội tiếp đường tròn và xác định tâm K của đường tròn đó.
b) Chứng minh KE và KF là các tiếp tuyến của đường tròn (O).
c) Chứng minh năm điểm O, D, E, K, F cùng thuộc một đường tròn đường kính OK, và OK là đường trung trực của EF.

Yêu cầu:
1. Kiểm tra chặt chẽ ý b: chứng minh ∠KEO = 90° qua ΔKEA cân tại K (∠KEA = ∠KAE) + ΔOEB cân tại O (∠OEB = ∠OBE), kết hợp ∠KAE + ∠OBE = 90° (do ΔABD vuông tại D). Lưu ý cần chứng minh E nằm giữa A, B (vì ΔABC nhọn) để ∠KEA + ∠KEO + ∠OEB = 180°. Tương tự cho KF.
2. Kiểm tra chặt chẽ ý c: ∠OEK = ∠OFK = ∠ODK = 90° => 5 điểm O, D, E, K, F cùng thuộc đường tròn đường kính OK; và OE = OF, KE = KF => OK là trung trực EF.
3. Đề xuất sơ đồ phân tích đi lên ngắn gọn cho b) và c), kèm lời giải xuôi chuẩn mực + barem 0,25đ."""

res = requests.post(url, headers={"Authorization": f"Bearer {key}"},
                    json={"model": model, "temperature": 0.1, "messages": [{"role": "user", "content": prompt}]}, timeout=120)
res.raise_for_status()
ans = res.json()["choices"][0]["message"]["content"]
with open(os.path.join(os.path.dirname(__file__), "review_api_workbook.md"), "w", encoding="utf-8") as f:
    f.write(ans)
print("Saved BAI_HINH_06 review_api_workbook.md! len =", len(ans))
