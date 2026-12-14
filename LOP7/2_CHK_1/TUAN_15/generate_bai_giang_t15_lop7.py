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
                 dk11=5, dk11_hi=None, dk12a=5, dk12b=6, dk13=11, dk14=8):
    if dk11_hi is None:
        dk11_hi = dk11
    rows_11 = []
    for i in range(0, 12, 2):
        dk_row = dk11 if i < 6 else dk11_hi
        la, ea = chr(97 + i) + ")", c11[i][0]
        lb, eb = chr(97 + i + 1) + ")", c11[i + 1][0]
        rows_11.append(f"\\oBaiTap[{dk_row}]{{{la}}}{{{ea}}} &\n\\oBaiTap[{dk_row}]{{{lb}}}{{{eb}}} \\\\\n\\hline")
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
        "topic": "TỈ LỆ THỨC \\& DTSBN",
        "topic_md": "TỈ LỆ THỨC & DTSBN",
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{18} = \dfrac{-5}{6}$", r"x = -15"),
            (r"$\dfrac{25}{x} = \dfrac{-5}{3}$", r"x = -15"),
            (r"$\dfrac{x - 4}{5} = \dfrac{6}{3}$", r"x = 14"),
            (r"$\dfrac{x + 3}{7} = \dfrac{-8}{4}$", r"x = -17"),
            (r"$\dfrac{2x - 3}{5} = \dfrac{9}{3}$", r"x = 9"),
            (r"$\dfrac{4x + 1}{6} = \dfrac{15}{2}$", r"x = 11"),
            (r"$\dfrac{x}{2} = \dfrac{18}{x}$", r"x \in \{6; -6\}"),
            (r"$\dfrac{x}{8} = \dfrac{18}{x}$", r"x \in \{12; -12\}"),
            (r"$\dfrac{x - 5}{4} = \dfrac{9}{x - 5}$", r"x \in \{11; -1\}"),
            (r"$\dfrac{x + 4}{3} = \dfrac{27}{x + 4}$", r"x \in \{5; -13\}"),
            (r"$\dfrac{2x - 1}{3} = \dfrac{x + 5}{2}$", r"x = 17"),
            (r"$\dfrac{3x + 2}{4} = \dfrac{2x + 7}{3}$", r"x = 22"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$6x = 5y$ và $x - y = -7$", "$x = 35, y = 42$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{5}$ và $2x + y = 39$", "$x = 12, y = 15$"),
            (r"$\dfrac{x}{5} = \dfrac{y}{6} = \dfrac{z}{7}$ và $x + y - z = 24$", "$x = 30, y = 36, z = 42$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{3};\; \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 70$", "$x = 16, y = 24, z = 30$"),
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

# Verify exact solutions for Buoi 1 (Ti le thuc & DTSBN)
assert (-15)/18 == -5/6 and 25/(-15) == -5/3 and (14-4)/5 == 6/3 and (-17+3)/7 == -8/4
assert (2*9-3)/5 == 9/3 and (4*11+1)/6 == 15/2 and (2*17-1)/3 == (17+5)/2 and (3*22+2)/4 == (2*22+7)/3
assert 6*35 == 5*42 and 35-42 == -7 and 12/4 == 15/5 and 2*12+15 == 39
assert 30/5 == 36/6 == 42/7 and 30+36-42 == 24 and 16/2 == 24/3 and 24/4 == 30/5 and 16+24+30 == 70
print("ALL LOP7 BAI_GIANG BUOI 1 CHECKS PASSED 100%!")

for s in [SESSIONS[0]]:
    sub = os.path.join(BASE_DIR, f"buoi_{s['buoi']}")
    tex_path = os.path.join(sub, "BAI_GIANG.tex")
    pdf_path = os.path.join(sub, "BAI_GIANG.pdf")
    for dk11, dk11_hi, dk12b, dk13, dk14 in [(5, 5, 6, 11, 8), (4, 5, 6, 11, 8), (4, 4, 6, 11, 8), (4, 4, 6, 10, 8), (4, 4, 5, 10, 8)]:
        tex = build_bg_tex(7, s["buoi"], s["topic"], s["c11_title"], s["c11"], s["c12_title"], s["c12"],
                           s["c13_stem"], s["c13_a"], s["c13_b"], s["c14_stem"],
                           dk11=dk11, dk11_hi=dk11_hi, dk12a=5, dk12b=dk12b, dk13=dk13, dk14=dk14)
        open(tex_path, "w", encoding="utf-8").write(tex)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "BAI_GIANG.tex"], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "BAI_GIANG.tex"], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext in (".aux", ".log"):
            p = tex_path[:-4] + ext
            if os.path.exists(p): os.remove(p)
        doc = pymupdf.open(pdf_path)
        n = len(doc)
        doc.close()
        print(f"LOP7 BAI_GIANG Buoi {s['buoi']} (11={dk11}/{dk11_hi},12b={dk12b},13={dk13},14={dk14}) => {n} pages")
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
