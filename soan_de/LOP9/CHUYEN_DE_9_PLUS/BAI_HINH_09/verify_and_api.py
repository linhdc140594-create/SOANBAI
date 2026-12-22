import os, math, requests
from dotenv import load_dotenv

# BAI_HINH_09 exact coordinates
# Semicircle (O; R=2.2), A=(-2.2, 0), B=(2.2, 0), O=(0,0)
# Pick M on upper semicircle, closer to A so figure is asymmetric & clear: angle 122 deg
R = 2.2
O = (0.0, 0.0)
A = (-R, 0.0)
B = (R, 0.0)
ang = math.radians(122)
M = (R*math.cos(ang), R*math.sin(ang))
# Tangent at M: x*M[0] + y*M[1] = R^2
# Cuts x = -R at C, x = R at D
C = (-R, (R*R - (-R)*M[0]) / M[1])
D = (R, (R*R - R*M[0]) / M[1])

def intersect(P1, P2, P3, P4):
    x1, y1 = P1; x2, y2 = P2; x3, y3 = P3; x4, y4 = P4
    den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
    return (((x1*y2-y1*x2)*(x3-x4) - (x1-x2)*(x3*y4-y3*x4))/den,
            ((x1*y2-y1*x2)*(y3-y4) - (y1-y2)*(x3*y4-y3*x4))/den)

def dist(P, Q): return math.hypot(P[0]-Q[0], P[1]-Q[1])

E = intersect(O, C, A, M)
H = (M[0], 0.0)
I = intersect(M, H, B, C)
F = intersect(B, M, A, C)

print(f"A={A}, B={B}, O={O}")
print(f"M=({M[0]:.3f},{M[1]:.3f}), C=({C[0]:.3f},{C[1]:.3f}), D=({D[0]:.3f},{D[1]:.3f})")
print(f"E=({E[0]:.3f},{E[1]:.3f}), H=({H[0]:.3f},{H[1]:.3f}), I=({I[0]:.3f},{I[1]:.3f}), F=({F[0]:.3f},{F[1]:.3f})")

# Checks
assert abs(dist(E, A) - dist(E, M)) < 1e-6
assert abs(dist(I, M) - dist(I, H)) < 1e-6
assert abs(I[1] - E[1]) < 1e-6  # IE // AB (y=0)
assert abs(dist(C, A) - dist(C, F)) < 1e-6
print(f"Check midpoints: EA={dist(E,A):.4f}=EM={dist(E,M):.4f}; IM={dist(I,M):.4f}=IH={dist(I,H):.4f}; yI={I[1]:.4f}=yE={E[1]:.4f}")
print("BAI_HINH_09 COORDINATE CHECKS PASSED 100%!")

load_dotenv(r"d:\GitHub\SOANBAI-main\.env")
url = os.getenv("APIVN_BASE_URL", "https://apivn.vn/v1").rstrip("/") + "/chat/completions"
key = os.getenv("APIVN_API_KEY")
model = os.getenv("APIVN_MODEL", "claude-sonnet-5-5")

prompt = """Bạn là chuyên gia Toán 9 THCS và luyện thi vào 10. Hãy thẩm định thật chặt chẽ và ngắn gọn BAI_HINH_09:
Cho nửa đường tròn (O; R) đường kính AB. Tiếp tuyến tại điểm M thuộc nửa đường tròn (M khác A, B) cắt các tiếp tuyến tại A và B lần lượt tại C, D.
a) Chứng minh tứ giác ACMO nội tiếp.
b) Gọi E là giao điểm của OC và AM. Vẽ MH vuông góc với AB tại H. Gọi I là giao điểm của MH và BC. Chứng minh E là trung điểm của AM và IE song song với AB.

Yêu cầu:
1. Kiểm tra chặt chẽ ý b1: CA = CM (tính chất 2 tiếp tuyến cắt nhau) và OA = OM = R => OC là đường trung trực của AM => OC ⊥ AM tại trung điểm E của AM.
2. Kiểm tra chặt chẽ ý b2 (chứng minh IE // AB) bằng cách kéo dài BM cắt tia AC tại F:
   - ∠AMB = 90° => BM ⊥ AM; mà OC ⊥ AM => OC // BF.
   - ΔABF có O là trung điểm AB và OC // BF => C là trung điểm AF => CA = CF.
   - Vì MH ⊥ AB và AF ⊥ AB => MH // AF.
   - Theo định lí Ta-lét: trong ΔBCA (IH // CA) => IH/CA = BI/BC; trong ΔBCF (IM // CF) => IM/CF = BI/BC.
   - Suy ra IH/CA = IM/CF, mà CA = CF => IH = IM => I là trung điểm MH.
   - ΔAMH có E là trung điểm AM, I là trung điểm MH => IE là đường trung bình => IE // AH hay IE // AB.
3. Đề xuất sơ đồ phân tích đi lên ngắn gọn cho b1) và b2), kèm lời giải xuôi chuẩn mực + barem 0,25đ."""

res = requests.post(url, headers={"Authorization": f"Bearer {key}"},
                    json={"model": model, "temperature": 0.1, "messages": [{"role": "user", "content": prompt}]}, timeout=120)
res.raise_for_status()
ans = res.json()["choices"][0]["message"]["content"]
with open(os.path.join(os.path.dirname(__file__), "review_api_workbook.md"), "w", encoding="utf-8") as f:
    f.write(ans)
print("Saved BAI_HINH_09 review_api_workbook.md! len =", len(ans))
