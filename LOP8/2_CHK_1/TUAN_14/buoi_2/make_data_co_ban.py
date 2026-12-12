# -*- coding: utf-8 -*-
import json
import os
import sympy as sp

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

PARAMS = [
    ("101", 2, 3, 4, 3, 2),
    ("102", 3, 4, 5, 4, 3),
    ("103", 2, 4, 5, 5, 4),
    ("104", 3, 5, 6, 6, 5),
]

x, y = sp.symbols('x y')

def fmt_linear_term(coef, var="x"):
    if coef == 1:
        return f"+ {var}"
    if coef == -1:
        return f"- {var}"
    if coef > 0:
        return f"+ {coef}{var}"
    return f"- {-coef}{var}"

def build_code(code, a, b, c, k, m):
    # --- BAI 1 (10 cau: Phan tich da thuc thanh nhan tu) ---
    q1 = {
        "a": rf"${k}x^2 - {k*b}x$",
        "b": rf"${m}x^2y + {m}xy^2$",
        "c": rf"${k}x^2 - {k*c*c}$",
        "d": rf"$x(x - {a}) + {b}({a} - x)$",
        "e": rf"$x^2 + {a}x + {b}x + {a*b}$",
        "f": rf"$x^2 - {2*c}x + {c*c} - y^2$",
        "g": rf"$x^2 - y^2 + {k}x - {k}y$",
        "h": rf"$x^3 - {a**3}$",
        "i": rf"$x^2 - {a+c}x + {a*c}$",
        "j": rf"$x^2 {fmt_linear_term(b - a)} - {a*b}$",
    }
    a1 = {
        "a": (rf"${k}x(x - {b})$", k*x*(x - b), k*x**2 - k*b*x),
        "b": (rf"${m}xy(x + y)$", m*x*y*(x + y), m*x**2*y + m*x*y**2),
        "c": (rf"${k}(x - {c})(x + {c})$", k*(x - c)*(x + c), k*x**2 - k*c**2),
        "d": (rf"$(x - {a})(x - {b})$", (x - a)*(x - b), x*(x - a) + b*(a - x)),
        "e": (rf"$(x + {a})(x + {b})$", (x + a)*(x + b), x**2 + a*x + b*x + a*b),
        "f": (rf"$(x - {c} - y)(x - {c} + y)$", (x - c - y)*(x - c + y), x**2 - 2*c*x + c**2 - y**2),
        "g": (rf"$(x - y)(x + y + {k})$", (x - y)*(x + y + k), x**2 - y**2 + k*x - k*y),
        "h": (rf"$(x - {a})(x^2 + {a}x + {a*a})$", (x - a)*(x**2 + a*x + a**2), x**3 - a**3),
        "i": (rf"$(x - {a})(x - {c})$", (x - a)*(x - c), x**2 - (a + c)*x + a*c),
        "j": (rf"$(x + {b})(x - {a})$", (x + b)*(x - a), x**2 + (b - a)*x - a*b),
    }

    # --- BAI 2 (10 cau: Rut gon bieu thuc da thuc va phan thuc) ---
    q2 = {
        "a": rf"$(x + {a})^2 - (x - {a})(x + {a})$",
        "b": rf"$(x - {b})^2 + (x + {b})^2 - 2x^2$",
        "c": rf"$(x + {a})(x^2 - {a}x + {a*a}) - x^3$",
        "d": rf"$\dfrac{{x^2 - {b*b}}}{{x^2 + {2*b}x + {b*b}}}$",
        "e": rf"$\dfrac{{{k}x - {k*b}}}{{x^2 - {b*b}}}$",
        "f": rf"$\dfrac{{{k}x}}{{x - {a}}} - \dfrac{{{k*a}}}{{x - {a}}}$",
        "g": rf"$\dfrac{{x^2}}{{x - {b}}} + \dfrac{{{b*b}}}{{{b} - x}}$",
        "h": rf"$\dfrac{{1}}{{x - {c}}} - \dfrac{{{2*c}}}{{x^2 - {c*c}}}$",
        "i": rf"$\dfrac{{x^2 - {b*b}}}{{{m}x + {m*a}}} \cdot \dfrac{{x + {a}}}{{x - {b}}}$",
        "j": rf"$\dfrac{{x^2 + {2*a}x + {a*a}}}{{x - {c}}} : \dfrac{{x + {a}}}{{x^2 - {c*c}}}$",
    }
    a2 = {
        "a": (rf"${2*a}x + {2*a*a}$", 2*a*x + 2*a**2, (x + a)**2 - (x - a)*(x + a)),
        "b": (rf"${2*b*b}$", sp.Integer(2*b**2), (x - b)**2 + (x + b)**2 - 2*x**2),
        "c": (rf"${a**3}$", sp.Integer(a**3), (x + a)*(x**2 - a*x + a**2) - x**3),
        "d": (rf"$\dfrac{{x - {b}}}{{x + {b}}}$", (x - b)/(x + b), (x**2 - b**2)/(x**2 + 2*b*x + b**2)),
        "e": (rf"$\dfrac{{{k}}}{{x + {b}}}$", k/(x + b), (k*x - k*b)/(x**2 - b**2)),
        "f": (rf"${k}$", sp.Integer(k), k*x/(x - a) - k*a/(x - a)),
        "g": (rf"$x + {b}$", x + b, x**2/(x - b) + b**2/(b - x)),
        "h": (rf"$\dfrac{{1}}{{x + {c}}}$", 1/(x + c), 1/(x - c) - 2*c/(x**2 - c**2)),
        "i": (rf"$\dfrac{{x + {b}}}{{{m}}}$", (x + b)/m, ((x**2 - b**2)/(m*x + m*a)) * ((x + a)/(x - b))),
        "j": (rf"$(x + {a})(x + {c})$", (x + a)*(x + c), ((x**2 + 2*a*x + a**2)/(x - c)) / ((x + a)/(x**2 - c**2))),
    }

    for part_name, ans_dict in [("B1", a1), ("B2", a2)]:
        for key, (_, expected, expr) in ans_dict.items():
            diff = sp.simplify(sp.expand(expr) - sp.expand(expected)) if part_name == "B1" else sp.simplify(expr - expected)
            if diff != 0:
                raise ValueError(f"SymPy mismatch in Code {code} {part_name}-{key}: {diff}")

    return {
        "q1": q1,
        "q2": q2,
        "a1": {k_: v_[0] for k_, v_ in a1.items()},
        "a2": {k_: v_[0] for k_, v_ in a2.items()},
    }

