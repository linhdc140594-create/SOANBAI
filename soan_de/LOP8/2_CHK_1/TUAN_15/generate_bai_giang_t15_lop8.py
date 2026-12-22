# -*- coding: utf-8 -*-
"""
Tạo Phiếu Bài Giảng Toán 8 - Tuần 15 (Buổi 1 & Buổi 2) — Gồm Câu 11 trở đi (Câu 11--14)
- Chuẩn mẫu BAI_GIANG: 2 trang A4, bỏ họ tên, bỏ lưu ý, bỏ Phần I/II.
- Trang 1: Câu 11 gồm 12 ý (a--l) bảng 2 cột x 6 hàng, đổi số 100% khác mã 101--104.
- Trang 2: Câu 12 (4 ý), Câu 13 (1 bài đầy đủ), Câu 14 (1 bài điểm 10).
"""
import os, subprocess, pymupdf, sympy as sp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def build_bg_tex(grade, buoi, topic_short, c11_title, c11, c12_title, c12, c13_stem, c13_a, c13_b, c14_stem,
                 dk11=5, dk12a=5, dk12b=6, dk13=11, dk14=8):
    rows_11 = []
    for i in range(0, 12, 2):
        la, ea = chr(97 + i) + ")", c11[i][0]
        lb, eb = chr(97 + i + 1) + ")", c11[i + 1][0]
        rows_11.append(f"\\oBaiTap[{dk11}]{{{la}}}{{{ea}}} &\n\\oBaiTap[{dk11}]{{{lb}}}{{{eb}}} \\\\\n\\hline")
    c11_body = "\n".join(rows_11)
    return rf'''\documentclass[12pt,a4paper]{{article}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tabularx}}
\usepackage{{tikz}}
\usepackage{{xcolor}}
\usepackage[top=0.55cm, bottom=0.95cm, footskip=0.48cm, left=0.65cm, right=0.65cm]{{geometry}}
\usepackage{{fancyhdr}}

\setlength{{\parskip}}{{0pt}}
\setlength{{\parindent}}{{0pt}}
\setlength{{\fboxsep}}{{4.5pt}}
\setlength{{\fboxrule}}{{0.55pt}}

\newcommand{{\dongke}}[1]{{%
  \begingroup%
  \setlength{{\parskip}}{{0pt}}%
  \baselineskip=18.5pt%
  \vspace{{0.9mm}}%
  \foreach \i in {{1,...,#1}}{{%
    \noindent{{\color{{gray!60}}\dotfill}}\par%
  }}%
  \vspace{{0.5mm}}%
  \endgroup%
}}

\newcommand{{\oBaiTap}}[3][5]{{%
  \vspace{{1.0mm}}%
  \noindent\textbf{{#2}} #3\par%
  \dongke{{#1}}%
}}

\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{PHIẾU BÀI GIẢNG TOÁN {grade} -- TUẦN 15 -- BUỔI {buoi} ({topic_short})}}}}

\begin{{document}}
\fontsize{{10.8pt}}{{14pt}}\selectfont

% ==================== TRANG 1: MẶT TRƯỚC (CÂU 11 - 12 Ý) ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\textbf{{PHIẾU BÀI GIẢNG -- {topic_short} (CÂU 11--14)}} & \textbf{{TOÁN LỚP {grade} -- TUẦN 15}} \\
\textit{{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027}} & \textit{{Buổi {buoi} -- Trang 1/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent\textbf{{Câu 11. {c11_title}}}\par\vspace{{0.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
{c11_body}
\end{{tabularx}}

\newpage

% ==================== TRANG 2: MẶT SAU (CÂU 12, 13, 14) ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\textbf{{PHIẾU BÀI GIẢNG -- {topic_short} (CÂU 11--14)}} & \textbf{{TOÁN {grade} -- Trang 2/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.4mm}}

\noindent\textbf{{Câu 12. {c12_title}}}\par\vspace{{0.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk12a}]{{a)}}{{{c12[0][0]}}} &
\oBaiTap[{dk12a}]{{b)}}{{{c12[1][0]}}} \\
\hline
\oBaiTap[{dk12b}]{{c)}}{{{c12[2][0]}}} &
\oBaiTap[{dk12b}]{{d)}}{{{c12[3][0]}}} \\
\hline
\end{{tabularx}}

\vspace{{1.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13.}} {c13_stem}\par\vspace{{0.3mm}}
\textbf{{a)}} {c13_a}\par\vspace{{0.3mm}}
\textbf{{b)}} {c13_b}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk13}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 14.}} {c14_stem}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk14}}}
\\ \hline
\end{{tabularx}}

\end{{document}}
'''

