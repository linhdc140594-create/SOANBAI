# -*- coding: utf-8 -*-
"""
Bộ dữ liệu 69 bài toán Rút gọn biểu thức chứa căn (có biến) chuẩn ôn thi vào Lớp 10:
- 49 bài lọc trùng 100% từ Bộ 55 Đề thi vào Lớp 10 (LOP9/55DE).
- 20 bài bổ sung chuẩn đẹp do API (claude-sonnet-5-5) thiết kế (8 bài Dạng 1 + 12 bài Dạng 5).
Chia thành 5 Dạng trọn vẹn — MỖI DẠNG ĐÚNG 2 TRANG A4 (= 10 trang / 5 tờ in 2 mặt):
  7 Ví dụ mẫu + 62 Bài tập luyện tập (Bài 1 - Bài 62).
Tất cả 69 biểu thức được kiểm chứng đại số tự động 100% bằng SymPy.
"""
import sympy as sp

t = sp.Symbol('t', positive=True)
X = t**2

# =============================================================================
# DẠNG 1: PHÂN TÍCH TỬ - MẪU THÀNH NHÂN TỬ & KHỬ TRỰC TIẾP (1 VD + 14 BT = 15 bài -> 2 trang)
# =============================================================================
DANG1_VD = (
    "Ví dụ 1", "Đề 03, 28",
    r"x \ge 0,\; x \ne 9",
    r"B = \left(2 + \dfrac{x + 3\sqrt{x}}{\sqrt{x} + 3}\right)\left(2 + \dfrac{x - 3\sqrt{x}}{3 - \sqrt{x}}\right)",
    (2 + (X + 3*t)/(t + 3)) * (2 + (X - 3*t)/(3 - t)),
    4 - X,
    r"4 - x",
    r"$B = (2 + \sqrt{x})(2 - \sqrt{x}) = 4 - x$."
)

DANG1_BT = [
    # Trang 1 (6 bài từ 55DE)
    ("Bài 1", "Đề 25", r"x \ge 0,\; x \ne 1",
     r"B = \left(1 + \dfrac{x + \sqrt{x}}{1 + \sqrt{x}}\right)\left(1 + \dfrac{x - \sqrt{x}}{1 - \sqrt{x}}\right)",
     (1 + (X + t)/(1 + t)) * (1 + (X - t)/(1 - t)), 1 - X, r"1 - x",
     r"Đặt $\sqrt{x}$ làm nhân tử chung: $B = (1 + \sqrt{x})(1 - \sqrt{x}) = 1 - x$."),
    ("Bài 2", "Đề 06, 12", r"x > 0,\; x \ne 9",
     r"B = \left(\dfrac{1}{\sqrt{x}} + \dfrac{1}{3 - \sqrt{x}}\right) : \dfrac{1}{3 - \sqrt{x}}",
     (1/t + 1/(3 - t)) / (1/(3 - t)), 3/t, r"\dfrac{3}{\sqrt{x}}",
     r"$B = \dfrac{3 - \sqrt{x} + \sqrt{x}}{\sqrt{x}(3 - \sqrt{x})} \cdot (3 - \sqrt{x}) = \dfrac{3}{\sqrt{x}}$."),
    ("Bài 3", "Đề 17", r"x > 0",
     r"P = \left(\dfrac{1}{\sqrt{x} + 2} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{2}{\sqrt{x} + 2}",
     (1/(t + 2) - 1/t) / (2/(t + 2)), -1/t, r"-\dfrac{1}{\sqrt{x}}",
     r"$P = \dfrac{\sqrt{x} - (\sqrt{x} + 2)}{\sqrt{x}(\sqrt{x} + 2)} \cdot \dfrac{\sqrt{x} + 2}{2} = \dfrac{-2}{2\sqrt{x}} = -\dfrac{1}{\sqrt{x}}$."),
    ("Bài 4", "Đề 18", r"x > 0,\; x \ne 1",
     r"P = \left(\dfrac{1}{\sqrt{x} - 1} - \dfrac{1}{\sqrt{x}}\right)\left(1 - \dfrac{1}{\sqrt{x}}\right)",
     (1/(t - 1) - 1/t) * (1 - 1/t), 1/X, r"\dfrac{1}{x}",
     r"$P = \dfrac{1}{\sqrt{x}(\sqrt{x} - 1)} \cdot \dfrac{\sqrt{x} - 1}{\sqrt{x}} = \dfrac{1}{x}$."),
    ("Bài 5", "Đề 27", r"a > 0,\; a \ne 1",
     r"P = \left(\dfrac{1}{\sqrt{a} + 1} - \dfrac{a}{a + \sqrt{a}}\right) : \dfrac{\sqrt{a} - 1}{2\sqrt{a} + 2}",
     (1/(t + 1) - X/(X + t)) / ((t - 1)/(2*t + 2)), sp.Integer(-2), r"-2",
     r"Rút gọn $\dfrac{a}{a + \sqrt{a}} = \dfrac{\sqrt{a}}{\sqrt{a} + 1}$. Do đó $P = \dfrac{1 - \sqrt{a}}{\sqrt{a} + 1} \cdot \dfrac{2(\sqrt{a} + 1)}{\sqrt{a} - 1} = -2$."),
    ("Bài 6", "Đề 45", r"x > 0,\; x \ne 4",
     r"P = \dfrac{x - 4}{\sqrt{x} + 2} \cdot \left(\dfrac{1}{x - 2\sqrt{x}} - \dfrac{1}{\sqrt{x}}\right)",
     ((X - 4)/(t + 2)) * (1/(X - 2*t) - 1/t), (3 - t)/t, r"\dfrac{3 - \sqrt{x}}{\sqrt{x}}",
     r"$P = (\sqrt{x} - 2) \cdot \dfrac{1 - (\sqrt{x} - 2)}{\sqrt{x}(\sqrt{x} - 2)} = \dfrac{3 - \sqrt{x}}{\sqrt{x}}$."),
    # Trang 2 (8 bài bổ sung số đẹp từ API)
    ("Bài 7", "Mở rộng", r"x \ge 0,\; x \ne 4",
     r"A = \dfrac{x - 4}{\sqrt{x} - 2}",
     (X - 4)/(t - 2), t + 2, r"\sqrt{x} + 2",
     r"$A = \dfrac{(\sqrt{x} - 2)(\sqrt{x} + 2)}{\sqrt{x} - 2} = \sqrt{x} + 2$."),
    ("Bài 8", "Mở rộng", r"a \ge 0,\; a \ne 9",
     r"A = \dfrac{a - 6\sqrt{a} + 9}{\sqrt{a} - 3}",
     (X - 6*t + 9)/(t - 3), t - 3, r"\sqrt{a} - 3",
     r"$A = \dfrac{(\sqrt{a} - 3)^2}{\sqrt{a} - 3} = \sqrt{a} - 3$."),
    ("Bài 9", "Mở rộng", r"x \ge 0",
     r"A = \dfrac{x - 16}{\sqrt{x} + 4} - \sqrt{x}",
     (X - 16)/(t + 4) - t, sp.Integer(-4), r"-4",
     r"$A = \dfrac{(\sqrt{x} - 4)(\sqrt{x} + 4)}{\sqrt{x} + 4} - \sqrt{x} = \sqrt{x} - 4 - \sqrt{x} = -4$."),
    ("Bài 10", "Mở rộng", r"x > 0,\; x \ne 25",
     r"A = \dfrac{2(\sqrt{x} - 5)}{x - 5\sqrt{x}}",
     2*(t - 5)/(X - 5*t), 2/t, r"\dfrac{2}{\sqrt{x}}",
     r"$A = \dfrac{2(\sqrt{x} - 5)}{\sqrt{x}(\sqrt{x} - 5)} = \dfrac{2}{\sqrt{x}}$."),
    ("Bài 11", "Mở rộng", r"x \ge 0,\; x \ne 4",
     r"A = \left(3 + \dfrac{x + 2\sqrt{x}}{\sqrt{x} + 2}\right)\left(3 + \dfrac{x - 2\sqrt{x}}{2 - \sqrt{x}}\right)",
     (3 + (X + 2*t)/(t + 2))*(3 + (X - 2*t)/(2 - t)), 9 - X, r"9 - x",
     r"Khử trực tiếp từng phân thức: $A = (3 + \sqrt{x})(3 - \sqrt{x}) = 9 - x$."),
    ("Bài 12", "Mở rộng", r"x \ge 0,\; x \ne 1",
     r"B = \left(4 + \dfrac{x + \sqrt{x}}{\sqrt{x} + 1}\right)\left(4 + \dfrac{x - \sqrt{x}}{1 - \sqrt{x}}\right)",
     (4 + (X + t)/(t + 1))*(4 + (X - t)/(1 - t)), 16 - X, r"16 - x",
     r"Khử trực tiếp từng phân thức: $B = (4 + \sqrt{x})(4 - \sqrt{x}) = 16 - x$."),
    ("Bài 13", "Mở rộng", r"a \ge 0,\; a \ne 1",
     r"C = \left(2 + \dfrac{a + \sqrt{a}}{\sqrt{a} + 1}\right)\left(2 + \dfrac{a - \sqrt{a}}{1 - \sqrt{a}}\right)",
     (2 + (X + t)/(t + 1))*(2 + (X - t)/(1 - t)), 4 - X, r"4 - a",
     r"Khử trực tiếp từng phân thức: $C = (2 + \sqrt{a})(2 - \sqrt{a}) = 4 - a$."),
    ("Bài 14", "Mở rộng", r"x \ge 0,\; x \ne 9",
     r"D = \left(1 + \dfrac{x + 3\sqrt{x}}{\sqrt{x} + 3}\right)\left(\dfrac{x - 3\sqrt{x}}{\sqrt{x} - 3} - 1\right)",
     (1 + (X + 3*t)/(t + 3))*((X - 3*t)/(t - 3) - 1), X - 1, r"x - 1",
     r"Khử trực tiếp từng phân thức: $D = (1 + \sqrt{x})(\sqrt{x} - 1) = x - 1$."),
]