def main():
    codes = {}
    for code, a, b, c, k, m in PARAMS:
        codes[code] = build_code(code, a, b, c, k, m)
    print("SymPy verified ALL 80 expressions across 4 codes with 0 mismatches!")

    data = {
        "base_filename": "Phieu_Ren_Luyen_Co_Ban_Tuan_14_Buoi_02",
        "footer_text": "TOÁN 8 - TUẦN 14 - BUỔI 2",
        "codes": codes,
    }
    json_path = os.path.join(CUR_DIR, "data_de_co_ban.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("Wrote", json_path)

    md = [
        "# ĐÁP ÁN CHI TIẾT -- PHIẾU RÈN LUYỆN CƠ BẢN TOÁN 8 TUẦN 14 BUỔI 02",
        "## Chuyên đề: Phân tích đa thức thành nhân tử & Rút gọn biểu thức (Full Câu 11 -- Ôn tập Cuối HK1)",
        "",
        "### I. BẢNG ĐÁP ÁN BÀI 1 -- PHÂN TÍCH ĐA THỨC THÀNH NHÂN TỬ (5,0 điểm -- 0,5đ/câu)",
        "",
        "| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 | Mã đề 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ]
    for key in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]:
        row = [f"**{key})**"] + [codes[c]["a1"][key] for c in ["101", "102", "103", "104"]]
        md.append("| " + " | ".join(row) + " |")

    md.extend([
        "",
        "### II. BẢNG ĐÁP ÁN BÀI 2 -- RÚT GỌN BIỂU THỨC (5,0 điểm -- 0,5đ/câu)",
        "",
        "| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 | Mã đề 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ])
    for key in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]:
        row = [f"**{key})**"] + [codes[c]["a2"][key] for c in ["101", "102", "103", "104"]]
        md.append("| " + " | ".join(row) + " |")

    md.extend([
        "",
        "---",
        "",
        "### III. HƯỚNG DẪN CHẤM NHANH (BAREM 0,5 ĐIỂM/CÂU)",
        "- **Bài 1 (a–j):** Đặt đúng nhân tử chung / nhóm đúng hạng tử hoặc tách đúng hạng tử (0,25đ); đưa về tích tối giản cuối cùng (0,25đ).",
        "- **Bài 2 (a–j):** Khai triển đúng hằng đẳng thức / phân tích đúng tử-mẫu hoặc quy đồng đúng (0,25đ); rút gọn đến kết quả tối giản cuối cùng (0,25đ).",
        "",
    ])
    md_path = os.path.join(CUR_DIR, "DAP_AN_CO_BAN.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print("Wrote", md_path)

if __name__ == "__main__":
    main()
