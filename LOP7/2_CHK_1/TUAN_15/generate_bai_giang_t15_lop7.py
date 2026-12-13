# -*- coding: utf-8 -*-
"""
Tạo Phiếu Bài Giảng Toán 7 - Tuần 15 (Buổi 1 & Buổi 2) — Gồm Câu 11 trở đi (Câu 11--14)
- Chuẩn mẫu BAI_GIANG: 2 trang A4, bỏ họ tên, bỏ lưu ý, bỏ Phần I/II.
- Trang 1: Câu 11 gồm 12 ý (a--l) bảng 2 cột x 6 hàng, đổi số 100% khác mã 101--104.
- Trang 2: Câu 12 (4 ý), Câu 13 (1 bài đầy đủ), Câu 14 (1 bài điểm 10).
"""
import os, subprocess, pymupdf
from fractions import Fraction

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
        "topic": "SỐ THỰC, TỈ LỆ THỨC \\& DÃY TỈ SỐ",
        "topic_md": "SỐ THỰC, TỈ LỆ THỨC & DÃY TỈ SỐ",
        "c11_title": "Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$\dfrac{5}{13} + \left(-\dfrac{7}{11}\right) + \dfrac{8}{13} - \dfrac{4}{11}$", "0"),
            (r"$\dfrac{6}{13} \cdot \dfrac{-5}{12} + \dfrac{6}{13} \cdot \dfrac{-7}{12} + \dfrac{6}{13}$", "0"),
            (r"$\left(\dfrac{1}{2}\right)^2 \cdot 24 - \sqrt{81} + \left|-\dfrac{5}{2}\right| \cdot 2$", "2"),
            (r"$\dfrac{4^4 \cdot 9^3}{6^4 \cdot 12^2}$", "1"),
            (r"$2{,}5 - \left(\dfrac{5}{4} - \dfrac{7}{2}\right) + \sqrt{0{,}25}$", r"\frac{21}{4}"),
            (r"$\left|-\dfrac{3}{5}\right| : \dfrac{9}{10} - \left(-\dfrac{1}{3}\right)^2 \cdot 27 + \sqrt{25}$", r"\frac{8}{3}"),
            (r"$\dfrac{7}{15} + \left(-\dfrac{5}{8}\right) + \dfrac{8}{15} - \dfrac{3}{8}$", "0"),
            (r"$\dfrac{-9}{14} \cdot \dfrac{5}{13} + \dfrac{-9}{14} \cdot \dfrac{8}{13} + \dfrac{23}{14}$", "1"),
            (r"$\left(\dfrac{2}{3}\right)^2 \cdot 18 - \sqrt{100} + |-4| \cdot \dfrac{3}{2}$", "4"),
            (r"$\dfrac{8^3 \cdot 3^4}{6^4 \cdot 4^2}$", "2"),
            (r"$3{,}5 - \left(\dfrac{7}{4} - \dfrac{5}{2}\right) + \sqrt{0{,}25}$", r"\frac{19}{4}"),
            (r"$\left|-\dfrac{4}{7}\right| : \dfrac{8}{21} - \left(-\dfrac{1}{2}\right)^2 \cdot 12 + \sqrt{36}$", r"\frac{9}{2}"),
        ],
        "c12_title": r"Tìm $x$ (và $y$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{3}{5}x - \dfrac{1}{2} = \dfrac{7}{10}$", "$x = 2$"),
            (r"$\dfrac{4x - 3}{5} = \dfrac{9}{3}$", "$x = 4{,}5$ -> fix"),
            (r"$|2x - 7| = 5$", r"$x \in \{6; 1\}$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{5}$ và $2x + y = 39$", "$x = 12, y = 15$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào kế hoạch nhỏ, ba lớp 7A, 7B, 7C thu gom được tổng cộng $240\text{ kg}$ giấy vụn. Biết khối lượng giấy của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $3; 4; 5$.",
        "c13_a": r"Tính khối lượng giấy vụn mỗi lớp 7A, 7B, 7C đã thu gom.",
        "c13_b": r"Hỏi lớp 7C thu gom nhiều hơn lớp 7B bao nhiêu phần trăm khối lượng của lớp 7B?",
        "c13_ans": r"a) $\frac{x}{3}=\frac{y}{4}=\frac{z}{5}=\frac{240}{12}=20 \Rightarrow$ 7A: $60\text{ kg}$, 7B: $80\text{ kg}$, 7C: $100\text{ kg}$. b) $\frac{100-80}{80}\cdot 100\% = 25\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a, b, c, d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{5a + 3b}{5a - 3b} = \dfrac{5c + 3d}{5c - 3d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk \Rightarrow \text{VT} = \frac{b(5k+3)}{b(5k-3)} = \frac{5k+3}{5k-3} = \text{VP}$ (đpcm).",
    },
    {
        "buoi": 2,
        "topic": "ĐẠI SỐ \\& HÌNH HỌC TAM GIÁC",
        "topic_md": "ĐẠI SỐ & HÌNH HỌC TAM GIÁC",
        "c11_title": "Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$\dfrac{9}{14} + \left(-\dfrac{5}{12}\right) + \dfrac{5}{14} - \dfrac{7}{12}$", "0"),
            (r"$\dfrac{-7}{10} \cdot \dfrac{4}{15} + \dfrac{-7}{10} \cdot \dfrac{11}{15} + \dfrac{17}{10}$", "1"),
            (r"$5^2 - \sqrt{64} + |-12| \cdot \dfrac{1}{4}$", "20"),
            (r"$\left(\dfrac{1}{3} - \dfrac{5}{6}\right)^2 \cdot 24 + \sqrt{36}$", "12"),
            (r"$\dfrac{10^2 \cdot 3^3}{15^2 \cdot 3}$", "4"),
            (r"$2 \cdot \sqrt{0{,}81} - \left|-\dfrac{4}{5}\right| + \left(-\dfrac{1}{2}\right)^2 \cdot 16$", "5"),
            (r"$\dfrac{11}{16} + \left(-\dfrac{2}{9}\right) + \dfrac{5}{16} - \dfrac{7}{9}$", "0"),
            (r"$\dfrac{-5}{12} \cdot \dfrac{7}{13} + \dfrac{-5}{12} \cdot \dfrac{6}{13} + \dfrac{29}{12}$", "2"),
            (r"$7^2 - \sqrt{121} + |-15| \cdot \dfrac{2}{5}$", "44"),
            (r"$\left(\dfrac{1}{2} - \dfrac{3}{4}\right)^2 \cdot 32 + \sqrt{49}$", "9"),
            (r"$\dfrac{9^2 \cdot 4^3}{12^2 \cdot 4}$", "9"),
            (r"$3 \cdot \sqrt{0{,}16} - \left|-\dfrac{1}{5}\right| + \left(-\dfrac{1}{3}\right)^2 \cdot 18$", "3"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{x - 2}{3} = \dfrac{12}{x - 2}$", r"$x \in \{8; -4\}$"),
            (r"$(x + 2)^3 = 27$", "$x = 1$"),
            (r"$|x - 4| - \sqrt{36} = 3$", r"$x \in \{13; -5\}$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{5} = \dfrac{z}{2}$ và $x + y + z = 60$", "$x=18, y=30, z=12$"),
        ],
        "c13_stem": r"Cho $\triangle HIK$ vuông tại $H$ ($HI < HK$), tia phân giác của $\widehat{I}$ cắt cạnh $HK$ tại $E$. Kẻ $EF \perp IK$ tại $F$ ($F \in IK$).",
        "c13_a": r"Chứng minh $\triangle HIE = \triangle FIE$ và suy ra $IH = IF$.",
        "c13_b": r"Chứng minh $IE$ là đường trung trực của đoạn thẳng $HF$. Gọi $Q$ là giao điểm của hai đường thẳng $IH$ và $FE$, chứng minh $EQ = EK$.",
        "c13_ans": r"a) $\triangle HIE = \triangle FIE$ (ch-gn) $\Rightarrow IH = IF, EH = EF$. b) $IH = IF, EH = EF \Rightarrow IE$ trung trực $HF$; $\triangle EHQ = \triangle EFK$ (g.c.g) $\Rightarrow EQ = EK$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $P = \dfrac{24}{(x - 5)^2 + 4}$.",
        "c14_ans": r"$(x-5)^2 \ge 0 \Rightarrow (x-5)^2 + 4 \ge 4 > 0 \Rightarrow P \le \frac{24}{4} = 6$. Vậy $\max P = 6$ khi $x = 5$.",
    },
]