# =============================================================================
# DẠNG 2: QUY ĐỒNG MẪU CHUNG DẠNG sqrt(x)(sqrt(x) +- k) (1 VD + 12 BT = 13 bài -> 2 trang)
# =============================================================================
DANG2_VD = (
    "Ví dụ 2", "Đề 04",
    r"a > 0,\; a \ne 1",
    r"P = \left(\dfrac{1}{\sqrt{a} + 2} - \dfrac{1}{a + 2\sqrt{a}}\right) : \dfrac{\sqrt{a} - 1}{2\sqrt{a} + 4}",
    (1/(t + 2) - 1/(X + 2*t)) / ((t - 1)/(2*t + 4)),
    2/t, r"\dfrac{2}{\sqrt{a}}",
    r"$P = \dfrac{\sqrt{a} - 1}{\sqrt{a}(\sqrt{a} + 2)} \cdot \dfrac{2(\sqrt{a} + 2)}{\sqrt{a} - 1} = \dfrac{2}{\sqrt{a}}$."
)

DANG2_BT = [
    ("Bài 15", "Đề 23, 43", r"x > 0",
     r"P = \left(\dfrac{1}{\sqrt{x} + 2} + \dfrac{1}{x + 2\sqrt{x}}\right) : \dfrac{\sqrt{x} + 1}{2\sqrt{x} + 4}",
     (1/(t + 2) + 1/(X + 2*t)) / ((t + 1)/(2*t + 4)), 2/t, r"\dfrac{2}{\sqrt{x}}",
     r"$P = \dfrac{\sqrt{x} + 1}{\sqrt{x}(\sqrt{x} + 2)} \cdot \dfrac{2(\sqrt{x} + 2)}{\sqrt{x} + 1} = \dfrac{2}{\sqrt{x}}$."),
    ("Bài 16", "Đề 29, 35", r"a > 0,\; a \ne 1",
     r"P = \left(\dfrac{1}{\sqrt{a} + 1} - \dfrac{1}{a + \sqrt{a}}\right) : \dfrac{\sqrt{a} - 1}{2\sqrt{a} + 2}",
     (1/(t + 1) - 1/(X + t)) / ((t - 1)/(2*t + 2)), 2/t, r"\dfrac{2}{\sqrt{a}}",
     r"$P = \dfrac{\sqrt{a} - 1}{\sqrt{a}(\sqrt{a} + 1)} \cdot \dfrac{2(\sqrt{a} + 1)}{\sqrt{a} - 1} = \dfrac{2}{\sqrt{a}}$."),
    ("Bài 17", "Đề 52", r"a > 0,\; a \ne 1",
     r"P = \left(\dfrac{1}{\sqrt{a} + 1} - \dfrac{1}{a + \sqrt{a}}\right) : \dfrac{\sqrt{a} - 1}{\sqrt{a} + 1}",
     (1/(t + 1) - 1/(X + t)) / ((t - 1)/(t + 1)), 1/t, r"\dfrac{1}{\sqrt{a}}",
     r"$P = \dfrac{\sqrt{a} - 1}{\sqrt{a}(\sqrt{a} + 1)} \cdot \dfrac{\sqrt{a} + 1}{\sqrt{a} - 1} = \dfrac{1}{\sqrt{a}}$."),
    ("Bài 18", "Đề 09, 54", r"x > 0",
     r"P = \left(\dfrac{2}{\sqrt{x} + 1} - \dfrac{\sqrt{x} - 2}{x + \sqrt{x}}\right) : \dfrac{2}{\sqrt{x} + 1}",
     (2/(t + 1) - (t - 2)/(X + t)) / (2/(t + 1)), (t + 2)/(2*t), r"\dfrac{\sqrt{x} + 2}{2\sqrt{x}}",
     r"$P = \dfrac{2\sqrt{x} - (\sqrt{x} - 2)}{\sqrt{x}(\sqrt{x} + 1)} \cdot \dfrac{\sqrt{x} + 1}{2} = \dfrac{\sqrt{x} + 2}{2\sqrt{x}}$."),
    ("Bài 19", "Đề 38", r"a > 0,\; a \ne 4",
     r"P = \left(\dfrac{1}{2 - \sqrt{a}} + \dfrac{1}{2\sqrt{a} - a}\right) : \dfrac{\sqrt{a} + 1}{2 - \sqrt{a}}",
     (1/(2 - t) + 1/(2*t - X)) / ((t + 1)/(2 - t)), 1/t, r"\dfrac{1}{\sqrt{a}}",
     r"$P = \dfrac{\sqrt{a} + 1}{\sqrt{a}(2 - \sqrt{a})} \cdot \dfrac{2 - \sqrt{a}}{\sqrt{a} + 1} = \dfrac{1}{\sqrt{a}}$."),
    ("Bài 20", "Đề 47", r"x > 0,\; x \ne 1",
     r"A = \left(\dfrac{1}{\sqrt{x} - 1} - \dfrac{1}{x - \sqrt{x}}\right) : \dfrac{\sqrt{x} + 1}{3\sqrt{x}}",
     (1/(t - 1) - 1/(X - t)) / ((t + 1)/(3*t)), 3/(t + 1), r"\dfrac{3}{\sqrt{x} + 1}",
     r"$A = \dfrac{\sqrt{x} - 1}{\sqrt{x}(\sqrt{x} - 1)} \cdot \dfrac{3\sqrt{x}}{\sqrt{x} + 1} = \dfrac{3}{\sqrt{x} + 1}$."),
    # Trang 4 (6 bài kết hợp (sqrt(x) +- k)^2)
    ("Bài 21", "Đề 07", r"x > 0,\; x \ne 9,\; x \ne 25",
     r"B = \left(\dfrac{x + 25}{x - 3\sqrt{x}} - \dfrac{10}{\sqrt{x} - 3}\right) : \dfrac{\sqrt{x} - 5}{\sqrt{x}}",
     ((X + 25)/(X - 3*t) - 10/(t - 3)) / ((t - 5)/t), (t - 5)/(t - 3), r"\dfrac{\sqrt{x} - 5}{\sqrt{x} - 3}",
     r"$B = \dfrac{(\sqrt{x} - 5)^2}{\sqrt{x}(\sqrt{x} - 3)} \cdot \dfrac{\sqrt{x}}{\sqrt{x} - 5} = \dfrac{\sqrt{x} - 5}{\sqrt{x} - 3}$."),
    ("Bài 22", "Đề 15", r"x > 0,\; x \ne 4",
     r"A = \left(\dfrac{1}{x - 2\sqrt{x}} + \dfrac{1}{\sqrt{x} - 2}\right) : \dfrac{\sqrt{x} + 1}{x - 4\sqrt{x} + 4}",
     (1/(X - 2*t) + 1/(t - 2)) / ((t + 1)/(X - 4*t + 4)), (t - 2)/t, r"\dfrac{\sqrt{x} - 2}{\sqrt{x}}",
     r"$A = \dfrac{1 + \sqrt{x}}{\sqrt{x}(\sqrt{x} - 2)} \cdot \dfrac{(\sqrt{x} - 2)^2}{\sqrt{x} + 1} = \dfrac{\sqrt{x} - 2}{\sqrt{x}}$."),
    ("Bài 23", "Đề 19, 40", r"x > 0,\; x \ne 1",
     r"P = \left(\dfrac{1}{x - \sqrt{x}} + \dfrac{1}{\sqrt{x} - 1}\right) : \dfrac{\sqrt{x}}{x - 2\sqrt{x} + 1}",
     (1/(X - t) + 1/(t - 1)) / (t/(X - 2*t + 1)), (X - 1)/X, r"\dfrac{x - 1}{x}",
     r"$P = \dfrac{1 + \sqrt{x}}{\sqrt{x}(\sqrt{x} - 1)} \cdot \dfrac{(\sqrt{x} - 1)^2}{\sqrt{x}} = \dfrac{x - 1}{x}$."),
    ("Bài 24", "Đề 26", r"x > 0,\; x \ne 1",
     r"A = \left(\dfrac{1}{x + 2\sqrt{x}} - \dfrac{1}{\sqrt{x} + 2}\right) : \dfrac{1 - \sqrt{x}}{x + 4\sqrt{x} + 4}",
     (1/(X + 2*t) - 1/(t + 2)) / ((1 - t)/(X + 4*t + 4)), (t + 2)/t, r"\dfrac{\sqrt{x} + 2}{\sqrt{x}}",
     r"$A = \dfrac{1 - \sqrt{x}}{\sqrt{x}(\sqrt{x} + 2)} \cdot \dfrac{(\sqrt{x} + 2)^2}{1 - \sqrt{x}} = \dfrac{\sqrt{x} + 2}{\sqrt{x}}$."),
    ("Bài 25", "Đề 34", r"x > 0",
     r"A = \dfrac{\sqrt{x} + 1}{x + 4\sqrt{x} + 4} : \left(\dfrac{x}{x + 2\sqrt{x}} + \dfrac{x}{\sqrt{x} + 2}\right)",
     ((t + 1)/(X + 4*t + 4)) / (X/(X + 2*t) + X/(t + 2)), 1/(t*(t + 2)), r"\dfrac{1}{\sqrt{x}(\sqrt{x} + 2)}",
     r"Ngoặc $= \dfrac{\sqrt{x}(\sqrt{x} + 1)}{\sqrt{x} + 2} \Rightarrow A = \dfrac{\sqrt{x} + 1}{(\sqrt{x} + 2)^2} \cdot \dfrac{\sqrt{x} + 2}{\sqrt{x}(\sqrt{x} + 1)} = \dfrac{1}{\sqrt{x}(\sqrt{x} + 2)}$."),
    ("Bài 26", "Đề 41", r"x > 0,\; x \ne 4",
     r"A = \left(\dfrac{1}{x - 2\sqrt{x}} + \dfrac{\sqrt{x}}{\sqrt{x} - 2}\right) : \dfrac{1 + x}{x - 4\sqrt{x} + 4}",
     (1/(X - 2*t) + t/(t - 2)) / ((1 + X)/(X - 4*t + 4)), (t - 2)/t, r"\dfrac{\sqrt{x} - 2}{\sqrt{x}}",
     r"$A = \dfrac{1 + x}{\sqrt{x}(\sqrt{x} - 2)} \cdot \dfrac{(\sqrt{x} - 2)^2}{1 + x} = \dfrac{\sqrt{x} - 2}{\sqrt{x}}$."),
]

