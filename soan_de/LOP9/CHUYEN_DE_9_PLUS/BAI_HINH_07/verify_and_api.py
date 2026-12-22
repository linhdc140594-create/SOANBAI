import os, math, requests
from dotenv import load_dotenv

# BAI_HINH_07 exact coordinates
# Circle (O; R=2.2), O=(0,0)
# Acute triangle ABC with AB < AC:
# A at 108 deg, B at -150 deg, C at -22 deg
R = 2.2
def pt(deg):
    rad = math.radians(deg)
    return (R*math.cos(rad), R*math.sin(rad))

O = (0.0, 0.0)
A = pt(108)
B = pt(-150)
C = pt(-22)
# M on minor arc AC with MA < MC: arc AC goes from 108 down to -22 (span 130 deg), midpoint 43 deg -> pick M at 60 deg!
M = pt(60)
N = pt(60 - 180)  # -120 deg (opposite M, diameter MN)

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

def intersect(P1, P2, P3, P4):
    x1, y1 = P1; x2, y2 = P2; x3, y3 = P3; x4, y4 = P4
    den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
    return (((x1*y2-y1*x2)*(x3-x4) - (x1-x2)*(x3*y4-y3*x4))/den,
            ((x1*y2-y1*x2)*(y3-y4) - (y1-y2)*(x3*y4-y3*x4))/den)

H = foot(A, M, B)
K = foot(A, M, N)
I = intersect(H, K, A, B)
MidAB = ((A[0]+B[0])/2, (A[1]+B[1])/2)

print(f"A=({A[0]:.3f},{A[1]:.3f}), B=({B[0]:.3f},{B[1]:.3f}), C=({C[0]:.3f},{C[1]:.3f})")
print(f"M=({M[0]:.3f},{M[1]:.3f}), N=({N[0]:.3f},{N[1]:.3f})")
print(f"H=({H[0]:.3f},{H[1]:.3f}), K=({K[0]:.3f},{K[1]:.3f})")
print(f"I=({I[0]:.3f},{I[1]:.3f}), MidAB=({MidAB[0]:.3f},{MidAB[1]:.3f}) [diff={dist(I,MidAB):.6f}]")
assert dist(I, MidAB) < 1e-6
print(f"AB={dist(A,B):.3f} < AC={dist(A,C):.3f}, MA={dist(M,A):.3f} < MC={dist(M,C):.3f}")
print(f"Angles ABC: A={angle_deg(B,A,C):.2f}, B={angle_deg(A,B,C):.2f}, C={angle_deg(A,C,B):.2f}")

# Check order of H, K, I on line HK and sides of AM for H, K
sH = (M[0]-A[0])*(H[1]-A[1]) - (M[1]-A[1])*(H[0]-A[0])
sK = (M[0]-A[0])*(K[1]-A[1]) - (M[1]-A[1])*(K[0]-A[0])
print(f"H and K same side of AM? {sH*sK > 0} (sH={sH:.3f}, sK={sK:.3f})")
# Parameter of I along ray HK: I = H + t*(K - H)
tI = ((I[0]-H[0])*(K[0]-H[0]) + (I[1]-H[1])*(K[1]-H[1])) / (dist(H,K)**2)
print(f"Param tI along H->K: tI={tI:.3f} (tI<0 means I-H-K; 0<tI<1 means H-I-K; tI>1 means H-K-I)")

# Check angles in Part b: triangle AHK ~ triangle ABN
print(f"Part b: AHK={angle_deg(A,H,K):.2f}, ABN={angle_deg(A,B,N):.2f}, AMK={angle_deg(A,M,K):.2f}")
print(f"        AKH={angle_deg(A,K,H):.2f}, ANB={angle_deg(A,N,B):.2f}, AMH={angle_deg(A,M,H):.2f}")
print(f"        AH*AN={dist(A,H)*dist(A,N):.4f}, AK*AB={dist(A,K)*dist(A,B):.4f}")
assert abs(dist(A,H)*dist(A,N) - dist(A,K)*dist(A,B)) < 1e-6

# Check angles in Part c: IHA vs IAH, IHB vs IBH
print(f"Part c: IHA={angle_deg(I,H,A):.2f}, IAH={angle_deg(I,A,H):.2f}, NBA={angle_deg(N,B,A):.2f}")
print(f"        IHB={angle_deg(I,H,B):.2f}, IBH={angle_deg(I,B,H):.2f}")
assert abs(angle_deg(I,H,A) - angle_deg(I,A,H)) < 1e-6
assert abs(angle_deg(I,H,B) - angle_deg(I,B,H)) < 1e-6
print("BAI_HINH_07 COORDINATE CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

prompt = f"""Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10. Hãy thẩm định thật chặt chẽ và ngắn gọn BAI_HINH_07:
Cho tam giác nhọn ABC nội tiếp đường tròn (O) có AB < AC. Trên cung nhỏ AC lấy điểm M khác A thỏa mãn MA < MC. Vẽ đường kính MN của đường tròn (O). Gọi H và K lần lượt là hình chiếu vuông góc của A trên các đường thẳng MB và MN.
a) Chứng minh bốn điểm A, H, K, M cùng thuộc một đường tròn đường kính AM.
b) Chứng minh ΔAHK ~ ΔABN và AH · AN = AK · AB.
c) Chứng minh đường thẳng HK cắt đoạn thẳng AB tại trung điểm của AB.

Thông số kiểm chứng tọa độ thực tế: H và K nằm CÙNG PHÍA đối với AM (tứ giác AHKM có thứ tự đỉnh trên đường tròn là A-H-K-M hay A-K-H-M? Với tọa độ đã kiểm: ∠AHK = ∠AMK = ∠ABN = {angle_deg(A,H,K):.2f}°; ∠AKH = ∠AMH = ∠ANB = {angle_deg(A,K,H):.2f}°; thứ tự trên đường thẳng HK là tI = {tI:.3f} tức {'I nằm giữa H và K' if 0<tI<1 else ('H nằm giữa I và K' if tI<0 else 'K nằm giữa H và I')}).

Yêu cầu:
1. Kiểm tra chặt chẽ thứ tự đỉnh tứ giác nội tiếp ở câu a & câu b để dùng góc nội tiếp cùng chắn cung KHÔNG bị sai góc bù (chú ý hai trường hợp vị trí H, K so với AM nếu cần).
2. Kiểm tra chặt chẽ câu c theo hướng: gọi I = HK ∩ AB. Do AH ⊥ MB và BN ⊥ MB (vì MN là đường kính) => AH // BN => ∠HAB = ∠NBA (so le trong). Mà từ câu b: ∠KHA = ∠NBA => ∠IHA = ∠IAH (cần xác nhận tia HI trùng tia HK hay đối tia HK!). Từ đó ΔIHA cân tại I => IA = IH; kết hợp ΔAHB vuông tại H => ∠IHB = 90° - ∠IHA = 90° - ∠IAH = ∠IBH => IB = IH => IA = IB!
3. Đề xuất sơ đồ phân tích đi lên ngắn gọn cho b) và c), kèm lời giải xuôi chuẩn mực + barem 0,25đ."""

res = requests.post(url, headers={"Authorization": f"Bearer {key}"},
                    json={"model": model, "temperature": 0.1, "messages": [{"role": "user", "content": prompt}]}, timeout=120)
res.raise_for_status()
ans = res.json()["choices"][0]["message"]["content"]
with open(os.path.join(os.path.dirname(__file__), "review_api_workbook.md"), "w", encoding="utf-8") as f:
    f.write(ans)
print("Saved BAI_HINH_07 review_api_workbook.md! len =", len(ans))
