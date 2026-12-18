# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 8 - Tuần 16 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md:
- Top: Header 3 cột (Họ & Tên: | Mã HS: 4 ô | <MÃ> - 1/2)
- Bot: Footer căn giữa đáy trang (TOÁN 8 - TUẦN 16 - BUỔI 1/2)
- Chính xác 8 trang PDF / buổi (4 mã đề 101-104 x 2 trang A4) + DAP_AN_VA_THANG_DIEM.md
"""
import os
import subprocess
import pymupdf
import sympy as sp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PREAMBLE = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage{fancyhdr}
\usepackage[dethi]{ex_test}

\SAOPTN{widthSA=2.8,heightSA=0.62}
\setlength{\parskip}{0pt}

\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.5pt%
  \vspace{1.0mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!60}\dotfill}\par%
  }%
  \vspace{0.6mm}%
  \endgroup%
}

\newcommand{\oBaiTap}[3][6]{%
  \vspace{1.0mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\newcommand{\oMaHS}{%
  \begin{tikzpicture}[baseline=-0.35em]
    \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
    \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
    \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
    \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
  \end{tikzpicture}%
}

\begin{document}
'''


def build_tex(buoi_num, codes_data, dk11=6, dk11_last=6, dk12a=5, dk12b=5, dk13=10, dk14=7):
    parts = [PREAMBLE, rf'''\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{TOÁN 8 - TUẦN 16 - BUỔI {buoi_num}}}}}
''']
    for idx, d in enumerate(codes_data):
        code = d["code"]
        if idx > 0:
            parts.append("\\newpage\n")
        parts.append(rf'''% ==================== MA DE {code} - TRANG 1/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 1}} \\
\hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|p{{3.2cm}}|X|}}
\hline
\centering\textbf{{Điểm số}} & \centering\textbf{{Lời nhận xét của thầy cô}} \tabularnewline
\rule{{0pt}}{{1.8cm}} & \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.5mm}}
''')
        for qi, (qtext, qans) in enumerate(d["short"], 1):
            qt = qtext.replace(r"\dfrac", r"\tfrac")
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qt} \\shortans{{{qans}}}\\par\\vspace{{0.8mm}}\n")
        c11 = d["c11"]
        parts.append(rf'''
\vspace{{1.2mm}}
\noindent\textbf{{Câu 11 (3,0 điểm). {d["c11_title"]}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk11}]{{a)}}{{{c11[0][0]}}} &
\oBaiTap[{dk11}]{{b)}}{{{c11[1][0]}}} \\
\hline
\oBaiTap[{dk11}]{{c)}}{{{c11[2][0]}}} &
\oBaiTap[{dk11}]{{d)}}{{{c11[3][0]}}} \\
\hline
\oBaiTap[{dk11_last}]{{e)}}{{{c11[4][0]}}} &
\oBaiTap[{dk11_last}]{{f)}}{{{c11[5][0]}}} \\
\hline
\end{{tabularx}}

\newpage
% ==================== MA DE {code} - TRANG 2/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 2}} \\
\hline
\end{{tabularx}}

\vspace{{1.4mm}}

\noindent\textbf{{Câu 12 (2,0 điểm). {d["c12_title"]}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk12a}]{{a)}}{{{d["c12"][0][0]}}} &
\oBaiTap[{dk12a}]{{b)}}{{{d["c12"][1][0]}}} \\
\hline
\oBaiTap[{dk12b}]{{c)}}{{{d["c12"][2][0]}}} &
\oBaiTap[{dk12b}]{{d)}}{{{d["c12"][3][0]}}} \\
\hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13 (2,0 điểm).}} {d["c13_stem"]}\par\vspace{{0.3mm}}
\textbf{{a) (1,0 điểm)}} {d["c13_a"]}\par\vspace{{0.3mm}}
\textbf{{b) (1,0 điểm)}} {d["c13_b"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk13}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 14 (0,5 điểm).}} {d["c14_stem"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk14}}}
\\ \hline
\end{{tabularx}}
''')
    parts.append("\n\\end{document}\n")
    return "".join(parts)


# ==================== BUỔI 1: HĐT, PHÂN TÍCH ĐA THỨC, TÌM X & HÌNH CHỮ NHẬT - HÌNH VUÔNG ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Khai triển $(x - 4)^2$ ta được đa thức:", "x^2 - 8x + 16"),
            (r"Giá trị của biểu thức $x^2 - 6x + 9$ tại $x = 13$ là:", "100"),
            (r"Kết quả của phép chia $(6x^3 y^2) : (2x y^2)$ là:", "3x^2"),
            (r"Phân tích đa thức $x^2 - 25$ thành nhân tử được:", "(x-5)(x+5)"),
            (r"Điều kiện xác định của phân thức $\dfrac{x + 1}{x - 7}$ là:", r"x \ne 7"),
            (r"Giá trị của $x$ thỏa mãn $x^2 - 4x = 0$ ($x > 0$) là:", "4"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=80^\circ, \widehat{B}=110^\circ, \widehat{C}=70^\circ$. Góc $\widehat{D}$ bằng:", r"100^\circ"),
            (r"Hình chữ nhật có hai cạnh $6\text{ cm}$ và $8\text{ cm}$. Độ dài đường chéo là:", r"10\text{ cm}"),
            (r"$\triangle ABC$ có đường trung bình $MN = 7\text{ cm}$ ($MN \parallel BC$). $BC$ bằng:", r"14\text{ cm}"),
            (r"Hình vuông có cạnh $5\text{ cm}$. Chu vi hình vuông đó là:", r"20\text{ cm}"),
        ],
        "c11_title": r"Rút gọn biểu thức (ý a, b, c) và phân tích đa thức thành nhân tử (ý d, e, f):",
        "c11": [
            (r"$(x + 3)^2 - (x - 2)(x + 2)$", "6x + 13"),
            (r"$(2x - 1)^2 - 4x(x - 3)$", "8x + 1"),
            (r"$(x + 2)(x^2 - 2x + 4) - x^3$", "8"),
            (r"$3x^2 - 12x$", "3x(x - 4)"),
            (r"$x^2 - 4y^2 + 2x + 4y$", "(x + 2y)(x - 2y + 2)"),
            (r"$x^2 - 7x + 10$", "(x - 2)(x - 5)"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 4)^2 - x(x - 2) = 36$", "x = 2"),
            (r"$x(x - 5) + 2(x - 5) = 0$", r"x \in \{5; -2\}"),
            (r"$(2x - 1)^2 - (x + 3)^2 = 0$", r"x \in \{4; -\tfrac{2}{3}\}"),
            (r"$x^2 - 6x + 8 = 0$", r"x \in \{2; 4\}"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Kẻ $HD \perp AB$ tại $D$ ($D \in AB$) và $HE \perp AC$ tại $E$ ($E \in AC$).",
        "c13_a": r"Chứng minh tứ giác $ADHE$ là hình chữ nhật và suy ra $AH = DE$.",
        "c13_b": r"Lấy điểm $F$ sao cho $E$ là trung điểm của đoạn thẳng $AF$. Chứng minh tứ giác $DHEF$ là hình bình hành và tìm điều kiện của $\triangle ABC$ để tứ giác $ADHE$ là hình vuông.",
        "c13_sol": r"a) Tứ giác $ADHE$ có $\widehat{DAE}=\widehat{ADH}=\widehat{AEH}=90^\circ \Rightarrow ADHE$ là hình chữ nhật $\Rightarrow AH = DE$ (hai đường chéo HCN bằng nhau). b) Do $ADHE$ là HCN nên $DH \parallel AE$ và $DH = AE$. Vì $E$ là trung điểm $AF$ nên $AE = EF$ và $A, E, F$ thẳng hàng $\Rightarrow DH \parallel EF$ và $DH = EF \Rightarrow DHEF$ là hình bình hành. Hình chữ nhật $ADHE$ là hình vuông $\Leftrightarrow AH$ là tia phân giác $\widehat{BAC}$; mà $AH$ đồng thời là đường cao nên $\triangle ABC$ cân tại $A$, tức $\triangle ABC$ vuông cân tại $A$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{12}{x^2 - 4x + 7}$.",
        "c14_sol": r"Ta có $x^2 - 4x + 7 = (x-2)^2 + 3 \ge 3 > 0$ với mọi $x \Rightarrow Q = \frac{12}{(x-2)^2+3} \le \frac{12}{3} = 4$. Dấu '=' khi $x = 2$. Vậy $\max Q = 4$ khi $x = 2$.",
    },
    {
        "code": "102",
        "short": [
            (r"Khai triển $(x - 5)^2$ ta được đa thức:", "x^2 - 10x + 25"),
            (r"Giá trị của biểu thức $x^2 - 8x + 16$ tại $x = 14$ là:", "100"),
            (r"Kết quả của phép chia $(8x^3 y^2) : (4x y^2)$ là:", "2x^2"),
            (r"Phân tích đa thức $x^2 - 36$ thành nhân tử được:", "(x-6)(x+6)"),
            (r"Điều kiện xác định của phân thức $\dfrac{x + 2}{x - 9}$ là:", r"x \ne 9"),
            (r"Giá trị của $x$ thỏa mãn $x^2 - 6x = 0$ ($x > 0$) là:", "6"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=75^\circ, \widehat{B}=105^\circ, \widehat{C}=85^\circ$. Góc $\widehat{D}$ bằng:", r"95^\circ"),
            (r"Hình chữ nhật có hai cạnh $5\text{ cm}$ và $12\text{ cm}$. Độ dài đường chéo là:", r"13\text{ cm}"),
            (r"$\triangle ABC$ có đường trung bình $MN = 9\text{ cm}$ ($MN \parallel BC$). $BC$ bằng:", r"18\text{ cm}"),
            (r"Hình vuông có cạnh $7\text{ cm}$. Chu vi hình vuông đó là:", r"28\text{ cm}"),
        ],
        "c11_title": r"Rút gọn biểu thức (ý a, b, c) và phân tích đa thức thành nhân tử (ý d, e, f):",
        "c11": [
            (r"$(x + 4)^2 - (x - 3)(x + 3)$", "8x + 25"),
            (r"$(3x - 1)^2 - 9x(x - 2)$", "12x + 1"),
            (r"$(x + 3)(x^2 - 3x + 9) - x^3$", "27"),
            (r"$4x^2 - 20x$", "4x(x - 5)"),
            (r"$x^2 - 9y^2 + 3x + 9y$", "(x + 3y)(x - 3y + 3)"),
            (r"$x^2 - 8x + 12$", "(x - 2)(x - 6)"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 3)^2 - x(x - 4) = 29$", "x = 2"),
            (r"$x(x - 6) + 3(x - 6) = 0$", r"x \in \{6; -3\}"),
            (r"$(2x + 1)^2 - (x - 2)^2 = 0$", r"x \in \{-3; \tfrac{1}{3}\}"),
            (r"$x^2 - 7x + 12 = 0$", r"x \in \{3; 4\}"),
        ],
        "c13_stem": r"Cho $\triangle MNP$ vuông tại $M$, đường cao $MH$. Kẻ $HI \perp MN$ tại $I$ ($I \in MN$) và $HK \perp MP$ tại $K$ ($K \in MP$).",
        "c13_a": r"Chứng minh tứ giác $MIHK$ là hình chữ nhật và suy ra $MH = IK$.",
        "c13_b": r"Lấy điểm $Q$ sao cho $K$ là trung điểm của đoạn thẳng $MQ$. Chứng minh tứ giác $IHKQ$ là hình bình hành và tìm điều kiện của $\triangle MNP$ để tứ giác $MIHK$ là hình vuông.",
        "c13_sol": r"Tương tự Mã 101 với $\triangle MNP$ vuông tại $M$: $MIHK$ có 3 góc vuông nên là HCN $\Rightarrow MH=IK$; $IH \parallel KQ, IH=KQ \Rightarrow IHKQ$ là hình bình hành; $MIHK$ là hình vuông $\Leftrightarrow \triangle MNP$ vuông cân tại $M$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{15}{x^2 + 6x + 14}$.",
        "c14_sol": r"$x^2 + 6x + 14 = (x+3)^2 + 5 \ge 5 > 0 \Rightarrow Q \le \frac{15}{5} = 3$. Vậy $\max Q = 3$ khi $x = -3$.",
    },
    {
        "code": "103",
        "short": [
            (r"Khai triển $(x - 6)^2$ ta được đa thức:", "x^2 - 12x + 36"),
            (r"Giá trị của biểu thức $x^2 - 4x + 4$ tại $x = 12$ là:", "100"),
            (r"Kết quả của phép chia $(12x^3 y^2) : (3x y^2)$ là:", "4x^2"),
            (r"Phân tích đa thức $x^2 - 49$ thành nhân tử được:", "(x-7)(x+7)"),
            (r"Điều kiện xác định của phân thức $\dfrac{x - 1}{x + 8}$ là:", r"x \ne -8"),
            (r"Giá trị của $x$ thỏa mãn $x^2 - 7x = 0$ ($x > 0$) là:", "7"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=90^\circ, \widehat{B}=80^\circ, \widehat{C}=110^\circ$. Góc $\widehat{D}$ bằng:", r"80^\circ"),
            (r"Hình chữ nhật có hai cạnh $9\text{ cm}$ và $12\text{ cm}$. Độ dài đường chéo là:", r"15\text{ cm}"),
            (r"$\triangle ABC$ có đường trung bình $MN = 8\text{ cm}$ ($MN \parallel BC$). $BC$ bằng:", r"16\text{ cm}"),
            (r"Hình vuông có cạnh $9\text{ cm}$. Chu vi hình vuông đó là:", r"36\text{ cm}"),
        ],
        "c11_title": r"Rút gọn biểu thức (ý a, b, c) và phân tích đa thức thành nhân tử (ý d, e, f):",
        "c11": [
            (r"$(x + 5)^2 - (x - 4)(x + 4)$", "10x + 41"),
            (r"$(2x + 1)^2 - 4x(x + 3)$", "-8x + 1"),
            (r"$(x - 2)(x^2 + 2x + 4) - x^3$", "-8"),
            (r"$5x^2 - 15x$", "5x(x - 3)"),
            (r"$x^2 - 16y^2 + 4x + 16y$", "(x + 4y)(x - 4y + 4)"),
            (r"$x^2 - 9x + 14$", "(x - 2)(x - 7)"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 5)^2 - x(x - 2) = 49$", "x = 2"),
            (r"$x(x - 7) + 4(x - 7) = 0$", r"x \in \{7; -4\}"),
            (r"$(2x - 3)^2 - (x + 1)^2 = 0$", r"x \in \{4; \tfrac{2}{3}\}"),
            (r"$x^2 - 8x + 15 = 0$", r"x \in \{3; 5\}"),
        ],
        "c13_stem": r"Cho $\triangle DEF$ vuông tại $D$, đường cao $DH$. Kẻ $HM \perp DE$ tại $M$ ($M \in DE$) và $HN \perp DF$ tại $N$ ($N \in DF$).",
        "c13_a": r"Chứng minh tứ giác $DMHN$ là hình chữ nhật và suy ra $DH = MN$.",
        "c13_b": r"Lấy điểm $K$ sao cho $N$ là trung điểm của đoạn thẳng $DK$. Chứng minh tứ giác $MHNK$ là hình bình hành và tìm điều kiện của $\triangle DEF$ để tứ giác $DMHN$ là hình vuông.",
        "c13_sol": r"Tương tự Mã 101 với $\triangle DEF$ vuông tại $D$: $DMHN$ là HCN $\Rightarrow DH=MN$; $MHNK$ là hình bình hành; $DMHN$ là hình vuông $\Leftrightarrow \triangle DEF$ vuông cân tại $D$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{18}{x^2 - 2x + 7}$.",
        "c14_sol": r"$x^2 - 2x + 7 = (x-1)^2 + 6 \ge 6 > 0 \Rightarrow Q \le \frac{18}{6} = 3$. Vậy $\max Q = 3$ khi $x = 1$.",
    },
    {
        "code": "104",
        "short": [
            (r"Khai triển $(x - 7)^2$ ta được đa thức:", "x^2 - 14x + 49"),
            (r"Giá trị của biểu thức $x^2 - 10x + 25$ tại $x = 15$ là:", "100"),
            (r"Kết quả của phép chia $(15x^3 y^2) : (3x y^2)$ là:", "5x^2"),
            (r"Phân tích đa thức $x^2 - 64$ thành nhân tử được:", "(x-8)(x+8)"),
            (r"Điều kiện xác định của phân thức $\dfrac{x + 3}{x - 6}$ là:", r"x \ne 6"),
            (r"Giá trị của $x$ thỏa mãn $x^2 - 8x = 0$ ($x > 0$) là:", "8"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=65^\circ, \widehat{B}=115^\circ, \widehat{C}=95^\circ$. Góc $\widehat{D}$ bằng:", r"85^\circ"),
            (r"Hình chữ nhật có hai cạnh $8\text{ cm}$ và $15\text{ cm}$. Độ dài đường chéo là:", r"17\text{ cm}"),
            (r"$\triangle ABC$ có đường trung bình $MN = 11\text{ cm}$ ($MN \parallel BC$). $BC$ bằng:", r"22\text{ cm}"),
            (r"Hình vuông có cạnh $11\text{ cm}$. Chu vi hình vuông đó là:", r"44\text{ cm}"),
        ],
        "c11_title": r"Rút gọn biểu thức (ý a, b, c) và phân tích đa thức thành nhân tử (ý d, e, f):",
        "c11": [
            (r"$(x + 6)^2 - (x - 5)(x + 5)$", "12x + 61"),
            (r"$(3x + 1)^2 - 9x(x + 2)$", "-12x + 1"),
            (r"$(x - 3)(x^2 + 3x + 9) - x^3$", "-27"),
            (r"$6x^2 - 24x$", "6x(x - 4)"),
            (r"$x^2 - 25y^2 + 5x + 25y$", "(x + 5y)(x - 5y + 5)"),
            (r"$x^2 - 10x + 16$", "(x - 2)(x - 8)"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 2)^2 - x(x - 6) = 34$", "x = 3"),
            (r"$x(x - 8) + 5(x - 8) = 0$", r"x \in \{8; -5\}"),
            (r"$(2x + 3)^2 - (x - 1)^2 = 0$", r"x \in \{-4; -\tfrac{2}{3}\}"),
            (r"$x^2 - 9x + 20 = 0$", r"x \in \{4; 5\}"),
        ],
        "c13_stem": r"Cho $\triangle PQR$ vuông tại $P$, đường cao $PH$. Kẻ $HE \perp PQ$ tại $E$ ($E \in PQ$) và $HF \perp PR$ tại $F$ ($F \in PR$).",
        "c13_a": r"Chứng minh tứ giác $PEHF$ là hình chữ nhật và suy ra $PH = EF$.",
        "c13_b": r"Lấy điểm $K$ sao cho $F$ là trung điểm của đoạn thẳng $PK$. Chứng minh tứ giác $EHFK$ là hình bình hành và tìm điều kiện của $\triangle PQR$ để tứ giác $PEHF$ là hình vuông.",
        "c13_sol": r"Tương tự Mã 101 với $\triangle PQR$ vuông tại $P$: $PEHF$ là HCN $\Rightarrow PH=EF$; $EHFK$ là hình bình hành; $PEHF$ là hình vuông $\Leftrightarrow \triangle PQR$ vuông cân tại $P$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{20}{x^2 + 4x + 8}$.",
        "c14_sol": r"$x^2 + 4x + 8 = (x+2)^2 + 4 \ge 4 > 0 \Rightarrow Q \le \frac{20}{4} = 5$. Vậy $\max Q = 5$ khi $x = -2$.",
    },
]

# ==================== BUỔI 2: PHÂN THỨC ĐẠI SỐ TỔNG HỢP & ỨNG DỤNG THALÈS - ĐƯỜNG TRUNG BÌNH ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{2x - 1}{x^2 - 4}$ là:", r"x \ne \pm 2"),
            (r"Rút gọn phân thức $\dfrac{6x^2 y}{9x y^2}$ được:", r"\dfrac{2x}{3y}"),
            (r"Kết quả phép cộng $\dfrac{x + 2}{x - 1} + \dfrac{x - 4}{x - 1}$ ($x \ne 1$) là:", "2"),
            (r"Giá trị của phân thức $\dfrac{x + 3}{x - 2}$ tại $x = 7$ là:", "2"),
            (r"Phân thức nghịch đảo của $\dfrac{x - 3}{2x + 1}$ ($x \ne 3, -\tfrac{1}{2}$) là:", r"\dfrac{2x+1}{x-3}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD=4, DB=6, AE=6$. Độ dài $EC$:", "9"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=6, AC=9, BD=4$. Độ dài $DC$:", "6"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $BC=18\text{ cm}$. Độ dài $MN$:", r"9\text{ cm}"),
            (r"Đoạn thẳng $AB = 8\text{ cm}, CD = 12\text{ cm}$. Tỉ số $\dfrac{AB}{CD}$ bằng:", r"\dfrac{2}{3}"),
            (r"Hình thang có hai đáy $8\text{ cm}, 14\text{ cm}$. Độ dài đường trung bình (nếu biết) hoặc tổng hai đáy:", r"22\text{ cm}"),
        ],
        "c11_title": r"Rút gọn các phân thức đại số sau (với các mẫu khác $0$):",
        "c11": [
            (r"$\dfrac{3x - 2}{x + 1} + \dfrac{2x + 7}{x + 1}$", "5"),
            (r"$\dfrac{2}{x - 3} - \dfrac{12}{x^2 - 9}$", r"\dfrac{2}{x+3}"),
            (r"$\dfrac{x^2 - 4}{x + 3} \cdot \dfrac{2x + 6}{x - 2}$", "2(x+2)"),
            (r"$\dfrac{x^2 - 9}{x + 2} : \dfrac{x - 3}{3x + 6}$", "3(x+3)"),
            (r"$\left(\dfrac{1}{x - 2} + \dfrac{1}{x + 2}\right) \cdot \dfrac{x^2 - 4}{2x}$", "1"),
            (r"$\left(\dfrac{x}{x - 1} - \dfrac{1}{x^2 - x}\right) : \dfrac{x + 1}{x}$", "1"),
        ],
        "c12_title": r"Cho biểu thức $P = \dfrac{x + 3}{x - 2}$ ($x \ne 2$). Thực hiện các yêu cầu sau:",
        "c12": [
            (r"Tính giá trị của $P$ tại $x = 7$", "P = 2"),
            (r"Chứng minh $P = 1 + \dfrac{5}{x - 2}$", r"1 + \dfrac{5}{x-2}"),
            (r"Tìm $x$ để $P = 6$", "x = 3"),
            (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{3; 1; 7; -3\}"),
        ],
        "c13_stem": r"Giải hai bài toán ứng dụng Định lí Thalès và Đường trung bình sau:",
        "c13_a": r"Để đo chiều cao $AB$ của một cái cây, người ta cắm cọc $CD$ thẳng đứng cao $1{,}5\text{ m}$ ($CD \parallel AB$) sao cho bóng đỉnh cây và đỉnh cọc trùng tại $E$. Biết $EC = 2\text{ m}, CA = 10\text{ m}$ ($C \in EA$). Tính chiều cao $AB$.",
        "c13_b": r"Cho $\triangle MNP$ có $I, K$ lần lượt là trung điểm $MN, MP$. Trên tia đối tia $KI$ lấy $Q$ sao cho $KQ = KI$. Chứng minh $IK \parallel NP$, $IK = \dfrac{1}{2}NP$ và $INPQ$ là hình bình hành.",
        "c13_sol": r"a) $EA = EC + CA = 12\text{ m}$. Vì $CD \parallel AB$, theo hệ quả định lí Thalès: $\frac{CD}{AB} = \frac{EC}{EA} \Rightarrow \frac{1{,}5}{AB} = \frac{2}{12} \Rightarrow AB = 9\text{ m}$. b) $I, K$ là trung điểm $MN, MP \Rightarrow IK$ là đường trung bình $\triangle MNP \Rightarrow IK \parallel NP$ và $IK = \frac{1}{2}NP$. Vì $K$ là trung điểm $IQ$ nên $IQ = 2IK = NP$ và $IQ \parallel NP \Rightarrow INPQ$ là hình bình hành.",
        "c14_stem": r"Cho hai số thực $x, y$ thỏa mãn $x + y = 6$. Tìm giá trị nhỏ nhất của biểu thức $A = x^2 + y^2$.",
        "c14_sol": r"Ta có $2A = 2(x^2+y^2) = (x+y)^2 + (x-y)^2 = 36 + (x-y)^2 \ge 36 \Rightarrow A \ge 18$. Dấu '=' khi $x = y = 3$. Vậy $\min A = 18$ khi $x = y = 3$.",
    },
    {
        "code": "102",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{3x + 1}{x^2 - 9}$ là:", r"x \ne \pm 3"),
            (r"Rút gọn phân thức $\dfrac{8x^2 y}{12x y^2}$ được:", r"\dfrac{2x}{3y}"),
            (r"Kết quả phép cộng $\dfrac{x + 3}{x - 2} + \dfrac{x - 7}{x - 2}$ ($x \ne 2$) là:", "2"),
            (r"Giá trị của phân thức $\dfrac{x + 4}{x - 3}$ tại $x = 10$ là:", "2"),
            (r"Phân thức nghịch đảo của $\dfrac{x - 4}{3x + 2}$ ($x \ne 4, -\tfrac{2}{3}$) là:", r"\dfrac{3x+2}{x-4}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD=3, DB=6, AE=5$. Độ dài $EC$:", "10"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=8, AC=12, BD=6$. Độ dài $DC$:", "9"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $BC=20\text{ cm}$. Độ dài $MN$:", r"10\text{ cm}"),
            (r"Đoạn thẳng $AB = 9\text{ cm}, CD = 15\text{ cm}$. Tỉ số $\dfrac{AB}{CD}$ bằng:", r"\dfrac{3}{5}"),
            (r"$\triangle ABC$ vuông tại $A$, trung tuyến $AM = 6\text{ cm}$. Cạnh huyền $BC$:", r"12\text{ cm}"),
        ],
        "c11_title": r"Rút gọn các phân thức đại số sau (với các mẫu khác $0$):",
        "c11": [
            (r"$\dfrac{4x - 1}{x + 2} + \dfrac{2x + 13}{x + 2}$", "6"),
            (r"$\dfrac{3}{x - 2} - \dfrac{12}{x^2 - 4}$", r"\dfrac{3}{x+2}"),
            (r"$\dfrac{x^2 - 9}{x + 4} \cdot \dfrac{2x + 8}{x - 3}$", "2(x+3)"),
            (r"$\dfrac{x^2 - 16}{x + 1} : \dfrac{x - 4}{3x + 3}$", "3(x+4)"),
            (r"$\left(\dfrac{1}{x - 3} + \dfrac{1}{x + 3}\right) \cdot \dfrac{x^2 - 9}{2x}$", "1"),
            (r"$\left(\dfrac{x}{x - 2} - \dfrac{4}{x^2 - 2x}\right) : \dfrac{x + 2}{x}$", "1"),
        ],
        "c12_title": r"Cho biểu thức $P = \dfrac{x + 4}{x - 3}$ ($x \ne 3$). Thực hiện các yêu cầu sau:",
        "c12": [
            (r"Tính giá trị của $P$ tại $x = 10$", "P = 2"),
            (r"Chứng minh $P = 1 + \dfrac{7}{x - 3}$", r"1 + \dfrac{7}{x-3}"),
            (r"Tìm $x$ để $P = 8$", "x = 4"),
            (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{4; 2; 10; -4\}"),
        ],
        "c13_stem": r"Giải hai bài toán ứng dụng Định lí Thalès và Đường trung bình sau:",
        "c13_a": r"Để đo chiều cao $AB$ của một cột cờ, người ta cắm cọc $CD$ thẳng đứng cao $1{,}6\text{ m}$ ($CD \parallel AB$) sao cho bóng đỉnh cột và đỉnh cọc trùng tại $E$. Biết $EC = 2\text{ m}, CA = 8\text{ m}$ ($C \in EA$). Tính chiều cao $AB$.",
        "c13_b": r"Cho $\triangle ABC$ có $D, E$ lần lượt là trung điểm $AB, AC$. Trên tia đối tia $ED$ lấy $F$ sao cho $EF = ED$. Chứng minh $DE \parallel BC$, $DE = \dfrac{1}{2}BC$ và $DBCF$ là hình bình hành.",
        "c13_sol": r"a) $EA = 2 + 8 = 10\text{ m} \Rightarrow AB = 1{,}6 \cdot \frac{10}{2} = 8\text{ m}$. b) $DE$ là đường trung bình $\triangle ABC \Rightarrow DE \parallel BC, DE = \frac{1}{2}BC \Rightarrow DF = BC, DF \parallel BC \Rightarrow DBCF$ là hình bình hành.",
        "c14_stem": r"Cho hai số thực $x, y$ thỏa mãn $x + y = 8$. Tìm giá trị nhỏ nhất của biểu thức $A = x^2 + y^2$.",
        "c14_sol": r"$2A = (x+y)^2 + (x-y)^2 = 64 + (x-y)^2 \ge 64 \Rightarrow A \ge 32$. Vậy $\min A = 32$ khi $x = y = 4$.",
    },
    {
        "code": "103",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{x + 5}{x^2 - 16}$ là:", r"x \ne \pm 4"),
            (r"Rút gọn phân thức $\dfrac{10x^2 y}{15x y^2}$ được:", r"\dfrac{2x}{3y}"),
            (r"Kết quả phép cộng $\dfrac{x + 5}{x - 3} + \dfrac{x - 11}{x - 3}$ ($x \ne 3$) là:", "2"),
            (r"Giá trị của phân thức $\dfrac{x + 2}{x - 1}$ tại $x = 4$ là:", "2"),
            (r"Phân thức nghịch đảo của $\dfrac{x - 5}{2x + 3}$ ($x \ne 5, -\tfrac{3}{2}$) là:", r"\dfrac{2x+3}{x-5}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD=5, DB=10, AE=4$. Độ dài $EC$:", "8"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=10, AC=15, BD=8$. Độ dài $DC$:", "12"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $BC=22\text{ cm}$. Độ dài $MN$:", r"11\text{ cm}"),
            (r"Đoạn thẳng $AB = 12\text{ cm}, CD = 16\text{ cm}$. Tỉ số $\dfrac{AB}{CD}$ bằng:", r"\dfrac{3}{4}"),
            (r"$\triangle ABC$ vuông tại $A$, trung tuyến $AM = 7\text{ cm}$. Cạnh huyền $BC$:", r"14\text{ cm}"),
        ],
        "c11_title": r"Rút gọn các phân thức đại số sau (với các mẫu khác $0$):",
        "c11": [
            (r"$\dfrac{3x + 2}{x - 1} + \dfrac{2x - 7}{x - 1}$", "5"),
            (r"$\dfrac{2}{x - 4} - \dfrac{16}{x^2 - 16}$", r"\dfrac{2}{x+4}"),
            (r"$\dfrac{x^2 - 16}{x + 5} \cdot \dfrac{2x + 10}{x - 4}$", "2(x+4)"),
            (r"$\dfrac{x^2 - 25}{x + 3} : \dfrac{x - 5}{4x + 12}$", "4(x+5)"),
            (r"$\left(\dfrac{1}{x - 4} + \dfrac{1}{x + 4}\right) \cdot \dfrac{x^2 - 16}{2x}$", "1"),
            (r"$\left(\dfrac{x}{x - 3} - \dfrac{9}{x^2 - 3x}\right) : \dfrac{x + 3}{x}$", "1"),
        ],
        "c12_title": r"Cho biểu thức $P = \dfrac{x + 2}{x - 1}$ ($x \ne 1$). Thực hiện các yêu cầu sau:",
        "c12": [
            (r"Tính giá trị của $P$ tại $x = 4$", "P = 2"),
            (r"Chứng minh $P = 1 + \dfrac{3}{x - 1}$", r"1 + \dfrac{3}{x-1}"),
            (r"Tìm $x$ để $P = 4$", "x = 2"),
            (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{2; 0; 4; -2\}"),
        ],
        "c13_stem": r"Giải hai bài toán ứng dụng Định lí Thalès và Đường trung bình sau:",
        "c13_a": r"Để đo chiều cao $AB$ của một cái cây, người ta cắm cọc $CD$ thẳng đứng cao $2\text{ m}$ ($CD \parallel AB$) sao cho bóng đỉnh cây và đỉnh cọc trùng tại $E$. Biết $EC = 3\text{ m}, CA = 12\text{ m}$ ($C \in EA$). Tính chiều cao $AB$.",
        "c13_b": r"Cho $\triangle DEF$ có $M, N$ lần lượt là trung điểm $DE, DF$. Trên tia đối tia $NM$ lấy $K$ sao cho $NK = NM$. Chứng minh $MN \parallel EF$, $MN = \dfrac{1}{2}EF$ và $MEFK$ là hình bình hành.",
        "c13_sol": r"a) $EA = 3 + 12 = 15\text{ m} \Rightarrow AB = 2 \cdot \frac{15}{3} = 10\text{ m}$. b) $MN$ là đường trung bình $\triangle DEF \Rightarrow MN \parallel EF, MN = \frac{1}{2}EF \Rightarrow MK = EF, MK \parallel EF \Rightarrow MEFK$ là hình bình hành.",
        "c14_stem": r"Cho hai số thực $x, y$ thỏa mãn $x + y = 10$. Tìm giá trị nhỏ nhất của biểu thức $A = x^2 + y^2$.",
        "c14_sol": r"$2A = (x+y)^2 + (x-y)^2 = 100 + (x-y)^2 \ge 100 \Rightarrow A \ge 50$. Vậy $\min A = 50$ khi $x = y = 5$.",
    },
    {
        "code": "104",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{4x - 3}{x^2 - 25}$ là:", r"x \ne \pm 5"),
            (r"Rút gọn phân thức $\dfrac{12x^2 y}{18x y^2}$ được:", r"\dfrac{2x}{3y}"),
            (r"Kết quả phép cộng $\dfrac{x + 4}{x - 4} + \dfrac{x - 12}{x - 4}$ ($x \ne 4$) là:", "2"),
            (r"Giá trị của phân thức $\dfrac{x + 1}{x - 4}$ tại $x = 9$ là:", "2"),
            (r"Phân thức nghịch đảo của $\dfrac{x - 2}{4x + 1}$ ($x \ne 2, -\tfrac{1}{4}$) là:", r"\dfrac{4x+1}{x-2}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD=6, DB=9, AE=8$. Độ dài $EC$:", "12"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=12, AC=18, BD=10$. Độ dài $DC$:", "15"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $BC=24\text{ cm}$. Độ dài $MN$:", r"12\text{ cm}"),
            (r"Đoạn thẳng $AB = 10\text{ cm}, CD = 25\text{ cm}$. Tỉ số $\dfrac{AB}{CD}$ bằng:", r"\dfrac{2}{5}"),
            (r"$\triangle ABC$ vuông tại $A$, trung tuyến $AM = 8\text{ cm}$. Cạnh huyền $BC$:", r"16\text{ cm}"),
        ],
        "c11_title": r"Rút gọn các phân thức đại số sau (với các mẫu khác $0$):",
        "c11": [
            (r"$\dfrac{4x + 1}{x - 2} + \dfrac{3x - 15}{x - 2}$", "7"),
            (r"$\dfrac{4}{x - 3} - \dfrac{24}{x^2 - 9}$", r"\dfrac{4}{x+3}"),
            (r"$\dfrac{x^2 - 25}{x + 2} \cdot \dfrac{3x + 6}{x - 5}$", "3(x+5)"),
            (r"$\dfrac{x^2 - 4}{x + 5} : \dfrac{x - 2}{2x + 10}$", "2(x+2)"),
            (r"$\left(\dfrac{1}{x - 5} + \dfrac{1}{x + 5}\right) \cdot \dfrac{x^2 - 25}{2x}$", "1"),
            (r"$\left(\dfrac{x}{x - 4} - \dfrac{16}{x^2 - 4x}\right) : \dfrac{x + 4}{x}$", "1"),
        ],
        "c12_title": r"Cho biểu thức $P = \dfrac{x + 1}{x - 4}$ ($x \ne 4$). Thực hiện các yêu cầu sau:",
        "c12": [
            (r"Tính giá trị của $P$ tại $x = 9$", "P = 2"),
            (r"Chứng minh $P = 1 + \dfrac{5}{x - 4}$", r"1 + \dfrac{5}{x-4}"),
            (r"Tìm $x$ để $P = 6$", "x = 5"),
            (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{5; 3; 9; -1\}"),
        ],
        "c13_stem": r"Giải hai bài toán ứng dụng Định lí Thalès và Đường trung bình sau:",
        "c13_a": r"Để đo chiều cao $AB$ của một cột điện, người ta cắm cọc $CD$ thẳng đứng cao $2\text{ m}$ ($CD \parallel AB$) sao cho bóng đỉnh cột và đỉnh cọc trùng tại $E$. Biết $EC = 2{,}5\text{ m}, CA = 12{,}5\text{ m}$ ($C \in EA$). Tính chiều cao $AB$.",
        "c13_b": r"Cho $\triangle PQR$ có $H, K$ lần lượt là trung điểm $PQ, PR$. Trên tia đối tia $KH$ lấy $M$ sao cho $KM = KH$. Chứng minh $HK \parallel QR$, $HK = \dfrac{1}{2}QR$ và $HQRM$ là hình bình hành.",
        "c13_sol": r"a) $EA = 2{,}5 + 12{,}5 = 15\text{ m} \Rightarrow AB = 2 \cdot \frac{15}{2{,}5} = 12\text{ m}$. b) $HK$ là đường trung bình $\triangle PQR \Rightarrow HK \parallel QR, HK = \frac{1}{2}QR \Rightarrow HM = QR, HM \parallel QR \Rightarrow HQRM$ là hình bình hành.",
        "c14_stem": r"Cho hai số thực $x, y$ thỏa mãn $x + y = 12$. Tìm giá trị nhỏ nhất của biểu thức $A = x^2 + y^2$.",
        "c14_sol": r"$2A = (x+y)^2 + (x-y)^2 = 144 + (x-y)^2 \ge 144 \Rightarrow A \ge 72$. Vậy $\min A = 72$ khi $x = y = 6$.",
    },
]

# Make 101 B2 Câu 10 even cleaner (same clean style as 102-104)
BUOI_2[0]["short"][9] = (r"$\triangle ABC$ vuông tại $A$, trung tuyến $AM = 5\text{ cm}$. Cạnh huyền $BC$:", r"10\text{ cm}")


def verify_all():
    x, y = sp.symbols("x y")
    # Buoi 1 C11 & C12
    assert sp.simplify((x + 3)**2 - (x - 2)*(x + 2) - (6*x + 13)) == 0
    assert sp.simplify((2*x - 1)**2 - 4*x*(x - 3) - (8*x + 1)) == 0
    assert sp.simplify((x + 2)*(x**2 - 2*x + 4) - x**3 - 8) == 0
    assert sp.simplify(x**2 - 4*y**2 + 2*x + 4*y - (x + 2*y)*(x - 2*y + 2)) == 0
    assert sp.solve((x + 4)**2 - x*(x - 2) - 36, x) == [2]
    assert sp.solve((x + 3)**2 - x*(x - 4) - 29, x) == [2]
    assert sp.solve((x + 5)**2 - x*(x - 2) - 49, x) == [2]
    assert sp.solve((x + 2)**2 - x*(x - 6) - 34, x) == [3]
    # Buoi 2 C11 symbolic verification
    assert sp.simplify(2/(x - 3) - 12/(x**2 - 9) - 2/(x + 3)) == 0
    assert sp.simplify(3/(x - 2) - 12/(x**2 - 4) - 3/(x + 2)) == 0
    assert sp.simplify(2/(x - 4) - 16/(x**2 - 16) - 2/(x + 4)) == 0
    assert sp.simplify(4/(x - 3) - 24/(x**2 - 9) - 4/(x + 3)) == 0
    for k in (1, 2, 3, 4):
        expr = (x/(x - k) - k*k/(x**2 - k*x)) / ((x + k)/x)
        assert sp.simplify(expr - 1) == 0
    print("ALL LOP8 TUAN 16 SYMPY CHECKS PASSED 100%!")


def write_answer_md(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    md = [f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 8 - TUẦN 16 - BUỔI {buoi_num}\n\n"]
    md.append("## I. BẢNG ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 ĐIỂM — 0,25Đ/CÂU)\n\n")
    md.append("| Câu | Mã 101 | Mã 102 | Mã 103 | Mã 104 |\n| :---: | :---: | :---: | :---: | :---: |\n")
    for qi in range(10):
        row = [f"**Câu {qi+1}**"] + [f"${d['short'][qi][1]}$" for d in codes_data]
        md.append("| " + " | ".join(row) + " |\n")

    md.append("\n## II. ĐÁP ÁN CHI TIẾT CÂU TỰ LUẬN (7,5 ĐIỂM)\n\n")
    for d in codes_data:
        md.append(f"### MÃ ĐỀ {d['code']}\n")
        md.append("- **Câu 11 (3,0đ — 0,5đ/ý):** " + "; ".join(f"{chr(97+i)}) `${ans}$`" for i, (_, ans) in enumerate(d["c11"])) + "\n")
        md.append("- **Câu 12 (2,0đ — 0,5đ/ý):** " + "; ".join(f"{chr(97+i)}) `${ans}$`" for i, (_, ans) in enumerate(d["c12"])) + "\n")
        md.append(f"- **Câu 13 (2,0đ — mỗi ý 1,0đ, chia nhỏ đến 0,25đ):** {d['c13_sol']}\n")
        md.append(f"- **Câu 14 (0,5đ — chia bước 0,25đ + 0,25đ):** {d['c14_sol']}\n\n")
    out = os.path.join(sub, "DAP_AN_VA_THANG_DIEM.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("".join(md))


def compile_session(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    fname = f"Phieu_Kiem_Tra_Tuan_16_Buoi_0{buoi_num}.tex"
    tex_path = os.path.join(sub, fname)
    pdf_path = tex_path[:-4] + ".pdf"
    candidates = [
        (6, 7, 5, 6, 11, 7),
        (6, 6, 5, 6, 10, 7),
        (6, 6, 5, 5, 10, 7),
        (5, 6, 5, 5, 10, 7),
        (5, 6, 5, 5, 9, 7),
        (5, 5, 5, 5, 9, 6),
        (5, 5, 4, 5, 9, 6),
    ]
    for dk11, dk11_last, dk12a, dk12b, dk13, dk14 in candidates:
        tex = build_tex(buoi_num, codes_data, dk11, dk11_last, dk12a, dk12b, dk13, dk14)
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(tex)
        for _ in range(2):
            subprocess.run(["pdflatex", "-interaction=nonstopmode", fname], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext in (".aux", ".log", ".thm"):
            p = tex_path[:-4] + ext
            if os.path.exists(p):
                os.remove(p)
        doc = pymupdf.open(pdf_path)
        n = len(doc)
        doc.close()
        print(f"LOP8 T16 B{buoi_num} (11={dk11}/{dk11_last}, 12={dk12a}/{dk12b}, 13={dk13}, 14={dk14}) => {n} pages")
        if n == 8:
            write_answer_md(buoi_num, codes_data)
            return
    raise RuntimeError(f"LOP8 T16 B{buoi_num} failed to hit 8 pages!")


if __name__ == "__main__":
    verify_all()
    compile_session(1, BUOI_1)
    compile_session(2, BUOI_2)