# =============================================================================
# DẠNG 3: MẪU HIỆU HAI BÌNH PHƯƠNG x - k^2 & BẪY ĐỔI DẤU (1 VD + 14 BT = 15 bài -> 2 trang)
# =============================================================================
DANG3_VD = (
    "Ví dụ 3", "Đề 16",
    r"x \ge 0,\; x \ne 9",
    r"A = \dfrac{1}{3 - \sqrt{x}} + \dfrac{1}{\sqrt{x} + 3} + \dfrac{2\sqrt{x}}{x - 9}",
    1/(3 - t) + 1/(t + 3) + 2*t/(X - 9),
    2/(t + 3), r"\dfrac{2}{\sqrt{x} + 3}",
    r"$A = \dfrac{2(\sqrt{x} - 3)}{(\sqrt{x} - 3)(\sqrt{x} + 3)} = \dfrac{2}{\sqrt{x} + 3}$."
)

DANG3_BT = [
    # Trang 5 (6 bài)
    ("Bài 27", "Đề 13", r"x \ge 0,\; x \ne 4",
     r"C = \dfrac{2\sqrt{x} + 4}{x - 4} - \dfrac{3}{2 - \sqrt{x}}",
     (2*t + 4)/(X - 4) - 3/(2 - t), 5/(t - 2), r"\dfrac{5}{\sqrt{x} - 2}",
     r"Rút gọn $\dfrac{2}{\sqrt{x}-2}$ và đổi dấu $-\dfrac{3}{2-\sqrt{x}} = +\dfrac{3}{\sqrt{x}-2} \Rightarrow C = \dfrac{5}{\sqrt{x} - 2}$."),
    ("Bài 28", "Đề 14", r"x \ge 0,\; x \ne 1",
     r"P = \dfrac{2}{\sqrt{x} + 1} + \dfrac{2}{\sqrt{x} - 1} + \dfrac{\sqrt{x} - 5}{x - 1}",
     2/(t + 1) + 2/(t - 1) + (t - 5)/(X - 1), 5/(t + 1), r"\dfrac{5}{\sqrt{x} + 1}",
     r"$P = \dfrac{5\sqrt{x} - 5}{(\sqrt{x}-1)(\sqrt{x}+1)} = \dfrac{5}{\sqrt{x} + 1}$."),
    ("Bài 29", "Đề 36", r"x \ge 0,\; x \ne 1",
     r"P = \dfrac{\sqrt{x}}{\sqrt{x} + 1} + \dfrac{1}{\sqrt{x} - 1} + \dfrac{2\sqrt{x}}{1 - x}",
     t/(t + 1) + 1/(t - 1) + 2*t/(1 - X), (t - 1)/(t + 1), r"\dfrac{\sqrt{x} - 1}{\sqrt{x} + 1}",
     r"Đổi dấu $\dfrac{2\sqrt{x}}{1 - x} = -\dfrac{2\sqrt{x}}{x - 1}$. Tử $= (\sqrt{x}-1)^2 \Rightarrow P = \dfrac{\sqrt{x} - 1}{\sqrt{x} + 1}$."),
    ("Bài 30", "Đề 53", r"x \ge 0,\; x \ne 4",
     r"B = \dfrac{1}{\sqrt{x} + 2} + \dfrac{\sqrt{x}}{2 - \sqrt{x}} + \dfrac{2x - \sqrt{x} + 2}{x - 4}",
     1/(t + 2) + t/(2 - t) + (2*X - t + 2)/(X - 4), t/(t + 2), r"\dfrac{\sqrt{x}}{\sqrt{x} + 2}",
     r"Đổi dấu $\dfrac{\sqrt{x}}{2-\sqrt{x}} = -\dfrac{\sqrt{x}}{\sqrt{x}-2}$. Tử $= x - 2\sqrt{x} = \sqrt{x}(\sqrt{x}-2) \Rightarrow B = \dfrac{\sqrt{x}}{\sqrt{x} + 2}$."),
    ("Bài 31", "Đề 08", r"x > 0,\; x \ne 4",
     r"A = \left(\dfrac{2}{\sqrt{x} - 2} - \dfrac{\sqrt{x} + 4}{x - 4}\right) : \dfrac{\sqrt{x}}{\sqrt{x} + 2}",
     (2/(t - 2) - (t + 4)/(X - 4)) / (t/(t + 2)), 1/(t - 2), r"\dfrac{1}{\sqrt{x} - 2}",
     r"$A = \dfrac{\sqrt{x}}{(\sqrt{x}-2)(\sqrt{x}+2)} \cdot \dfrac{\sqrt{x}+2}{\sqrt{x}} = \dfrac{1}{\sqrt{x} - 2}$."),
    ("Bài 32", "Đề 11", r"x \ge 0,\; x \ne 4",
     r"A = \dfrac{2}{\sqrt{x} - 2} : \left(\dfrac{\sqrt{x}}{x - 4} + \dfrac{1}{\sqrt{x} - 2}\right)",
     (2/(t - 2)) / (t/(X - 4) + 1/(t - 2)), (t + 2)/(t + 1), r"\dfrac{\sqrt{x} + 2}{\sqrt{x} + 1}",
     r"Ngoặc $= \dfrac{2(\sqrt{x}+1)}{(\sqrt{x}-2)(\sqrt{x}+2)} \Rightarrow A = \dfrac{\sqrt{x}+2}{\sqrt{x}+1}$."),
    # Trang 6 (8 bài)
    ("Bài 33", "Đề 20", r"a \ge 0,\; a \ne 1",
     r"P = \left(\dfrac{\sqrt{a} + 2}{\sqrt{a} + 1} - \dfrac{\sqrt{a} - 2}{\sqrt{a} - 1}\right) : \dfrac{1}{\sqrt{a} + 1}",
     ((t + 2)/(t + 1) - (t - 2)/(t - 1)) / (1/(t + 1)), 2*t/(t - 1), r"\dfrac{2\sqrt{a}}{\sqrt{a} - 1}",
     r"Tử ngoặc $= 2\sqrt{a} \Rightarrow P = \dfrac{2\sqrt{a}}{a - 1} \cdot (\sqrt{a}+1) = \dfrac{2\sqrt{a}}{\sqrt{a}-1}$."),
    ("Bài 34", "Đề 30", r"a > 0,\; a \ne 25",
     r"Q = \left(\dfrac{1}{\sqrt{a} + 5} + \dfrac{1}{\sqrt{a} - 5}\right) : \left(1 + \dfrac{5}{\sqrt{a} - 5}\right)",
     (1/(t + 5) + 1/(t - 5)) / (1 + 5/(t - 5)), 2/(t + 5), r"\dfrac{2}{\sqrt{a} + 5}",
     r"$Q = \dfrac{2\sqrt{a}}{(\sqrt{a}+5)(\sqrt{a}-5)} \cdot \dfrac{\sqrt{a}-5}{\sqrt{a}} = \dfrac{2}{\sqrt{a} + 5}$."),
    ("Bài 35", "Đề 31", r"x \ge 0,\; x \ne \dfrac{1}{4}",
     r"A = \left(\dfrac{1}{2\sqrt{x} + 1} + \dfrac{1}{2\sqrt{x} - 1}\right) : \dfrac{1}{1 - 4x}",
     (1/(2*t + 1) + 1/(2*t - 1)) / (1/(1 - 4*X)), -4*t, r"-4\sqrt{x}",
     r"$A = \dfrac{4\sqrt{x}}{4x - 1} \cdot \big(-(4x - 1)\big) = -4\sqrt{x}$."),
    ("Bài 36", "Đề 32", r"x \ge 0,\; x \ne 4",
     r"A = \dfrac{\sqrt{x} + 2}{\sqrt{x} - 2} \cdot \left(\dfrac{x + 4}{x - 4} - \dfrac{2}{\sqrt{x} - 2}\right)",
     ((t + 2)/(t - 2)) * ((X + 4)/(X - 4) - 2/(t - 2)), t/(t - 2), r"\dfrac{\sqrt{x}}{\sqrt{x} - 2}",
     r"Ngoặc $= \dfrac{x - 2\sqrt{x}}{(\sqrt{x}-2)(\sqrt{x}+2)} = \dfrac{\sqrt{x}}{\sqrt{x}+2} \Rightarrow A = \dfrac{\sqrt{x}}{\sqrt{x} - 2}$."),
    ("Bài 37", "Đề 33", r"x \ge 0,\; x \ne 1,\; x \ne 4",
     r"Q = \left(\dfrac{1}{\sqrt{x} + 2} + \dfrac{\sqrt{x}}{x - 4}\right) \cdot \dfrac{2\sqrt{x} + 4}{\sqrt{x} - 1}",
     (1/(t + 2) + t/(X - 4)) * ((2*t + 4)/(t - 1)), 4/(t - 2), r"\dfrac{4}{\sqrt{x} - 2}",
     r"$Q = \dfrac{2(\sqrt{x}-1)}{(\sqrt{x}-2)(\sqrt{x}+2)} \cdot \dfrac{2(\sqrt{x}+2)}{\sqrt{x}-1} = \dfrac{4}{\sqrt{x} - 2}$."),
    ("Bài 38", "Đề 37", r"a \ge 0,\; a \ne 16",
     r"P = \left(\dfrac{\sqrt{a}}{\sqrt{a} + 4} + \dfrac{4}{\sqrt{a} - 4}\right) : \dfrac{a + 16}{\sqrt{a} + 4}",
     (t/(t + 4) + 4/(t - 4)) / ((X + 16)/(t + 4)), 1/(t - 4), r"\dfrac{1}{\sqrt{a} - 4}",
     r"Tử ngoặc $= a + 16 \Rightarrow P = \dfrac{a + 16}{(\sqrt{a}+4)(\sqrt{a}-4)} \cdot \dfrac{\sqrt{a}+4}{a + 16} = \dfrac{1}{\sqrt{a} - 4}$."),
    ("Bài 39", "Đề 39", r"x \ge 0,\; x \ne 25",
     r"A = \left(\dfrac{15 - \sqrt{x}}{x - 25} + \dfrac{2}{\sqrt{x} + 5}\right) : \dfrac{\sqrt{x} + 1}{\sqrt{x} - 5}",
     ((15 - t)/(X - 25) + 2/(t + 5)) / ((t + 1)/(t - 5)), 1/(t + 1), r"\dfrac{1}{\sqrt{x} + 1}",
     r"Ngoặc $= \dfrac{\sqrt{x}+5}{(\sqrt{x}-5)(\sqrt{x}+5)} = \dfrac{1}{\sqrt{x}-5} \Rightarrow A = \dfrac{1}{\sqrt{x} + 1}$."),
    ("Bài 40", "Đề 44", r"x \ge 0,\; x \ne 25",
     r"B = \left(\dfrac{15 - \sqrt{x}}{x - 25} + \dfrac{2}{\sqrt{x} + 5}\right) : \dfrac{\sqrt{x} + 3}{\sqrt{x} - 5}",
     ((15 - t)/(X - 25) + 2/(t + 5)) / ((t + 3)/(t - 5)), 1/(t + 3), r"\dfrac{1}{\sqrt{x} + 3}",
     r"Tương tự Bài 39: ngoặc $= \dfrac{1}{\sqrt{x} - 5} \Rightarrow B = \dfrac{1}{\sqrt{x} + 3}$."),
]