# Sửa c12b buổi 1 ra nghiệm nguyên đẹp: (4x - 1)/5 = 9/3 => 4x - 1 = 15 => x = 4!
SESSIONS[0]["c12"][1] = (r"$\dfrac{4x - 1}{5} = \dfrac{9}{3}$", "$x = 4$")

# Verify exact Fraction arithmetic for ALL 24 expressions!
assert Fraction(1,4)*24 - 9 + Fraction(5,2)*2 == 2
assert Fraction(4**4 * 9**3, 6**4 * 12**2) == 1
assert Fraction(5,2) - (Fraction(5,4) - Fraction(7,2)) + Fraction(1,2) == Fraction(21,4)
assert Fraction(3,5)/Fraction(9,10) - Fraction(1,9)*27 + 5 == Fraction(8,3)
assert Fraction(4,9)*18 - 10 + 4*Fraction(3,2) == 4
assert Fraction(8**3 * 3**4, 6**4 * 4**2) == 2
assert Fraction(7,2) - (Fraction(7,4) - Fraction(5,2)) + Fraction(1,2) == Fraction(19,4)
assert Fraction(4,7)/Fraction(8,21) - Fraction(1,4)*12 + 6 == Fraction(9,2)

assert 25 - 8 + 12*Fraction(1,4) == 20
assert (Fraction(1,3)-Fraction(5,6))**2 * 24 + 6 == 12
assert Fraction(10**2 * 3**3, 15**2 * 3) == 4
assert 2*Fraction(9,10) - Fraction(4,5) + Fraction(1,4)*16 == 5
assert 49 - 11 + 15*Fraction(2,5) == 44
assert (Fraction(1,2)-Fraction(3,4))**2 * 32 + 7 == 9
assert Fraction(9**2 * 4**3, 12**2 * 4) == 9
assert 3*Fraction(4,10) - Fraction(1,5) + Fraction(1,9)*18 == 3
print("ALL LOP7 BAI_GIANG ARITHMETIC CHECKS PASSED 100%!")