SESSIONS = [
    {
        "buoi": 1,
        "topic": "NHÂN TỬ, RÚT GỌN \\& TỨ GIÁC",
        "topic_md": "NHÂN TỬ, RÚT GỌN & TỨ GIÁC",
        "c11_title": "Phân tích đa thức thành nhân tử (ý a--h) và rút gọn biểu thức (ý i--l):",
        "c11": [
            (r"$7x^2 - 21x$", r"7x(x - 3)"),
            (r"$x^2 - 10x + 25 - y^2$", r"(x - 5 - y)(x - 5 + y)"),
            (r"$x^2 - xy + 7x - 7y$", r"(x - y)(x + 7)"),
            (r"$x^2 - 9x + 14$", r"(x - 2)(x - 7)"),
            (r"$2x^3 - 32x$", r"2x(x - 4)(x + 4)"),
            (r"$x^2 + 8x + 16 - 9y^2$", r"(x + 4 - 3y)(x + 4 + 3y)"),
            (r"$3x^2 - 3xy - 5x + 5y$", r"(x - y)(3x - 5)"),
            (r"$x^2 - 10x + 21$", r"(x - 3)(x - 7)"),
            (r"$(x + 6)^2 - (x - 6)(x + 6)$", r"12x + 72"),
            (r"$(3x - 2)^2 + (3x + 2)^2 - 2(9x^2 - 4)$", r"16"),
            (r"$(x - 3)^3 - x(x^2 - 9x + 27)$", r"-27"),
            (r"$(2x + 5)^2 - 4(x - 1)(x + 1)$", r"20x + 29"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 5)^2 - x(x - 2) = 49$", "$x = 2$"),
            (r"$7x(x - 6) - (x - 6) = 0$", r"$x \in \{6; \frac{1}{7}\}$"),
            (r"$(2x + 1)^2 - 49 = 0$", r"$x \in \{3; -4\}$"),
            (r"$x^3 - 49x = 0$", r"$x \in \{0; 7; -7\}$"),
        ],
        "c13_stem": r"Cho $\triangle HIK$ vuông tại $H$, đường trung tuyến $HM$. Gọi $N$ là trung điểm của cạnh $HI$, lấy điểm $E$ đối xứng với $M$ qua $N$.",
        "c13_a": r"Chứng minh tứ giác $HEIM$ là hình thoi.",
        "c13_b": r"Chứng minh tứ giác $HEMK$ là hình bình hành. Tìm điều kiện của $\triangle HIK$ để tứ giác $HEIM$ là hình vuông.",
        "c13_ans": r"a) $N$ trung điểm $HI, ME \Rightarrow HEIM$ hình bình hành; $NM \parallel HK \perp HI \Rightarrow ME \perp HI \Rightarrow HEIM$ hình thoi. b) $ME \parallel HK, ME = 2NM = HK \Rightarrow HEMK$ hình bình hành; $HEIM$ hình vuông $\Leftrightarrow HI = ME = HK \Leftrightarrow \triangle HIK$ vuông cân tại $H$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = x^2 - 10x + y^2 + 4y + 36$.",
        "c14_ans": r"$P = (x - 5)^2 + (y + 2)^2 + 7 \ge 7$. Vậy $\min P = 7$ khi $x = 5$ và $y = -2$.",
    },
    {
        "buoi": 2,
        "topic": "PHÂN THỨC ĐẠI SỐ \\& ĐỊNH LÍ THALÈS",
        "topic_md": "PHÂN THỨC ĐẠI SỐ & ĐỊNH LÍ THALÈS",
        "c11_title": "Thực hiện phép tính và rút gọn các biểu thức sau (giả sử các phân thức đều có nghĩa):",
        "c11": [
            (r"$\dfrac{5x + 3}{x + 1} + \dfrac{x + 3}{x + 1}$", "6"),
            (r"$\dfrac{x^2}{x - 6} - \dfrac{36}{x - 6}$", "x + 6"),
            (r"$\dfrac{x^2 - 49}{3x} \cdot \dfrac{9x^2}{x + 7}$", "3x(x - 7)"),
            (r"$\dfrac{x^2 - 10x + 25}{x + 3} : \dfrac{x - 5}{2x + 6}$", "2(x - 5)"),
            (r"$\left(\dfrac{1}{x - 5} + \dfrac{1}{x + 5}\right) \cdot \dfrac{x^2 - 25}{2x}$", "1"),
            (r"$\left(\dfrac{x}{x - 5} - \dfrac{5}{x + 5}\right) : \dfrac{x^2 + 25}{x^2 - 25}$", "1"),
            (r"$\dfrac{4x - 5}{x - 2} - \dfrac{x + 1}{x - 2}$", "3"),
            (r"$\dfrac{x}{x - 7} + \dfrac{7}{7 - x}$", "1"),
            (r"$\dfrac{x^2 - 36}{4x} \cdot \dfrac{12x^2}{x - 6}$", "3x(x + 6)"),
            (r"$\dfrac{x^2 + 6x + 9}{x - 4} : \dfrac{x + 3}{3x - 12}$", "3(x + 3)"),
            (r"$\left(\dfrac{1}{x - 6} - \dfrac{1}{x + 6}\right) \cdot \dfrac{x^2 - 36}{12}$", "1"),
            (r"$\left(\dfrac{x}{x - 6} - \dfrac{6}{x + 6}\right) : \dfrac{x^2 + 36}{x^2 - 36}$", "1"),
        ],
        "c12_title": r"Rút gọn, tính giá trị biểu thức (ý a--b) và tìm $x$ (ý c--d):",
        "c12": [
            (r"Rút gọn rồi tính $A = \dfrac{x^2 - 36}{x^2 - 12x + 36}$ tại $x = 8$", r"$A = \frac{x+6}{x-6} \Rightarrow A(8) = 7$"),
            (r"Rút gọn $B = \dfrac{2x}{x - 5} + \dfrac{10}{5 - x}$", "$B = 2$"),
            (r"Tìm $x$ biết $(x - 7)(3x + 4) = 0$", r"$x \in \{7; -\frac{4}{3}\}$"),
            (r"Tìm $x$ biết $\dfrac{x^2 - 49}{x - 7} = 0$ (ĐKXĐ: $x \ne 7$)", "$x = -7$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ có $AB = 15\text{ cm}, AC = 30\text{ cm}, BC = 36\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ $DE \parallel AB$ ($E \in AC$).",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB, DC$ và $DE$.",
        "c13_b": r"Chứng minh $\triangle ADE$ cân tại $E$ và $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{DE}$.",
        "c13_ans": r"a) $\frac{DB}{DC}=\frac{15}{30}=\frac{1}{2}, DB+DC=36 \Rightarrow DB=12\text{ cm}, DC=24\text{ cm}$; $\frac{DE}{15}=\frac{24}{36} \Rightarrow DE=10\text{ cm}$. b) $\widehat{EDA}=\widehat{DAB}=\widehat{DAE} \Rightarrow EA=ED$; $\frac{DE}{AB}=\frac{CE}{CA}=1-\frac{DE}{AC} \Rightarrow \frac{1}{AB}+\frac{1}{AC}=\frac{1}{DE}$ (kiểm tra: $\frac{1}{15}+\frac{1}{30}=\frac{1}{10}$).",
        "c14_stem": r"Cho $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Chứng minh $a^3 + b^3 + c^3 = 3abc$ và tính giá trị biểu thức $Q = \dfrac{5a^2}{bc} + \dfrac{5b^2}{ca} + \dfrac{5c^2}{ab}$.",
        "c14_ans": r"$a^3+b^3+c^3=3abc \Rightarrow Q = \frac{5(a^3+b^3+c^3)}{abc} = 15$.",
    },
]

# Verify SymPy identities for LOP8 BAI_GIANG!
x = sp.Symbol("x")
assert sp.simplify((x - 3)**3 - x*(x**2 - 9*x + 27)) == -27
assert sp.simplify((2*x + 5)**2 - 4*(x - 1)*(x + 1)) == 20*x + 29
assert sp.simplify((1/(x-6) - 1/(x+6)) * (x**2 - 36)/12) == 1
assert sp.simplify((x/(x-5) - 5/(x+5)) / ((x**2 + 25)/(x**2 - 25))) == 1
assert sp.simplify((x/(x-6) - 6/(x+6)) / ((x**2 + 36)/(x**2 - 36))) == 1
print("ALL LOP8 BAI_GIANG SYMPY CHECKS PASSED 100%!")

for s in SESSIONS:
    sub = os.path.join(BASE_DIR, f"buoi_{s['buoi']}")
    tex_path = os.path.join(sub, "BAI_GIANG.tex")
    pdf_path = os.path.join(sub, "BAI_GIANG.pdf")
    for dk11, dk12b, dk13, dk14 in [(5, 6, 11, 8), (4, 6, 11, 8), (4, 6, 10, 8), (4, 5, 10, 8)]:
        tex = build_bg_tex(8, s["buoi"], s["topic"], s["c11_title"], s["c11"], s["c12_title"], s["c12"],
                           s["c13_stem"], s["c13_a"], s["c13_b"], s["c14_stem"],
                           dk11=dk11, dk12a=5, dk12b=dk12b, dk13=dk13, dk14=dk14)
        open(tex_path, "w", encoding="utf-8").write(tex)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "BAI_GIANG.tex"], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "BAI_GIANG.tex"], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext in (".aux", ".log"):
            p = tex_path[:-4] + ext
            if os.path.exists(p): os.remove(p)
        doc = pymupdf.open(pdf_path)
        n = len(doc)
        doc.close()
        print(f"LOP8 BAI_GIANG Buoi {s['buoi']} (11={dk11},12b={dk12b},13={dk13},14={dk14}) => {n} pages")
        if n == 2:
            break
    assert n == 2
    md = [f"# ĐÁP ÁN PHIẾU BÀI GIẢNG — TOÁN 8 - TUẦN 15 - BUỔI {s['buoi']} ({s['topic_md']})\n\n"]
    md.append("## Câu 11 (12 ý)\n")
    for i, (_, ans) in enumerate(s["c11"]):
        md.append(f"- **{chr(97+i)})** ${ans}$\n")
    md.append("\n## Câu 12 (4 ý)\n")
    for i, (_, ans) in enumerate(s["c12"]):
        md.append(f"- **{chr(97+i)})** {ans}\n")
    md.append(f"\n## Câu 13\n{s['c13_ans']}\n")
    md.append(f"\n## Câu 14\n{s['c14_ans']}\n")
    open(os.path.join(sub, "DAP_AN_BAI_GIANG.md"), "w", encoding="utf-8").write("".join(md))