# =============================================================================
# DẠNG 4: BIỂU THỨC TỔNG HỢP CHUẨN ĐỀ THI VÀO LỚP 10 (2 VD + 12 BT = 14 bài -> 2 trang)
# =============================================================================
DANG4_VD1 = (
    "Ví dụ 4", "Đề 01",
    r"x > 0,\; x \ne 1",
    r"B = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 1} - \dfrac{1}{x - \sqrt{x}}\right) : \left(\dfrac{1}{\sqrt{x} + 1} + \dfrac{2}{x - 1}\right)",
    (t/(t - 1) - 1/(X - t)) / (1/(t + 1) + 2/(X - 1)),
    (X - 1)/t, r"\dfrac{x - 1}{\sqrt{x}}",
    r"$B = \dfrac{\sqrt{x} + 1}{\sqrt{x}} : \dfrac{1}{\sqrt{x} - 1} = \dfrac{x - 1}{\sqrt{x}}$."
)

DANG4_VD2 = (
    "Ví dụ 5", "Đề 02",
    r"x \ge 0,\; x \ne 1",
    r"A = \left(\dfrac{\sqrt{x} - 1}{\sqrt{x} + 1} - \dfrac{\sqrt{x} + 1}{\sqrt{x} - 1} - \dfrac{4x}{x - 1}\right) \cdot \dfrac{2(\sqrt{x} - 1)}{\sqrt{x} + 4}",
    ((t - 1)/(t + 1) - (t + 1)/(t - 1) - 4*X/(X - 1)) * (2*(t - 1)/(t + 4)),
    -8*t/(t + 4), r"\dfrac{-8\sqrt{x}}{\sqrt{x} + 4}",
    r"$A = \dfrac{-4\sqrt{x}(\sqrt{x} + 1)}{(\sqrt{x} - 1)(\sqrt{x} + 1)} \cdot \dfrac{2(\sqrt{x} - 1)}{\sqrt{x} + 4} = \dfrac{-8\sqrt{x}}{\sqrt{x} + 4}$."
)

