# -*- coding: utf-8 -*-
import json
import os
import sympy as sp

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

PARAMS = [
    ("101", 1, 2, 3, 2, 3),
    ("102", 2, 3, 4, 3, 4),
    ("103", 3, 4, 5, 4, 5),
    ("104", 4, 5, 6, 5, 6),
]

x = sp.Symbol('x')

def build_code(code, a, b, c, k, m):
    # --- BAI 1 (10 cau: cong, tru, nhan, chia phan thuc co ban) ---
    q1 = {
        "a": rf"$\dfrac{{{k+1}x + {a+1}}}{{x + {a}}} - \dfrac{{{k}x + 1}}{{x + {a}}}$",
        "b": rf"$\dfrac{{x + {a}}}{{x + {b}}} + \dfrac{{x + {2*b-a}}}{{x + {b}}}$",
        "c": rf"$\dfrac{{1}}{{x - {b}}} - \dfrac{{{2*b}}}{{x^2 - {b*b}}}$",
        "d": rf"$\dfrac{{1}}{{x + {b}}} + \dfrac{{{2*b}}}{{x^2 - {b*b}}}$",
        "e": rf"$\dfrac{{1}}{{x}} + \dfrac{{{b}}}{{x^2 - {b}x}}$",
        "f": rf"$\dfrac{{x^2 - {c*c}}}{{{k}x + {k*b}}} \cdot \dfrac{{x + {b}}}{{x - {c}}}$",
        "g": rf"$\dfrac{{x^2 + {2*a}x + {a*a}}}{{x - {b}}} \cdot \dfrac{{x^2 - {b*b}}}{{x + {a}}}$",
        "h": rf"$\dfrac{{{m}x - {m*b}}}{{x^2 - {a*a}}} : \dfrac{{x - {b}}}{{x + {a}}}$",
        "i": rf"$\dfrac{{x^2 - {b*b}}}{{{k}x}} : \dfrac{{{b} - x}}{{{k}}}$",
        "j": rf"$\dfrac{{x^2 - {c}x}}{{x + {a}}} : \dfrac{{x - {c}}}{{x^2 - {a*a}}}$",
    }
    a1 = {
        "a": (r"$1$", sp.Integer(1), ((k+1)*x + a + 1)/(x + a) - (k*x + 1)/(x + a)),
        "b": (r"$2$", sp.Integer(2), (x + a)/(x + b) + (x + 2*b - a)/(x + b)),
        "c": (rf"$\dfrac{{1}}{{x + {b}}}$", 1/(x + b), 1/(x - b) - 2*b/(x**2 - b**2)),
        "d": (rf"$\dfrac{{1}}{{x - {b}}}$", 1/(x - b), 1/(x + b) + 2*b/(x**2 - b**2)),
        "e": (rf"$\dfrac{{1}}{{x - {b}}}$", 1/(x - b), 1/x + b/(x**2 - b*x)),
        "f": (rf"$\dfrac{{x + {c}}}{{{k}}}$", (x + c)/k, ((x**2 - c**2)/(k*x + k*b)) * ((x + b)/(x - c))),
        "g": (rf"$(x + {a})(x + {b})$", (x + a)*(x + b), ((x**2 + 2*a*x + a**2)/(x - b)) * ((x**2 - b**2)/(x + a))),
        "h": (rf"$\dfrac{{{m}}}{{x - {a}}}$", m/(x - a), ((m*x - m*b)/(x**2 - a**2)) / ((x - b)/(x + a))),
        "i": (rf"$-\dfrac{{x + {b}}}{{x}}$", -(x + b)/x, ((x**2 - b**2)/(k*x)) / ((b - x)/k)),
        "j": (rf"$x(x - {a})$", x*(x - a), ((x**2 - c*x)/(x + a)) / ((x - c)/(x**2 - a**2))),
    }

    # --- BAI 2 (10 cau: phoi hop co ngoac rut gon bieu thuc) ---
    q2 = {
        "a": rf"$\left(\dfrac{{1}}{{x - {a}}} + \dfrac{{1}}{{x + {a}}}\right) \cdot \dfrac{{x^2 - {a*a}}}{{x}}$",
        "b": rf"$\left(\dfrac{{1}}{{x - {b}}} - \dfrac{{1}}{{x + {b}}}\right) \cdot \dfrac{{x^2 - {b*b}}}{{2}}$",
        "c": rf"$\left(\dfrac{{x}}{{x - {b}}} - \dfrac{{{b*b}}}{{x^2 - {b}x}}\right) : \dfrac{{x + {b}}}{{x}}$",
        "d": rf"$\left(\dfrac{{x}}{{x + {a}}} + \dfrac{{{a}}}{{x - {a}}}\right) \cdot \dfrac{{x^2 - {a*a}}}{{x^2 + {a*a}}}$",
        "e": rf"$\left(1 + \dfrac{{{b}}}{{x - {b}}}\right) \cdot \dfrac{{x^2 - {b*b}}}{{x}}$",
        "f": rf"$\left(1 - \dfrac{{{c}}}{{x + {c}}}\right) : \dfrac{{x}}{{x^2 - {c*c}}}$",
        "g": rf"$\left(\dfrac{{1}}{{x - {c}}} + \dfrac{{{c}}}{{x^2 - {c}x}}\right) : \dfrac{{x + {c}}}{{x^2}}$",
        "h": rf"$\left(\dfrac{{{k}}}{{x - {a}}} - \dfrac{{{k}}}{{x + {a}}}\right) : \dfrac{{{2*a}}}{{x^2 - {a*a}}}$",
        "i": rf"$\left(\dfrac{{x + {b}}}{{x - {b}}} - \dfrac{{x - {b}}}{{x + {b}}}\right) : \dfrac{{4x}}{{x^2 - {b*b}}}$",
        "j": rf"$\left(\dfrac{{x^2}}{{x - {b}}} - x\right) : \dfrac{{{b}x}}{{x^2 - {b*b}}}$",
    }
    a2 = {
        "a": (r"$2$", sp.Integer(2), (1/(x - a) + 1/(x + a)) * (x**2 - a**2)/x),
        "b": (rf"${b}$", sp.Integer(b), (1/(x - b) - 1/(x + b)) * (x**2 - b**2)/2),
        "c": (r"$1$", sp.Integer(1), (x/(x - b) - b**2/(x**2 - b*x)) / ((x + b)/x)),
        "d": (r"$1$", sp.Integer(1), (x/(x + a) + a/(x - a)) * ((x**2 - a**2)/(x**2 + a**2))),
        "e": (rf"$x + {b}$", x + b, (1 + b/(x - b)) * ((x**2 - b**2)/x)),
        "f": (rf"$x - {c}$", x - c, (1 - c/(x + c)) / (x/(x**2 - c**2))),
        "g": (rf"$\dfrac{{x}}{{x - {c}}}$", x/(x - c), (1/(x - c) + c/(x**2 - c*x)) / ((x + c)/x**2)),
        "h": (rf"${k}$", sp.Integer(k), (k/(x - a) - k/(x + a)) / (2*a/(x**2 - a**2))),
        "i": (rf"${b}$", sp.Integer(b), ((x + b)/(x - b) - (x - b)/(x + b)) / (4*x/(x**2 - b**2))),
        "j": (rf"$x + {b}$", x + b, (x**2/(x - b) - x) / (b*x/(x**2 - b**2))),
    }

    # Verify symbolically with SymPy
    for part_name, ans_dict in [("B1", a1), ("B2", a2)]:
        for key, (ans_tex, expected, expr) in ans_dict.items():
            diff = sp.simplify(expr - expected)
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
        "base_filename": "Phieu_Ren_Luyen_Co_Ban_Tuan_14_Buoi_01",
        "title_p1": "PHIẾU RÈN LUYỆN CƠ BẢN TOÁN 8 - TUẦN 14 - BUỔI 1",
        "title_p2": "RÈN LUYỆN RÚT GỌN PHÂN THỨC - TUẦN 14 - BUỔI 1",
        "codes": codes,
    }
    json_path = os.path.join(CUR_DIR, "data_de_co_ban.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("Wrote", json_path)

    # Write DAP_AN_CO_BAN.md
    md = [
        "# ĐÁP ÁN CHI TIẾT -- PHIẾU RÈN LUYỆN CƠ BẢN TOÁN 8 TUẦN 14 BUỔI 01",
        "## Chuyên đề: Rút gọn biểu thức phân thức đại số tổng hợp (Dạng Câu 11 -- Không quy đồng 3 phân thức)",
        "",
        "### I. BẢNG ĐÁP ÁN BÀI 1 (5,0 điểm -- 0,5đ/câu)",
        "",
        "| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 | Mã đề 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ]
    for key in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]:
        row = [f"**{key})**"] + [codes[c]["a1"][key] for c in ["101", "102", "103", "104"]]
        md.append("| " + " | ".join(row) + " |")

    md.extend([
        "",
        "### II. BẢNG ĐÁP ÁN BÀI 2 (5,0 điểm -- 0,5đ/câu)",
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
        "### III. HƯỚNG DẪN CHẤM NHANH (MÃ ĐỀ 101 LÀM MẪU)",
        "- **Bài 1 (0,5đ/câu):** Học sinh thực hiện đúng bước quy đồng/phân tích nhân tử (0,25đ) và rút gọn đến kết quả tối giản (0,25đ).",
        "- **Bài 2 (0,5đ/câu):** Học sinh quy đồng/rút gọn đúng biểu thức trong ngoặc (0,25đ) và thực hiện phép nhân/chia rút gọn cuối cùng chính xác (0,25đ).",
        "- *(Các mã đề 102, 103, 104 chấm tương tự theo bảng đáp án trên).*",
        "",
    ])
    md_path = os.path.join(CUR_DIR, "DAP_AN_CO_BAN.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    print("Wrote", md_path)

if __name__ == "__main__":
    main()