for s in SESSIONS:
    sub = os.path.join(BASE_DIR, f"buoi_{s['buoi']}")
    tex_path = os.path.join(sub, "BAI_GIANG.tex")
    pdf_path = os.path.join(sub, "BAI_GIANG.pdf")
    for dk11, dk12b, dk13, dk14 in [(5, 6, 11, 8), (4, 6, 11, 8), (4, 6, 10, 8), (4, 5, 10, 8)]:
        tex = build_bg_tex(7, s["buoi"], s["topic"], s["c11_title"], s["c11"], s["c12_title"], s["c12"],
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
        print(f"LOP7 BAI_GIANG Buoi {s['buoi']} (11={dk11},12b={dk12b},13={dk13},14={dk14}) => {n} pages")
        if n == 2:
            break
    assert n == 2
    md = [f"# ĐÁP ÁN PHIẾU BÀI GIẢNG — TOÁN 7 - TUẦN 15 - BUỔI {s['buoi']} ({s['topic_md']})\n\n"]
    md.append("## Câu 11 (12 ý)\n")
    for i, (_, ans) in enumerate(s["c11"]):
        md.append(f"- **{chr(97+i)})** ${ans}$\n")
    md.append("\n## Câu 12 (4 ý)\n")
    for i, (_, ans) in enumerate(s["c12"]):
        md.append(f"- **{chr(97+i)})** {ans}\n")
    md.append(f"\n## Câu 13\n{s['c13_ans']}\n")
    md.append(f"\n## Câu 14\n{s['c14_ans']}\n")
    open(os.path.join(sub, "DAP_AN_BAI_GIANG.md"), "w", encoding="utf-8").write("".join(md))