DANG4_BT = [
    # Trang 7 (6 bài)
    ("Bài 41", "Đề 48", r"x \ge 0,\; x \ne 4,\; x \ne 9",
     r"P = \left(\dfrac{3\sqrt{x} + 6}{x - 4} + \dfrac{\sqrt{x}}{\sqrt{x} - 2}\right) \cdot \dfrac{\sqrt{x} - 3}{x - 9}",
     ((3*t + 6)/(X - 4) + t/(t - 2)) * ((t - 3)/(X - 9)), 1/(t - 2), r"\dfrac{1}{\sqrt{x} - 2}",
     r"Rút gọn phân thức đầu thành $\dfrac{3}{\sqrt{x}-2}$. Do đó $P = \dfrac{\sqrt{x}+3}{\sqrt{x}-2} \cdot \dfrac{1}{\sqrt{x}+3} = \dfrac{1}{\sqrt{x} - 2}$."),
    ("Bài 42", "Đề 55", r"x \ge 0,\; x \ne 9",
     r"B = \left(\dfrac{2\sqrt{x} + 3}{x - 9} - \dfrac{1}{\sqrt{x} + 3}\right) : \dfrac{\sqrt{x} + 6}{\sqrt{x} + 3}",
     ((2*t + 3)/(X - 9) - 1/(t + 3)) / ((t + 6)/(t + 3)), 1/(t - 3), r"\dfrac{1}{\sqrt{x} - 3}",
     r"Tử ngoặc $= \sqrt{x} + 6 \Rightarrow B = \dfrac{\sqrt{x}+6}{(\sqrt{x}-3)(\sqrt{x}+3)} \cdot \dfrac{\sqrt{x}+3}{\sqrt{x}+6} = \dfrac{1}{\sqrt{x} - 3}$."),
    ("Bài 43", "Đề 21", r"x > 0,\; x \ne 9",
     r"A = \left(\dfrac{\sqrt{x}}{x - 3\sqrt{x}} - \dfrac{1}{\sqrt{x} + 3}\right) : \dfrac{3\sqrt{x}}{x - 9}",
     (t/(X - 3*t) - 1/(t + 3)) / (3*t/(X - 9)), 2/t, r"\dfrac{2}{\sqrt{x}}",
     r"Rút gọn phân thức đầu thành $\dfrac{1}{\sqrt{x}-3}$. Khi đó $A = \dfrac{6}{x - 9} \cdot \dfrac{x - 9}{3\sqrt{x}} = \dfrac{2}{\sqrt{x}}$."),
    ("Bài 44", "Đề 22", r"a > 0,\; a \ne 9",
     r"Q = \left(\dfrac{1}{\sqrt{a} + 3} - \dfrac{\sqrt{a}}{3\sqrt{a} - a}\right) \cdot \left(\sqrt{a} - \dfrac{9}{\sqrt{a}}\right)",
     (1/(t + 3) - t/(3*t - X)) * (t - 9/t), sp.Integer(2), r"2",
     r"Rút gọn $-\dfrac{\sqrt{a}}{\sqrt{a}(3-\sqrt{a})} = +\dfrac{1}{\sqrt{a}-3}$. Suy ra $Q = \dfrac{2\sqrt{a}}{a - 9} \cdot \dfrac{a - 9}{\sqrt{a}} = 2$."),
    ("Bài 45", "Đề 24", r"x > 0,\; x \ne 4",
     r"B = \left(\dfrac{\sqrt{x}}{x - 2\sqrt{x}} + \dfrac{x + 2\sqrt{x}}{x - 4}\right) : \left(1 + \dfrac{1}{\sqrt{x}}\right)",
     (t/(X - 2*t) + (X + 2*t)/(X - 4)) / (1 + 1/t), t/(t - 2), r"\dfrac{\sqrt{x}}{\sqrt{x} - 2}",
     r"Ngoặc 1 $= \dfrac{1}{\sqrt{x}-2} + \dfrac{\sqrt{x}}{\sqrt{x}-2} = \dfrac{\sqrt{x}+1}{\sqrt{x}-2} \Rightarrow B = \dfrac{\sqrt{x}}{\sqrt{x} - 2}$."),
    ("Bài 46", "Đề 42", r"x > 0,\; x \ne 4",
     r"B = \left(\dfrac{x - 6}{x + 3\sqrt{x}} + \dfrac{1}{\sqrt{x} + 3}\right)\left(1 - \dfrac{1}{\sqrt{x} - 2}\right)",
     ((X - 6)/(X + 3*t) + 1/(t + 3)) * (1 - 1/(t - 2)), (t - 3)/t, r"\dfrac{\sqrt{x} - 3}{\sqrt{x}}",
     r"Ngoặc 1 $= \dfrac{(\sqrt{x}-2)(\sqrt{x}+3)}{\sqrt{x}(\sqrt{x}+3)} = \dfrac{\sqrt{x}-2}{\sqrt{x}}$, ngoặc 2 $= \dfrac{\sqrt{x}-3}{\sqrt{x}-2} \Rightarrow B = \dfrac{\sqrt{x} - 3}{\sqrt{x}}$."),
    # Trang 8 (6 bài)
    ("Bài 47", "Đề 46", r"x > 0,\; x \ne 1",
     r"P = \left(\dfrac{\sqrt{x} - 3}{x - 1} + \dfrac{1}{x - \sqrt{x}}\right) : \left(1 - \dfrac{1}{\sqrt{x}}\right)",
     ((t - 3)/(X - 1) + 1/(X - t)) / (1 - 1/t), 1/(t + 1), r"\dfrac{1}{\sqrt{x} + 1}",
     r"Tử ngoặc 1 $= (\sqrt{x}-1)^2 \Rightarrow P = \dfrac{(\sqrt{x}-1)^2}{\sqrt{x}(\sqrt{x}-1)(\sqrt{x}+1)} \cdot \dfrac{\sqrt{x}}{\sqrt{x}-1} = \dfrac{1}{\sqrt{x} + 1}$."),
    ("Bài 48", "Đề 51", r"x > 0,\; x \ne 4",
     r"P = \left(\dfrac{\sqrt{x} + 2}{x - 4} + \dfrac{2}{x - 2\sqrt{x}}\right) : \dfrac{\sqrt{x} + 2}{\sqrt{x} - 2}",
     ((t + 2)/(X - 4) + 2/(X - 2*t)) / ((t + 2)/(t - 2)), 1/t, r"\dfrac{1}{\sqrt{x}}",
     r"Rút gọn phân thức đầu thành $\dfrac{1}{\sqrt{x}-2}$. Ngoặc $= \dfrac{\sqrt{x}+2}{\sqrt{x}(\sqrt{x}-2)} \Rightarrow P = \dfrac{1}{\sqrt{x}}$."),
    ("Bài 49", "Đề 50", r"x > 0,\; x \ne 4",
     r"A = \left(\dfrac{1}{x - 4} + \dfrac{1}{x + 4\sqrt{x} + 4}\right) \cdot \dfrac{x + 2\sqrt{x}}{\sqrt{x}}",
     (1/(X - 4) + 1/(X + 4*t + 4)) * ((X + 2*t)/t), 2*t/(X - 4), r"\dfrac{2\sqrt{x}}{x - 4}",
     r"MTC $= (\sqrt{x}-2)(\sqrt{x}+2)^2$, tử $= 2\sqrt{x}$, ngoài ngoặc $= \sqrt{x}+2 \Rightarrow A = \dfrac{2\sqrt{x}}{x - 4}$."),
    ("Bài 50", "Đề 05*", r"x \ge 0,\; x \ne 1",
     r"P = \left(\dfrac{7 - \sqrt{x}}{x - 1} + \dfrac{3}{\sqrt{x} + 1}\right) : \dfrac{\sqrt{x} + 2}{\sqrt{x} - 1}",
     ((7 - t)/(X - 1) + 3/(t + 1)) / ((t + 2)/(t - 1)), 2/(t + 1), r"\dfrac{2}{\sqrt{x} + 1}",
     r"Tử ngoặc $= 2(\sqrt{x} + 2) \Rightarrow P = \dfrac{2(\sqrt{x}+2)}{(\sqrt{x}-1)(\sqrt{x}+1)} \cdot \dfrac{\sqrt{x}-1}{\sqrt{x}+2} = \dfrac{2}{\sqrt{x} + 1}$. *(Đề 05 gốc gõ nhầm dấu ``$\cdot$'' thành ``$:$'')*"),
    ("Bài 51", "Đề 10", r"x > 0,\; x \ne 1",
     r"Q = \left(\dfrac{\sqrt{x} + 2}{x + 2\sqrt{x} + 1} - \dfrac{\sqrt{x} - 2}{x - 1}\right) \cdot \dfrac{\sqrt{x} + 1}{\sqrt{x}}",
     ((t + 2)/(X + 2*t + 1) - (t - 2)/(X - 1)) * ((t + 1)/t), 2/(X - 1), r"\dfrac{2}{x - 1}",
     r"MTC $= (\sqrt{x}-1)(\sqrt{x}+1)^2$, tử $= 2\sqrt{x} \Rightarrow Q = \dfrac{2\sqrt{x}}{(\sqrt{x}-1)(\sqrt{x}+1)^2} \cdot \dfrac{\sqrt{x}+1}{\sqrt{x}} = \dfrac{2}{x - 1}$."),
    ("Bài 52", "Đề 49", r"a \ge 0,\; a \ne 1",
     r"M = \left(\dfrac{\sqrt{a}}{\sqrt{a} + 1} - \dfrac{\sqrt{a}}{\sqrt{a} - 1} + \dfrac{2\sqrt{a} - 4}{a - 1}\right) : \dfrac{1}{\sqrt{a} + 1}",
     (t/(t + 1) - t/(t - 1) + (2*t - 4)/(X - 1)) / (1/(t + 1)), -4/(t - 1), r"\dfrac{-4}{\sqrt{a} - 1}",
     r"Tử ngoặc $= -4 \Rightarrow M = \dfrac{-4}{(\sqrt{a}-1)(\sqrt{a}+1)} \cdot (\sqrt{a}+1) = \dfrac{-4}{\sqrt{a} - 1}$."),
]

# =============================================================================
# DẠNG 5: NÂNG CAO — MẪU LẬP PHƯƠNG x*sqrt(x) +- k^3 & TAM THỨC BẬC HAI (2 VD + 10 BT = 12 bài -> 2 trang)
# =============================================================================
DANG5_VD1 = (
    "Ví dụ 6", "Mở rộng",
    r"x \ge 0,\; x \ne 1",
    r"P = \dfrac{x\sqrt{x} - 1}{\sqrt{x} - 1} - \dfrac{x\sqrt{x} + 1}{\sqrt{x} + 1}",
    (t**3 - 1)/(t - 1) - (t**3 + 1)/(t + 1),
    2*t, r"2\sqrt{x}",
    r"Phân tích $x\sqrt{x}\mp 1 = (\sqrt{x}\mp 1)(x\pm\sqrt{x}+1) \Rightarrow P = (x+\sqrt{x}+1)-(x-\sqrt{x}+1) = 2\sqrt{x}$."
)

DANG5_VD2 = (
    "Ví dụ 7", "Mở rộng",
    r"x \ge 0,\; x \ne 1,\; x \ne 4",
    r"P = \dfrac{\sqrt{x}}{\sqrt{x} - 1} + \dfrac{2}{\sqrt{x} - 2} - \dfrac{2\sqrt{x} - 3}{x - 3\sqrt{x} + 2}",
    t/(t - 1) + 2/(t - 2) - (2*t - 3)/(X - 3*t + 2),
    (t - 1)/(t - 2), r"\dfrac{\sqrt{x} - 1}{\sqrt{x} - 2}",
    r"Tách $x-3\sqrt{x}+2=(\sqrt{x}-1)(\sqrt{x}-2)$. Tử $= (\sqrt{x}-1)^2 \Rightarrow P = \dfrac{\sqrt{x}-1}{\sqrt{x}-2}$."
)

DANG5_BT = [
    # Trang 9: 6 bài mẫu lập phương x*sqrt(x) +- k^3
    ("Bài 53", "Mở rộng", r"x > 0,\; x \ne 1",
     r"P = \left(\dfrac{x\sqrt{x} - 1}{x - \sqrt{x}} + \dfrac{x\sqrt{x} + 1}{x + \sqrt{x}}\right) : \dfrac{x + 1}{x - 1}",
     ((t**3 - 1)/(X - t) + (t**3 + 1)/(X + t)) / ((X + 1)/(X - 1)), 2*(X - 1)/t, r"\dfrac{2(x - 1)}{\sqrt{x}}",
     r"Rút gọn từng phân thức trong ngoặc: $\dfrac{x+\sqrt{x}+1}{\sqrt{x}} + \dfrac{x-\sqrt{x}+1}{\sqrt{x}} = \dfrac{2(x+1)}{\sqrt{x}}$. Nhân nghịch đảo $\dfrac{x-1}{x+1}$ được $P = \dfrac{2(x - 1)}{\sqrt{x}}$."),
    ("Bài 54", "Mở rộng", r"x \ge 0,\; x \ne 1",
     r"P = \left(\dfrac{2}{\sqrt{x} - 1} - \dfrac{\sqrt{x} + 4}{x + \sqrt{x} + 1} - \dfrac{6}{x\sqrt{x} - 1}\right) \cdot \dfrac{x + \sqrt{x} + 1}{\sqrt{x} + 1}",
     (2/(t - 1) - (t + 4)/(X + t + 1) - 6/(t**3 - 1)) * (X + t + 1)/(t + 1), t/(t + 1), r"\dfrac{\sqrt{x}}{\sqrt{x} + 1}",
     r"MTC $= x\sqrt{x}-1 = (\sqrt{x}-1)(x+\sqrt{x}+1)$. Tử ngoặc $= 2(x+\sqrt{x}+1)-(\sqrt{x}+4)(\sqrt{x}-1)-6 = \sqrt{x}(\sqrt{x}-1)$. Ngoặc $= \dfrac{\sqrt{x}}{x+\sqrt{x}+1} \Rightarrow P = \dfrac{\sqrt{x}}{\sqrt{x} + 1}$."),
    ("Bài 55", "Mở rộng", r"x \ge 0",
     r"P = \left(\dfrac{2}{\sqrt{x} + 1} - \dfrac{\sqrt{x} - 4}{x - \sqrt{x} + 1} - \dfrac{6}{x\sqrt{x} + 1}\right) : \dfrac{\sqrt{x} + 2}{x - \sqrt{x} + 1}",
     (2/(t + 1) - (t - 4)/(X - t + 1) - 6/(t**3 + 1)) / ((t + 2)/(X - t + 1)), t/(t + 2), r"\dfrac{\sqrt{x}}{\sqrt{x} + 2}",
     r"MTC $= x\sqrt{x}+1 = (\sqrt{x}+1)(x-\sqrt{x}+1)$. Tử ngoặc $= 2(x-\sqrt{x}+1)-(\sqrt{x}-4)(\sqrt{x}+1)-6 = \sqrt{x}(\sqrt{x}+1)$. Ngoặc $= \dfrac{\sqrt{x}}{x-\sqrt{x}+1} \Rightarrow P = \dfrac{\sqrt{x}}{\sqrt{x} + 2}$."),
    ("Bài 56", "Mở rộng", r"x \ge 0,\; x \ne 4",
     r"A = \dfrac{1}{\sqrt{x} - 2} - \dfrac{\sqrt{x} - 2}{x + 2\sqrt{x} + 4} - \dfrac{12}{x\sqrt{x} - 8}",
     1/(t - 2) - (t - 2)/(X + 2*t + 4) - 12/(t**3 - 8), 6/(X + 2*t + 4), r"\dfrac{6}{x + 2\sqrt{x} + 4}",
     r"MTC $= x\sqrt{x}-8 = (\sqrt{x}-2)(x+2\sqrt{x}+4)$. Tử $= (x+2\sqrt{x}+4)-(\sqrt{x}-2)^2-12 = 6(\sqrt{x}-2) \Rightarrow A = \dfrac{6}{x + 2\sqrt{x} + 4}$."),
    ("Bài 57", "Mở rộng", r"x \ge 0",
     r"A = \dfrac{1}{\sqrt{x} + 2} + \dfrac{\sqrt{x} + 4}{x - 2\sqrt{x} + 4} - \dfrac{12}{x\sqrt{x} + 8}",
     1/(t + 2) + (t + 4)/(X - 2*t + 4) - 12/(t**3 + 8), 2*t/(X - 2*t + 4), r"\dfrac{2\sqrt{x}}{x - 2\sqrt{x} + 4}",
     r"MTC $= x\sqrt{x}+8 = (\sqrt{x}+2)(x-2\sqrt{x}+4)$. Tử $= (x-2\sqrt{x}+4)+(\sqrt{x}+4)(\sqrt{x}+2)-12 = 2\sqrt{x}(\sqrt{x}+2) \Rightarrow A = \dfrac{2\sqrt{x}}{x - 2\sqrt{x} + 4}$."),
    ("Bài 58", "Mở rộng", r"x \ge 0,\; x \ne 9",
     r"A = \dfrac{1}{\sqrt{x} - 3} - \dfrac{\sqrt{x} + 3}{x + 3\sqrt{x} + 9} - \dfrac{27}{x\sqrt{x} - 27}",
     1/(t - 3) - (t + 3)/(X + 3*t + 9) - 27/(t**3 - 27), 3/(X + 3*t + 9), r"\dfrac{3}{x + 3\sqrt{x} + 9}",
     r"MTC $= x\sqrt{x}-27 = (\sqrt{x}-3)(x+3\sqrt{x}+9)$. Tử $= (x+3\sqrt{x}+9)-(x-9)-27 = 3(\sqrt{x}-3) \Rightarrow A = \dfrac{3}{x + 3\sqrt{x} + 9}$."),
    # Trang 10: 4 bài mẫu tam thức bậc hai x + b*sqrt(x) + c
    ("Bài 59", "Mở rộng", r"x \ge 0,\; x \ne 4,\; x \ne 9",
     r"P = \left(\dfrac{\sqrt{x} + 1}{\sqrt{x} - 3} - \dfrac{\sqrt{x}}{\sqrt{x} - 2} + \dfrac{\sqrt{x} - 4}{x - 5\sqrt{x} + 6}\right) : \dfrac{3}{\sqrt{x} + 2}",
     ((t + 1)/(t - 3) - t/(t - 2) + (t - 4)/(X - 5*t + 6)) / (3/(t + 2)), (t + 2)/(t - 3), r"\dfrac{\sqrt{x} + 2}{\sqrt{x} - 3}",
     r"Tách $x-5\sqrt{x}+6=(\sqrt{x}-2)(\sqrt{x}-3)$. Tử ngoặc $= 3(\sqrt{x}-2) \Rightarrow$ ngoặc $= \dfrac{3}{\sqrt{x}-3} \Rightarrow P = \dfrac{\sqrt{x} + 2}{\sqrt{x} - 3}$."),
    ("Bài 60", "Mở rộng", r"x \ge 0,\; x \ne 4",
     r"P = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 2} + \dfrac{3}{\sqrt{x} + 1} - \dfrac{\sqrt{x} - 8}{x - \sqrt{x} - 2}\right) : \dfrac{\sqrt{x} + 2}{\sqrt{x} + 1}",
     (t/(t - 2) + 3/(t + 1) - (t - 8)/(X - t - 2)) / ((t + 2)/(t + 1)), (t + 1)/(t - 2), r"\dfrac{\sqrt{x} + 1}{\sqrt{x} - 2}",
     r"Tách $x-\sqrt{x}-2=(\sqrt{x}-2)(\sqrt{x}+1)$. Tử ngoặc $= (\sqrt{x}+1)(\sqrt{x}+2) \Rightarrow$ ngoặc $= \dfrac{\sqrt{x}+2}{\sqrt{x}-2} \Rightarrow P = \dfrac{\sqrt{x} + 1}{\sqrt{x} - 2}$."),
    ("Bài 61", "Mở rộng", r"x \ge 0,\; x \ne 4",
     r"P = \dfrac{2\sqrt{x}}{\sqrt{x} + 3} + \dfrac{\sqrt{x} + 1}{\sqrt{x} - 2} - \dfrac{6\sqrt{x} + 3}{x + \sqrt{x} - 6}",
     2*t/(t + 3) + (t + 1)/(t - 2) - (6*t + 3)/(X + t - 6), 3*t/(t + 3), r"\dfrac{3\sqrt{x}}{\sqrt{x} + 3}",
     r"Tách $x+\sqrt{x}-6=(\sqrt{x}-2)(\sqrt{x}+3)$. Tử $= 3x-6\sqrt{x} = 3\sqrt{x}(\sqrt{x}-2) \Rightarrow P = \dfrac{3\sqrt{x}}{\sqrt{x} + 3}$."),
    ("Bài 62", "Mở rộng", r"x \ge 0,\; x \ne 1,\; x \ne 9",
     r"P = \dfrac{\sqrt{x} + 2}{\sqrt{x} - 3} + \dfrac{\sqrt{x} - 2}{\sqrt{x} - 1} - \dfrac{\sqrt{x} + 7}{x - 4\sqrt{x} + 3}",
     (t + 2)/(t - 3) + (t - 2)/(t - 1) - (t + 7)/(X - 4*t + 3), (2*t + 1)/(t - 1), r"\dfrac{2\sqrt{x} + 1}{\sqrt{x} - 1}",
     r"Tách $x-4\sqrt{x}+3=(\sqrt{x}-1)(\sqrt{x}-3)$. Tử $= 2x-5\sqrt{x}-3 = (\sqrt{x}-3)(2\sqrt{x}+1) \Rightarrow P = \dfrac{2\sqrt{x} + 1}{\sqrt{x} - 1}$."),
]

def verify_all():
    alg_all = (
        [DANG1_VD] + DANG1_BT
        + [DANG2_VD] + DANG2_BT
        + [DANG3_VD] + DANG3_BT
        + [DANG4_VD1, DANG4_VD2] + DANG4_BT
        + [DANG5_VD1, DANG5_VD2] + DANG5_BT
    )
    for item in alg_all:
        lbl, src, cond, expr_tex, s_expr, ans_s, ans_tex = item[:7]
        diff = sp.simplify(sp.cancel(s_expr - ans_s))
        assert diff == 0, f"MISMATCH in {lbl} ({src}): got {sp.cancel(s_expr)}, expected {ans_s}"
    print(f"ALL VERIFIED 100%! Total = {len(alg_all)} problems (7 VD + 62 BT: 49 from 55DE + 20 from API)")

if __name__ == "__main__":
    verify_all()
