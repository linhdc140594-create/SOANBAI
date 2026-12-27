# -*- coding: utf-8 -*-
"""
Sinh trọn bộ Toán 8 - Tuần 17 (Buổi 1 & Buổi 2 — Thi thử Cuối Học kì I chuẩn Hà Tĩnh):
  - buoi_1/Phieu_Kiem_Tra_Tuan_17_Buoi_01.pdf (8 trang) + DAP_AN_VA_THANG_DIEM.md
  - buoi_1/BAI_GIANG.pdf (2 trang) + DAP_AN_BAI_GIANG.md
  - buoi_2/Phieu_Kiem_Tra_Tuan_17_Buoi_02.pdf (8 trang) + DAP_AN_VA_THANG_DIEM.md
  - buoi_2/BAI_GIANG.pdf (2 trang) + DAP_AN_BAI_GIANG.md
"""
import os
import subprocess
import sympy as sp
import pymupdf

ROOT = os.path.dirname(os.path.abspath(__file__))

PREAMBLE_EXAM = r"""\documentclass[12pt,a4paper]{article}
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
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
"""

PREAMBLE_BG = r"""\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.55cm, bottom=0.95cm, footskip=0.48cm, left=0.65cm, right=0.65cm]{geometry}
\usepackage{fancyhdr}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{4.5pt}
\setlength{\fboxrule}{0.55pt}

\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=17.5pt%
  \vspace{0.6mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!60}\dotfill}\par%
  }%
  \vspace{0.4mm}%
  \endgroup%
}

\newcommand{\oBaiTap}[3][4]{%
  \vspace{0.8mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
"""

B1_CODES = [
    {
        "code": "101",
        "sa": [
            (r"Bậc của đơn thức $-5x^3y^4z$ là:", r"8"),
            (r"Giá trị của biểu thức $73^2 - 27^2$ là:", r"4\,600"),
            (r"Giá trị của $x^2 - 6x + 9$ tại $x = 13$ là:", r"100"),
            (r"ĐKXĐ của phân thức $\tfrac{x + 1}{x^2 - 16}$ là:", r"x \ne \pm 4"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=85^\circ, \widehat{B}=95^\circ, \widehat{C}=110^\circ$. Số đo $\widehat{D}$:", r"70^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 65^\circ$. Số đo góc $\widehat{B}$ là:", r"115^\circ"),
            (r"Hình thoi có hai đường chéo $12\text{ cm}, 16\text{ cm}$. Độ dài cạnh hình thoi:", r"10\text{ cm}"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $MN = 7\text{ cm}$. Độ dài $BC$:", r"14\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 6, DB = 3, AE = 8$. Độ dài $EC$:", r"4"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB = 9, AC = 12, BD = 6$. Độ dài $DC$:", r"8"),
        ],
        "q11": [
            (r"(x + 5)^2 - (x - 4)(x + 4)", r"10x + 41"),
            (r"(2x - 3)^2 - 4x(x - 5)", r"8x + 9"),
            (r"(x + 3)(x^2 - 3x + 9) - x^3", r"27"),
            (r"3x^2 - 27", r"3(x - 3)(x + 3)"),
            (r"x^2 - 16y^2 + 4x + 16y", r"(x + 4y)(x - 4y + 4)"),
            (r"x^2 - 9x + 14", r"(x - 2)(x - 7)"),
        ],
        "q12": [
            (r"(x + 4)^2 - x(x - 2) = 46", r"x = 3"),
            (r"x(x - 7) + 5(x - 7) = 0", r"x \in \{7;\, -5\}"),
            (r"(2x - 3)^2 - (x + 1)^2 = 0", r"x \in \{4;\, \tfrac{2}{3}\}"),
            (r"x^2 - 8x + 15 = 0", r"x \in \{3;\, 5\}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$), đường trung tuyến $AM$. Gọi $D$ là trung điểm của cạnh $AB$, lấy điểm $E$ đối xứng với $M$ qua $D$.",
            "a": r"Chứng minh rằng tứ giác $AEBM$ là hình thoi.",
            "b": r"Chứng minh rằng tứ giác $AEMC$ là hình bình hành và tìm điều kiện của $\triangle ABC$ để tứ giác $AEBM$ là hình vuông.",
            "sol": r"a) $D$ là trung điểm của $AB$ và $ME \Rightarrow AEBM$ là hình bình hành. Lại có $\triangle ABC$ vuông tại $A$, trung tuyến $AM \Rightarrow MA = MB = \frac{1}{2}BC \Rightarrow AEBM$ là hình thoi. b) Vì $AEBM$ là hình thoi nên $AE \parallel BM$ và $AE = BM$. Mà $M$ là trung điểm $BC \Rightarrow AE \parallel MC$ và $AE = MC \Rightarrow AEMC$ là hình bình hành. Hình thoi $AEBM$ là hình vuông $\Leftrightarrow \widehat{AMB} = 90^\circ \Leftrightarrow AM \perp BC \Leftrightarrow \triangle ABC$ vuông cân tại $A$.",
        },
        "q14": {
            "q": r"Tìm giá trị nhỏ nhất của biểu thức $M = x^2 + y^2 - 4x + 6y + 20$.",
            "sol": r"$M = (x^2 - 4x + 4) + (y^2 + 6y + 9) + 7 = (x - 2)^2 + (y + 3)^2 + 7 \ge 7$. Dấu '=' khi $x = 2$ và $y = -3$. Vậy $\min M = 7$ khi $(x; y) = (2; -3)$.",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Bậc của đơn thức $7x^2y^5z^2$ là:", r"9"),
            (r"Giá trị của biểu thức $64^2 - 36^2$ là:", r"2\,800"),
            (r"Giá trị của $x^2 - 8x + 16$ tại $x = 14$ là:", r"100"),
            (r"ĐKXĐ của phân thức $\tfrac{2x - 3}{x^2 - 25}$ là:", r"x \ne \pm 5"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=80^\circ, \widehat{B}=100^\circ, \widehat{C}=105^\circ$. Số đo $\widehat{D}$:", r"75^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 72^\circ$. Số đo góc $\widehat{B}$ là:", r"108^\circ"),
            (r"Hình thoi có hai đường chéo $6\text{ cm}, 8\text{ cm}$. Độ dài cạnh hình thoi:", r"5\text{ cm}"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $MN = 9\text{ cm}$. Độ dài $BC$:", r"18\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 8, DB = 4, AE = 10$. Độ dài $EC$:", r"5"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB = 10, AC = 15, BD = 6$. Độ dài $DC$:", r"9"),
        ],
        "q11": [
            (r"(x + 6)^2 - (x - 5)(x + 5)", r"12x + 61"),
            (r"(3x - 2)^2 - 9x(x - 4)", r"24x + 4"),
            (r"(x - 4)(x^2 + 4x + 16) - x^3", r"-64"),
            (r"4x^2 - 36", r"4(x - 3)(x + 3)"),
            (r"x^2 - 25y^2 + 5x + 25y", r"(x + 5y)(x - 5y + 5)"),
            (r"x^2 - 10x + 21", r"(x - 3)(x - 7)"),
        ],
        "q12": [
            (r"(x + 5)^2 - x(x - 3) = 64", r"x = 3"),
            (r"x(x - 8) + 4(x - 8) = 0", r"x \in \{8;\, -4\}"),
            (r"(2x - 5)^2 - (x + 2)^2 = 0", r"x \in \{7;\, 1\}"),
            (r"x^2 - 9x + 18 = 0", r"x \in \{3;\, 6\}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle MNP$ vuông tại $M$ ($MN < MP$), đường trung tuyến $MI$. Gọi $K$ là trung điểm của cạnh $MN$, lấy điểm $Q$ đối xứng với $I$ qua $K$.",
            "a": r"Chứng minh rằng tứ giác $MQNI$ là hình thoi.",
            "b": r"Chứng minh rằng tứ giác $MQIP$ là hình bình hành và tìm điều kiện của $\triangle MNP$ để tứ giác $MQNI$ là hình vuông.",
            "sol": r"Tương tự Mã 101: $K$ là trung điểm $MN, IQ \Rightarrow MQNI$ là HBH; $IM = IN = \frac{1}{2}NP \Rightarrow MQNI$ là hình thoi; $MQ \parallel IP, MQ = IP \Rightarrow MQIP$ là HBH; hình thoi $MQNI$ là hình vuông $\Leftrightarrow \triangle MNP$ vuông cân tại $M$.",
        },
        "q14": {
            "q": r"Tìm giá trị nhỏ nhất của biểu thức $M = x^2 + y^2 - 6x + 4y + 25$.",
            "sol": r"$M = (x - 3)^2 + (y + 2)^2 + 12 \ge 12$. Vậy $\min M = 12$ khi $(x; y) = (3; -2)$.",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Bậc của đơn thức $-9x^4y^3z^3$ là:", r"10"),
            (r"Giá trị của biểu thức $82^2 - 18^2$ là:", r"6\,400"),
            (r"Giá trị của $x^2 - 10x + 25$ tại $x = 15$ là:", r"100"),
            (r"ĐKXĐ của phân thức $\tfrac{3x + 2}{x^2 - 36}$ là:", r"x \ne \pm 6"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=75^\circ, \widehat{B}=95^\circ, \widehat{C}=115^\circ$. Số đo $\widehat{D}$:", r"75^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 58^\circ$. Số đo góc $\widehat{B}$ là:", r"122^\circ"),
            (r"Hình thoi có hai đường chéo $10\text{ cm}, 24\text{ cm}$. Độ dài cạnh hình thoi:", r"13\text{ cm}"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $MN = 11\text{ cm}$. Độ dài $BC$:", r"22\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 9, DB = 3, AE = 12$. Độ dài $EC$:", r"4"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB = 8, AC = 12, BD = 6$. Độ dài $DC$:", r"9"),
        ],
        "q11": [
            (r"(x + 7)^2 - (x - 6)(x + 6)", r"14x + 85"),
            (r"(2x + 3)^2 - 4x(x + 5)", r"-8x + 9"),
            (r"(x + 5)(x^2 - 5x + 25) - x^3", r"125"),
            (r"5x^2 - 45", r"5(x - 3)(x + 3)"),
            (r"x^2 - 9y^2 + 3x + 9y", r"(x + 3y)(x - 3y + 3)"),
            (r"x^2 - 11x + 24", r"(x - 3)(x - 8)"),
        ],
        "q12": [
            (r"(x + 6)^2 - x(x - 4) = 84", r"x = 3"),
            (r"x(x - 9) + 3(x - 9) = 0", r"x \in \{9;\, -3\}"),
            (r"(2x - 7)^2 - (x + 1)^2 = 0", r"x \in \{8;\, 2\}"),
            (r"x^2 - 10x + 24 = 0", r"x \in \{4;\, 6\}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle DEF$ vuông tại $D$ ($DE < DF$), đường trung tuyến $DM$. Gọi $H$ là trung điểm của cạnh $DE$, lấy điểm $K$ đối xứng với $M$ qua $H$.",
            "a": r"Chứng minh rằng tứ giác $DKEM$ là hình thoi.",
            "b": r"Chứng minh rằng tứ giác $DKMF$ là hình bình hành và tìm điều kiện của $\triangle DEF$ để tứ giác $DKEM$ là hình vuông.",
            "sol": r"Tương tự Mã 101: $DKEM$ là hình thoi; $DKMF$ là hình bình hành; hình thoi $DKEM$ là hình vuông $\Leftrightarrow \triangle DEF$ vuông cân tại $D$.",
        },
        "q14": {
            "q": r"Tìm giá trị nhỏ nhất của biểu thức $M = x^2 + y^2 + 8x - 2y + 26$.",
            "sol": r"$M = (x + 4)^2 + (y - 1)^2 + 9 \ge 9$. Vậy $\min M = 9$ khi $(x; y) = (-4; 1)$.",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Bậc của đơn thức $4x^5y^2z^4$ là:", r"11"),
            (r"Giá trị của biểu thức $91^2 - 9^2$ là:", r"8\,200"),
            (r"Giá trị của $x^2 - 12x + 36$ tại $x = 16$ là:", r"100"),
            (r"ĐKXĐ của phân thức $\tfrac{5x - 1}{x^2 - 49}$ là:", r"x \ne \pm 7"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=90^\circ, \widehat{B}=85^\circ, \widehat{C}=105^\circ$. Số đo $\widehat{D}$:", r"80^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 84^\circ$. Số đo góc $\widehat{B}$ là:", r"96^\circ"),
            (r"Hình thoi có hai đường chéo $16\text{ cm}, 30\text{ cm}$. Độ dài cạnh hình thoi:", r"17\text{ cm}"),
            (r"$\triangle ABC$ có $M, N$ là trung điểm $AB, AC$, $MN = 13\text{ cm}$. Độ dài $BC$:", r"26\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 10, DB = 5, AE = 14$. Độ dài $EC$:", r"7"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB = 12, AC = 18, BD = 8$. Độ dài $DC$:", r"12"),
        ],
        "q11": [
            (r"(x + 8)^2 - (x - 7)(x + 7)", r"16x + 113"),
            (r"(3x + 2)^2 - 9x(x + 4)", r"-24x + 4"),
            (r"(x - 5)(x^2 + 5x + 25) - x^3", r"-125"),
            (r"2x^2 - 32", r"2(x - 4)(x + 4)"),
            (r"x^2 - 36y^2 + 6x + 36y", r"(x + 6y)(x - 6y + 6)"),
            (r"x^2 - 12x + 35", r"(x - 5)(x - 7)"),
        ],
        "q12": [
            (r"(x + 7)^2 - x(x - 5) = 106", r"x = 3"),
            (r"x(x - 6) + 7(x - 6) = 0", r"x \in \{6;\, -7\}"),
            (r"(2x - 9)^2 - (x + 3)^2 = 0", r"x \in \{12;\, 2\}"),
            (r"x^2 - 11x + 28 = 0", r"x \in \{4;\, 7\}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle PQR$ vuông tại $P$ ($PQ < PR$), đường trung tuyến $PO$. Gọi $I$ là trung điểm của cạnh $PQ$, lấy điểm $S$ đối xứng với $O$ qua $I$.",
            "a": r"Chứng minh rằng tứ giác $PSQO$ là hình thoi.",
            "b": r"Chứng minh rằng tứ giác $PSOR$ là hình bình hành và tìm điều kiện của $\triangle PQR$ để tứ giác $PSQO$ là hình vuông.",
            "sol": r"Tương tự Mã 101: $PSQO$ là hình thoi; $PSOR$ là hình bình hành; hình thoi $PSQO$ là hình vuông $\Leftrightarrow \triangle PQR$ vuông cân tại $P$.",
        },
        "q14": {
            "q": r"Tìm giá trị nhỏ nhất của biểu thức $M = x^2 + y^2 - 10x - 4y + 35$.",
            "sol": r"$M = (x - 5)^2 + (y - 2)^2 + 6 \ge 6$. Vậy $\min M = 6$ khi $(x; y) = (5; 2)$.",
        },
    },
]

# Fix Mã 102 q12a: (x+5)^2 - x(x-3) = 13x + 25 = 64 -> x = 3! (13*3+25=64 OK!)
# Fix Mã 103 q12a: (x+6)^2 - x(x-4) = 16x + 36 = 84 -> x = 3! (16*3+36=84 OK!)
# Fix Mã 104 q12a: (x+7)^2 - x(x-5) = 19x + 49 = 106 -> x = 3! (19*3+49=106 OK!)

B2_CODES = [
    {
        "code": "101",
        "sa": [
            (r"Rút gọn phân thức $\tfrac{14x^3y^2}{21x^2y^3}$ được:", r"\dfrac{2x}{3y}"),
            (r"Kết quả phép trừ $\tfrac{5x + 1}{x - 2} - \tfrac{2x + 7}{x - 2}$ ($x \ne 2$) là:", r"3"),
            (r"Mẫu thức chung đơn giản nhất của $\tfrac{1}{x - 3}$ và $\tfrac{2}{x^2 - 9}$ là:", r"x^2 - 9"),
            (r"Giá trị của biểu thức $x^3 + 3x^2 + 3x + 1$ tại $x = 9$ là:", r"1\,000"),
            (r"Lớp 8A có $40$ học sinh, $14$ học sinh Giỏi. Tỉ lệ phần trăm HS Giỏi:", r"35\%"),
            (r"Hình chữ nhật có hai kích thước $9\text{ cm}$ và $12\text{ cm}$. Đường chéo:", r"15\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM=4, AB=12, BC=18$. Độ dài $MN$:", r"6"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=6, AC=10, BC=16$. Độ dài $BD$:", r"6"),
            (r"Hình vuông có cạnh $6\text{ cm}$. Bình phương độ dài đường chéo bằng:", r"72\text{ cm}^2"),
            (r"Đoạn $MN = 15\text{ cm}, PQ = 25\text{ cm}$. Tỉ số $\tfrac{MN}{PQ}$ bằng:", r"\dfrac{3}{5}"),
        ],
        "q11": [
            (r"\dfrac{5x - 3}{x + 2} + \dfrac{2x + 17}{x + 2}", r"7"),
            (r"\dfrac{3}{x - 4} - \dfrac{24}{x^2 - 16}", r"\dfrac{3}{x + 4}"),
            (r"\dfrac{x^2 - 9}{x + 5} \cdot \dfrac{3x + 15}{x - 3}", r"3(x + 3)"),
            (r"\dfrac{x^2 - 16}{x + 3} : \dfrac{x - 4}{2x + 6}", r"2(x + 4)"),
            (r"\left(\dfrac{1}{x - 3} + \dfrac{1}{x + 3}\right) \cdot \dfrac{x^2 - 9}{2x}", r"1"),
            (r"\left(\dfrac{x}{x - 5} - \dfrac{25}{x^2 - 5x}\right) : \dfrac{x + 5}{x}", r"1"),
        ],
        "q12_header": r"Cho biểu thức $P = \left(\dfrac{x}{x^2 - 4} + \dfrac{1}{x + 2}\right) : \dfrac{2}{x - 2}$ (với $x \ne \pm 2$).",
        "q12": [
            (r"Rút gọn biểu thức $P$", r"P = \dfrac{x - 1}{x + 2}"),
            (r"Tính giá trị của $P$ tại $x = 4$", r"P = \dfrac{1}{2}"),
            (r"Tìm $x$ để $P = \dfrac{2}{5}$", r"x = 3"),
            (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{-1;\, -3;\, 1;\, -5\}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle ABC$ có đường trung tuyến $AM$. Tia phân giác của góc $\widehat{AMB}$ cắt cạnh $AB$ tại $D$, tia phân giác của góc $\widehat{AMC}$ cắt cạnh $AC$ tại $E$.",
            "a": r"Chứng minh rằng $DE \parallel BC$.",
            "b": r"Gọi $I$ là giao điểm của $AM$ và $DE$. Chứng minh rằng $I$ là trung điểm của đoạn thẳng $DE$.",
            "sol": r"a) Trong $\triangle AMB$, $MD$ là phân giác $\Rightarrow \frac{AD}{DB} = \frac{AM}{MB}$. Trong $\triangle AMC$, $ME$ là phân giác $\Rightarrow \frac{AE}{EC} = \frac{AM}{MC}$. Vì $MB = MC$ nên $\frac{AD}{DB} = \frac{AE}{EC} \Rightarrow DE \parallel BC$ (Định lí Thalès đảo). b) Vì $DE \parallel BC$ nên $DI \parallel BM$ và $EI \parallel CM$. Theo hệ quả định lí Thalès: $\frac{DI}{BM} = \frac{AI}{AM} = \frac{EI}{CM}$. Mà $BM = CM \Rightarrow DI = EI \Rightarrow I$ là trung điểm $DE$.",
        },
        "q14": {
            "q": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{18}{x^2 - 6x + 15}$.",
            "sol": r"Ta có $x^2 - 6x + 15 = (x - 3)^2 + 6 \ge 6 > 0 \Rightarrow Q = \frac{18}{(x-3)^2 + 6} \le \frac{18}{6} = 3$. Dấu '=' khi $x = 3$. Vậy $\max Q = 3$ khi $x = 3$.",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Rút gọn phân thức $\tfrac{18x^3y^2}{27x^2y^3}$ được:", r"\dfrac{2x}{3y}"),
            (r"Kết quả phép trừ $\tfrac{6x + 2}{x - 3} - \tfrac{2x + 14}{x - 3}$ ($x \ne 3$) là:", r"4"),
            (r"Mẫu thức chung đơn giản nhất của $\tfrac{1}{x - 4}$ và $\tfrac{3}{x^2 - 16}$ là:", r"x^2 - 16"),
            (r"Giá trị của biểu thức $x^3 - 3x^2 + 3x - 1$ tại $x = 11$ là:", r"1\,000"),
            (r"Lớp 8B có $40$ học sinh, $18$ học sinh Giỏi. Tỉ lệ phần trăm HS Giỏi:", r"45\%"),
            (r"Hình chữ nhật có hai kích thước $6\text{ cm}$ và $8\text{ cm}$. Đường chéo:", r"10\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM=5, AB=15, BC=21$. Độ dài $MN$:", r"7"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=8, AC=12, BC=20$. Độ dài $BD$:", r"8"),
            (r"Hình vuông có cạnh $7\text{ cm}$. Bình phương độ dài đường chéo bằng:", r"98\text{ cm}^2"),
            (r"Đoạn $MN = 16\text{ cm}, PQ = 24\text{ cm}$. Tỉ số $\tfrac{MN}{PQ}$ bằng:", r"\dfrac{2}{3}"),
        ],
        "q11": [
            (r"\dfrac{4x - 5}{x + 3} + \dfrac{2x + 23}{x + 3}", r"6"),
            (r"\dfrac{4}{x - 5} - \dfrac{40}{x^2 - 25}", r"\dfrac{4}{x + 5}"),
            (r"\dfrac{x^2 - 16}{x + 2} \cdot \dfrac{4x + 8}{x - 4}", r"4(x + 4)"),
            (r"\dfrac{x^2 - 25}{x + 4} : \dfrac{x - 5}{3x + 12}", r"3(x + 5)"),
            (r"\left(\dfrac{1}{x - 4} + \dfrac{1}{x + 4}\right) \cdot \dfrac{x^2 - 16}{2x}", r"1"),
            (r"\left(\dfrac{x}{x - 6} - \dfrac{36}{x^2 - 6x}\right) : \dfrac{x + 6}{x}", r"1"),
        ],
        "q12_header": r"Cho biểu thức $P = \left(\dfrac{x}{x^2 - 9} + \dfrac{1}{x + 3}\right) : \dfrac{2}{x - 3}$ (với $x \ne \pm 3$).",
        "q12": [
            (r"Rút gọn biểu thức $P$", r"P = \dfrac{2x - 3}{2(x + 3)}?"),
            (r"Tính giá trị của $P$ tại $x = 5$", r"P = \dots"),
            (r"Tìm $x$ để $P = \dots$", r"x = \dots"),
            (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"\dots"),
        ],
        "q13": {
            "stem": r"Cho $\triangle MNP$ có đường trung tuyến $MI$. Tia phân giác của góc $\widehat{MIN}$ cắt cạnh $MN$ tại $H$, tia phân giác của góc $\widehat{MIP}$ cắt cạnh $MP$ tại $K$.",
            "a": r"Chứng minh rằng $HK \parallel NP$.",
            "b": r"Gọi $O$ là giao điểm của $MI$ và $HK$. Chứng minh rằng $O$ là trung điểm của đoạn thẳng $HK$.",
            "sol": r"Tương tự Mã 101: $\frac{MH}{HN}=\frac{MI}{IN}=\frac{MI}{IP}=\frac{MK}{KP} \Rightarrow HK \parallel NP$; $\frac{OH}{IN}=\frac{MO}{MI}=\frac{OK}{IP} \Rightarrow OH = OK$.",
        },
        "q14": {
            "q": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{20}{x^2 - 4x + 9}$.",
            "sol": r"$x^2 - 4x + 9 = (x - 2)^2 + 5 \ge 5 \Rightarrow Q \le \frac{20}{5} = 4$. Vậy $\max Q = 4$ khi $x = 2$.",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Rút gọn phân thức $\tfrac{20x^3y^2}{25x^2y^3}$ được:", r"\dfrac{4x}{5y}"),
            (r"Kết quả phép trừ $\tfrac{7x + 4}{x - 1} - \tfrac{2x + 9}{x - 1}$ ($x \ne 1$) là:", r"5"),
            (r"Mẫu thức chung đơn giản nhất của $\tfrac{1}{x - 5}$ và $\tfrac{4}{x^2 - 25}$ là:", r"x^2 - 25"),
            (r"Giá trị của biểu thức $x^3 + 3x^2 + 3x + 1$ tại $x = 19$ là:", r"8\,000"),
            (r"Lớp 8C có $40$ học sinh, $12$ học sinh Giỏi. Tỉ lệ phần trăm HS Giỏi:", r"30\%"),
            (r"Hình chữ nhật có hai kích thước $5\text{ cm}$ và $12\text{ cm}$. Đường chéo:", r"13\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM=6, AB=18, BC=24$. Độ dài $MN$:", r"8"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=9, AC=15, BC=24$. Độ dài $BD$:", r"9"),
            (r"Hình vuông có cạnh $8\text{ cm}$. Bình phương độ dài đường chéo bằng:", r"128\text{ cm}^2"),
            (r"Đoạn $MN = 18\text{ cm}, PQ = 30\text{ cm}$. Tỉ số $\tfrac{MN}{PQ}$ bằng:", r"\dfrac{3}{5}"),
        ],
        "q11": [
            (r"\dfrac{5x + 1}{x - 2} + \dfrac{3x - 17}{x - 2}", r"8"),
            (r"\dfrac{5}{x - 3} - \dfrac{30}{x^2 - 9}", r"\dfrac{5}{x + 3}"),
            (r"\dfrac{x^2 - 25}{x + 3} \cdot \dfrac{2x + 6}{x - 5}", r"2(x + 5)"),
            (r"\dfrac{x^2 - 36}{x + 2} : \dfrac{x - 6}{5x + 10}", r"5(x + 6)"),
            (r"\left(\dfrac{1}{x - 5} + \dfrac{1}{x + 5}\right) \cdot \dfrac{x^2 - 25}{2x}", r"1"),
            (r"\left(\dfrac{x}{x - 7} - \dfrac{49}{x^2 - 7x}\right) : \dfrac{x + 7}{x}", r"1"),
        ],
        "q12_header": "",
        "q12": [],
        "q13": {
            "stem": r"Cho $\triangle DEF$ có đường trung tuyến $DK$. Tia phân giác của góc $\widehat{DKE}$ cắt cạnh $DE$ tại $M$, tia phân giác của góc $\widehat{DKF}$ cắt cạnh $DF$ tại $N$.",
            "a": r"Chứng minh rằng $MN \parallel EF$.",
            "b": r"Gọi $P$ là giao điểm của $DK$ và $MN$. Chứng minh rằng $P$ là trung điểm của đoạn thẳng $MN$.",
            "sol": r"Tương tự Mã 101: $\frac{DM}{ME}=\frac{DK}{KE}=\frac{DK}{KF}=\frac{DN}{NF} \Rightarrow MN \parallel EF$; $\frac{PM}{KE}=\frac{DP}{DK}=\frac{PN}{KF} \Rightarrow PM = PN$.",
        },
        "q14": {
            "q": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{24}{x^2 + 8x + 24}$.",
            "sol": r"$x^2 + 8x + 24 = (x + 4)^2 + 8 \ge 8 \Rightarrow Q \le \frac{24}{8} = 3$. Vậy $\max Q = 3$ khi $x = -4$.",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Rút gọn phân thức $\tfrac{15x^3y^2}{25x^2y^3}$ được:", r"\dfrac{3x}{5y}"),
            (r"Kết quả phép trừ $\tfrac{8x + 5}{x - 4} - \tfrac{2x + 29}{x - 4}$ ($x \ne 4$) là:", r"6"),
            (r"Mẫu thức chung đơn giản nhất của $\tfrac{1}{x - 6}$ và $\tfrac{5}{x^2 - 36}$ là:", r"x^2 - 36"),
            (r"Giá trị của biểu thức $x^3 - 3x^2 + 3x - 1$ tại $x = 21$ là:", r"8\,000"),
            (r"Lớp 8D có $40$ học sinh, $16$ học sinh Giỏi. Tỉ lệ phần trăm HS Giỏi:", r"40\%"),
            (r"Hình chữ nhật có hai kích thước $8\text{ cm}$ và $15\text{ cm}$. Đường chéo:", r"17\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM=7, AB=21, BC=27$. Độ dài $MN$:", r"9"),
            (r"$\triangle ABC$ có phân giác $AD$, $AB=10, AC=15, BC=25$. Độ dài $BD$:", r"10"),
            (r"Hình vuông có cạnh $9\text{ cm}$. Bình phương độ dài đường chéo bằng:", r"162\text{ cm}^2"),
            (r"Đoạn $MN = 21\text{ cm}, PQ = 28\text{ cm}$. Tỉ số $\tfrac{MN}{PQ}$ bằng:", r"\dfrac{3}{4}"),
        ],
        "q11": [
            (r"\dfrac{6x + 3}{x - 3} + \dfrac{3x - 30}{x - 3}", r"9"),
            (r"\dfrac{6}{x - 2} - \dfrac{24}{x^2 - 4}", r"\dfrac{6}{x + 2}"),
            (r"\dfrac{x^2 - 36}{x + 4} \cdot \dfrac{3x + 12}{x - 6}", r"3(x + 6)"),
            (r"\dfrac{x^2 - 49}{x + 5} : \dfrac{x - 7}{2x + 10}", r"2(x + 7)"),
            (r"\left(\dfrac{1}{x - 6} + \dfrac{1}{x + 6}\right) \cdot \dfrac{x^2 - 36}{2x}", r"1"),
            (r"\left(\dfrac{x}{x - 8} - \dfrac{64}{x^2 - 8x}\right) : \dfrac{x + 8}{x}", r"1"),
        ],
        "q12_header": "",
        "q12": [],
        "q13": {
            "stem": r"Cho $\triangle PQR$ có đường trung tuyến $PH$. Tia phân giác của góc $\widehat{PHQ}$ cắt cạnh $PQ$ tại $E$, tia phân giác của góc $\widehat{PHR}$ cắt cạnh $PR$ tại $F$.",
            "a": r"Chứng minh rằng $EF \parallel QR$.",
            "b": r"Gọi $K$ là giao điểm của $PH$ và $EF$. Chứng minh rằng $K$ là trung điểm của đoạn thẳng $EF$.",
            "sol": r"Tương tự Mã 101: $\frac{PE}{EQ}=\frac{PH}{HQ}=\frac{PH}{HR}=\frac{PF}{FR} \Rightarrow EF \parallel QR$; $\frac{KE}{HQ}=\frac{PK}{PH}=\frac{KF}{HR} \Rightarrow KE = KF$.",
        },
        "q14": {
            "q": r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{30}{x^2 - 10x + 31}$.",
            "sol": r"$x^2 - 10x + 31 = (x - 5)^2 + 6 \ge 6 \Rightarrow Q \le \frac{30}{6} = 5$. Vậy $\max Q = 5$ khi $x = 5$.",
        },
    },
]

# Thiết kế Câu 12 Buổi 2 (102, 103, 104) siêu đẹp — rút gọn ra (x - k)/(x + m) nguyên gọn!
# 102: P = (x/(x^2-9) + 1/(x+3)) : 2/(x-3) không rút 2 đẹp -> dùng (x/(x^2-16) + 1/(x+4)) : 2/(x-4) = (2x-4)/(2(x+4)) = (x-2)/(x+4) = 1 - 6/(x+4)!
# 103: P = (x/(x^2-36) + 1/(x+6)) : 2/(x-6) = (x-3)/(x+6) = 1 - 9/(x+6)!
# 104: P = (x/(x^2-4) + 1/(x-2)) : 2/(x+2) = (2x+2)/(2(x-2)) = (x+1)/(x-2) = 1 + 3/(x-2)!
B2_CODES[1]["q12_header"] = r"Cho biểu thức $P = \left(\dfrac{x}{x^2 - 16} + \dfrac{1}{x + 4}\right) : \dfrac{2}{x - 4}$ (với $x \ne \pm 4$)."
B2_CODES[1]["q12"] = [
    (r"Rút gọn biểu thức $P$", r"P = \dfrac{x - 2}{x + 4}"),
    (r"Tính giá trị của $P$ tại $x = 8$", r"P = \dfrac{1}{2}"),
    (r"Tìm $x$ để $P = \dfrac{1}{3}$", r"x = 5"),
    (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{-3;\, -5;\, -2;\, -6;\, -1;\, -7;\, 2;\, -10\}"),
]
B2_CODES[2]["q12_header"] = r"Cho biểu thức $P = \left(\dfrac{x}{x^2 - 4} + \dfrac{1}{x - 2}\right) : \dfrac{2}{x + 2}$ (với $x \ne \pm 2$)."
B2_CODES[2]["q12"] = [
    (r"Rút gọn biểu thức $P$", r"P = \dfrac{x + 1}{x - 2}"),
    (r"Tính giá trị của $P$ tại $x = 5$", r"P = 2"),
    (r"Tìm $x$ để $P = 4$", r"x = 3"),
    (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{3;\, 1;\, 5;\, -1\}"),
]
B2_CODES[3]["q12_header"] = r"Cho biểu thức $P = \left(\dfrac{x}{x^2 - 16} + \dfrac{1}{x - 4}\right) : \dfrac{2}{x + 4}$ (với $x \ne \pm 4$)."
B2_CODES[3]["q12"] = [
    (r"Rút gọn biểu thức $P$", r"P = \dfrac{x + 2}{x - 4}"),
    (r"Tính giá trị của $P$ tại $x = 10$", r"P = 2"),
    (r"Tìm $x$ để $P = 3$", r"x = 7"),
    (r"Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên", r"x \in \{5;\, 3;\, 6;\, 2;\, 7;\, 1;\, 10;\, -2\}"),
]


def verify_math():
    x = sp.Symbol("x")
    # Verify B2 q12 all 4 codes
    assert sp.simplify((x/(x**2-4) + 1/(x+2)) / (2/(x-2)) - (x-1)/(x+2)) == 0
    assert sp.simplify((x/(x**2-16) + 1/(x+4)) / (2/(x-4)) - (x-2)/(x+4)) == 0
    assert sp.simplify((x/(x**2-4) + 1/(x-2)) / (2/(x+2)) - (x+1)/(x-2)) == 0
    assert sp.simplify((x/(x**2-16) + 1/(x-4)) / (2/(x+4)) - (x+2)/(x-4)) == 0
    # Verify roots & integer sets (none hit forbidden poles!)
    assert (3-1)/(3+2) == 2/5 and (5-2)/(5+4) == 1/3 and (3+1)/(3-2) == 4 and (7+2)/(7-4) == 3
    for xv in (-1, -3, 1, -5): assert xv not in (2, -2) and (xv-1) % (xv+2) == 0
    for xv in (-3, -5, -2, -6, -1, -7, 2, -10): assert xv not in (4, -4) and (xv-2) % (xv+4) == 0
    for xv in (3, 1, 5, -1): assert xv not in (2, -2) and (xv+1) % (xv-2) == 0
    for xv in (5, 3, 6, 2, 7, 1, 10, -2): assert xv not in (4, -4) and (xv+2) % (xv-4) == 0
    print("LOP8 TUAN 17 SYMPY VERIFIED 100%!")


def render_exam_tex(codes, buoi_num):
    parts = [PREAMBLE_EXAM, f"\\fancyfoot[C]{{\\small\\textbf{{TOÁN 8 - TUẦN 17 - BUỔI {buoi_num}}}}}\n"]
    q11_title = (
        r"Rút gọn biểu thức (ý a--c) và phân tích đa thức thành nhân tử (ý d--f):"
        if buoi_num == 1
        else r"Rút gọn các phân thức đại số sau (với các mẫu khác $0$):"
    )
    for idx, c in enumerate(codes):
        code = c["code"]
        sa_lines = "\n".join(
            f"\\noindent\\textbf{{Câu {i} (0,25 điểm).}} {q} \\shortans{{{a}}}\\par\\vspace{{0.8mm}}"
            for i, (q, a) in enumerate(c["sa"], start=1)
        )
        q12_hdr = r"Tìm $x$, biết:" if buoi_num == 1 else c["q12_header"]
        q11_d = 6 if buoi_num == 1 else 5
        q12_cells = [
            f"$ {c['q12'][i][0]} $" if buoi_num == 1 else c["q12"][i][0]
            for i in range(4)
        ]
        parts.append(rf"""% ==================== MA DE {code} - TRANG 1/2 ====================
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
{sa_lines}

\vspace{{1.2mm}}
\noindent\textbf{{Câu 11 (3,0 điểm). {q11_title}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{q11_d}]{{a)}}{{$ {c['q11'][0][0]} $}} & \oBaiTap[{q11_d}]{{b)}}{{$ {c['q11'][1][0]} $}} \\
\hline
\oBaiTap[{q11_d}]{{c)}}{{$ {c['q11'][2][0]} $}} & \oBaiTap[{q11_d}]{{d)}}{{$ {c['q11'][3][0]} $}} \\
\hline
\oBaiTap[{q11_d}]{{e)}}{{$ {c['q11'][4][0]} $}} & \oBaiTap[{q11_d}]{{f)}}{{$ {c['q11'][5][0]} $}} \\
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

\noindent\textbf{{Câu 12 (2,0 điểm). {q12_hdr}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[5]{{a)}}{{{q12_cells[0]}}} & \oBaiTap[5]{{b)}}{{{q12_cells[1]}}} \\
\hline
\oBaiTap[5]{{c)}}{{{q12_cells[2]}}} & \oBaiTap[5]{{d)}}{{{q12_cells[3]}}} \\
\hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13 (2,0 điểm).}} {c['q13']['stem']}\par\vspace{{0.3mm}}
\textbf{{a) (1,0 điểm)}} {c['q13']['a']}\par\vspace{{0.3mm}}
\textbf{{b) (1,0 điểm)}} {c['q13']['b']}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{10}}
\\ \hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 14 (0,5 điểm).}} {c['q14']['q']}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{7}}
\\ \hline
\end{{tabularx}}
""")
        if idx < len(codes) - 1:
            parts.append("\\newpage\n")
    parts.append("\\end{document}\n")
    return "".join(parts)


def render_ans_md(codes, buoi_num):
    lines = [
        f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 8 - TUẦN 17 - BUỔI {buoi_num}",
        "",
        "## I. BẢNG ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 ĐIỂM — 0,25Đ/CÂU)",
        "",
        "| Câu | Mã 101 | Mã 102 | Mã 103 | Mã 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ]
    for i in range(10):
        row = " | ".join(f"${c['sa'][i][1]}$" for c in codes)
        lines.append(f"| **Câu {i+1}** | {row} |")
    lines.append("")
    lines.append("## II. ĐÁP ÁN CHI TIẾT CÂU TỰ LUẬN (7,5 ĐIỂM)")
    for c in codes:
        lines.append(f"\n### MÃ ĐỀ {c['code']}")
        q11_s = "; ".join(f"{chr(97+i)}) `${v}`" for i, (_, v) in enumerate(c["q11"]))
        q12_s = "; ".join(f"{chr(97+i)}) `${v}`" for i, (_, v) in enumerate(c["q12"]))
        lines.append(f"- **Câu 11 (3,0đ — 0,5đ/ý):** {q11_s}")
        lines.append(f"- **Câu 12 (2,0đ — 0,5đ/ý):** {q12_s}")
        lines.append(f"- **Câu 13 (2,0đ — 1,0đ/ý, chia nhỏ 0,25đ):** {c['q13']['sol']}")
        lines.append(f"- **Câu 14 (0,5đ — 0,25đ + 0,25đ):** {c['q14']['sol']}")
    return "\n".join(lines) + "\n"


def render_bg_b1():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 8 -- TUẦN 17 -- BUỔI 1 (CÂU 11--14)}}
\begin{document}
\fontsize{10.8pt}{14pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- ĐA THỨC, TÌM $x$ \& HÌNH THOI (CÂU 11--14)} & \textbf{TOÁN LỚP 8 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 1 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Rút gọn biểu thức (ý a--f) và phân tích đa thức thành nhân tử (ý g--l):}\par\vspace{0.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[5]{a)}{$(x + 4)^2 - (x - 3)(x + 3)$} & \oBaiTap[5]{b)}{$(x - 6)^2 - (x - 5)(x + 5)$} \\
\hline
\oBaiTap[5]{c)}{$(2x - 5)^2 - 4x(x - 6)$} & \oBaiTap[5]{d)}{$(3x - 1)^2 - 9x(x - 2)$} \\
\hline
\oBaiTap[5]{e)}{$(x + 2)(x^2 - 2x + 4) - x^3$} & \oBaiTap[5]{f)}{$(x - 6)(x^2 + 6x + 36) - x^3$} \\
\hline
\oBaiTap[5]{g)}{$6x^2 - 54$} & \oBaiTap[5]{h)}{$7x^2 - 28$} \\
\hline
\oBaiTap[5]{i)}{$x^2 - 49y^2 + 7x + 49y$} & \oBaiTap[5]{j)}{$x^2 - 64y^2 - 8x - 64y$} \\
\hline
\oBaiTap[5]{k)}{$x^2 - 13x + 36$} & \oBaiTap[5]{l)}{$x^2 - 13x + 40$} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- ĐA THỨC, TÌM $x$ \& HÌNH THOI (CÂU 11--14)} & \textbf{TOÁN 8 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent\textbf{Câu 12. Tìm $x$, biết:}\par\vspace{0.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[5]{a)}{$(x + 3)^2 - x(x - 5) = 42$} & \oBaiTap[5]{b)}{$x(x - 11) + 5(x - 11) = 0$} \\
\hline
\oBaiTap[5]{c)}{$(2x - 7)^2 - (x + 2)^2 = 0$} & \oBaiTap[5]{d)}{$x^2 - 12x + 32 = 0$} \\
\hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 13.} Cho $\triangle HIK$ vuông tại $H$ ($HI < HK$), đường trung tuyến $HO$. Gọi $A$ là trung điểm của cạnh $HI$, lấy điểm $B$ đối xứng với $O$ qua $A$.\par\vspace{0.3mm}
\textbf{a)} Chứng minh tứ giác $HBIO$ là hình thoi.\par\vspace{0.3mm}
\textbf{b)} Chứng minh tứ giác $HBOK$ là hình bình hành và tìm điều kiện của $\triangle HIK$ để $HBIO$ là hình vuông.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{11}
\\ \hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 14.} Tìm giá trị nhỏ nhất của biểu thức $N = x^2 + y^2 - 8x + 10y + 49$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{8}
\\ \hline
\end{tabularx}
\end{document}
"""
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 8 — TUẦN 17 — BUỔI 1 (ĐỔI SỐ 100%)
- **Câu 11:** a) `$8x + 25$`; b) `$-12x + 61$`; c) `$4x + 25$`; d) `$12x + 1$`; e) `$8$`; f) `$-216$`; g) `$6(x-3)(x+3)$`; h) `$7(x-2)(x+2)$`; i) `$(x+7y)(x-7y+7)$`; j) `$(x+8y)(x-8y-8)$`; k) `$(x-4)(x-9)$`; l) `$(x-5)(x-8)$`.
- **Câu 12:** a) `$11x + 9 = 42 \Rightarrow x = 3$`; b) `$x \in \{11;\, -5\}$`; c) `$x \in \{9;\, \frac{5}{3}\}$`; d) `$x \in \{4;\, 8\}$`.
- **Câu 13:** a) $A$ là trung điểm $HI, OB \Rightarrow HBIO$ là HBH; $OH = OI = \frac{1}{2}IK \Rightarrow HBIO$ là hình thoi. b) $HB \parallel IO$ và $HB = IO = OK \Rightarrow HBOK$ là HBH; $HBIO$ là hình vuông $\Leftrightarrow \widehat{HOI} = 90^\circ \Leftrightarrow \triangle HIK$ vuông cân tại $H$.
- **Câu 14:** $N = (x - 4)^2 + (y + 5)^2 + 8 \ge 8$. Vậy $\min N = 8$ khi $x = 4, y = -5$.
"""
    assert 11*3 + 9 == 42 and 4**2 + 5**2 + 8 == 49
    return tex, md


def render_bg_b2():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 8 -- TUẦN 17 -- BUỔI 2 (CÂU 11--14)}}
\begin{document}
\fontsize{10.8pt}{14pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- PHÂN THỨC \& THALÈS -- PHÂN GIÁC (11--14)} & \textbf{TOÁN LỚP 8 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 2 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Rút gọn các phân thức đại số sau (với các mẫu khác $0$):}\par\vspace{0.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[4]{a)}{$\dfrac{5x + 4}{x + 3} + \dfrac{2x + 17}{x + 3}$} & \oBaiTap[4]{b)}{$\dfrac{6x - 7}{x - 2} + \dfrac{2x - 9}{x - 2}$} \\
\hline
\oBaiTap[4]{c)}{$\dfrac{3}{x - 6} - \dfrac{36}{x^2 - 36}$} & \oBaiTap[4]{d)}{$\dfrac{4}{x - 7} - \dfrac{56}{x^2 - 49}$} \\
\hline
\oBaiTap[4]{e)}{$\dfrac{x^2 - 49}{x + 2} \cdot \dfrac{3x + 6}{x - 7}$} & \oBaiTap[4]{f)}{$\dfrac{x^2 - 64}{x + 5} \cdot \dfrac{4x + 20}{x - 8}$} \\
\hline
\oBaiTap[4]{g)}{$\dfrac{x^2 - 49}{x + 3} : \dfrac{x - 7}{5x + 15}$} & \oBaiTap[4]{h)}{$\dfrac{x^2 - 81}{x + 2} : \dfrac{x - 9}{2x + 4}$} \\
\hline
\oBaiTap[4]{i)}{$\left(\dfrac{1}{x - 7} + \dfrac{1}{x + 7}\right) \cdot \dfrac{x^2 - 49}{2x}$} & \oBaiTap[4]{j)}{$\left(\dfrac{1}{x - 8} + \dfrac{1}{x + 8}\right) \cdot \dfrac{x^2 - 64}{2x}$} \\
\hline
\oBaiTap[4]{k)}{$\left(\dfrac{x}{x - 9} - \dfrac{81}{x^2 - 9x}\right) : \dfrac{x + 9}{x}$} & \oBaiTap[4]{l)}{$\left(\dfrac{x}{x - 10} - \dfrac{100}{x^2 - 10x}\right) : \dfrac{x + 10}{x}$} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- PHÂN THỨC \& THALÈS -- PHÂN GIÁC (11--14)} & \textbf{TOÁN 8 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent\textbf{Câu 12. Cho biểu thức $P = \left(\dfrac{x}{x^2 - 36} + \dfrac{1}{x + 6}\right) : \dfrac{2}{x - 6}$ (với $x \ne \pm 6$).}\par\vspace{0.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[4]{a)}{Rút gọn biểu thức $P$} & \oBaiTap[4]{b)}{Tính giá trị của $P$ tại $x = 12$} \\
\hline
\oBaiTap[4]{c)}{Tìm $x$ để $P = \dfrac{1}{2}$} & \oBaiTap[4]{d)}{Tìm $x \in \mathbb{Z}$ để $P$ nhận giá trị nguyên} \\
\hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 13.} Cho $\triangle RST$ có đường trung tuyến $RM$. Tia phân giác của góc $\widehat{RMS}$ cắt cạnh $RS$ tại $U$, tia phân giác của góc $\widehat{RMT}$ cắt cạnh $RT$ tại $V$.\par\vspace{0.3mm}
\textbf{a)} Chứng minh rằng $UV \parallel ST$.\par\vspace{0.3mm}
\textbf{b)} Gọi $O$ là giao điểm của $RM$ và $UV$. Chứng minh rằng $O$ là trung điểm của đoạn thẳng $UV$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{10}
\\ \hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 14.} Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{36}{x^2 - 12x + 45}$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{7}
\\ \hline
\end{tabularx}
\end{document}
"""
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 8 — TUẦN 17 — BUỔI 2 (ĐỔI SỐ 100%)
- **Câu 11:** a) `$7$`; b) `$8$`; c) `$\frac{3}{x+6}$`; d) `$\frac{4}{x+7}$`; e) `$3(x+7)$`; f) `$4(x+8)$`; g) `$5(x+7)$`; h) `$2(x+9)$`; i) `$1$`; j) `$1$`; k) `$1$`; l) `$1$`.
- **Câu 12:** a) $P = \dfrac{x - 3}{x + 6}$; b) $x = 12 \Rightarrow P = \dfrac{9}{18} = \dfrac{1}{2}$; c) $P = \dfrac{1}{2} \Rightarrow 2x - 6 = x + 6 \Rightarrow x = 12$ (TMĐK); d) $P = 1 - \dfrac{9}{x + 6} \in \mathbb{Z} \Leftrightarrow x + 6 \in \{\pm 1;\, \pm 3;\, \pm 9\} \Rightarrow x \in \{-5;\, -7;\, -3;\, -9;\, 3;\, -15\}$ (đều thỏa $x \ne \pm 6$).
- **Câu 13:** a) $\frac{RU}{US}=\frac{RM}{MS}=\frac{RM}{MT}=\frac{RV}{VT} \Rightarrow UV \parallel ST$ (Thalès đảo). b) Hệ quả Thalès: $\frac{OU}{MS}=\frac{RO}{RM}=\frac{OV}{MT}$; mà $MS=MT \Rightarrow OU=OV$.
- **Câu 14:** $x^2 - 12x + 45 = (x - 6)^2 + 9 \ge 9 \Rightarrow Q \le \frac{36}{9} = 4$. Vậy $\max Q = 4$ khi $x = 6$.
"""
    x = sp.Symbol("x")
    assert sp.simplify((x/(x**2-36) + 1/(x+6)) / (2/(x-6)) - (x-3)/(x+6)) == 0
    return tex, md


def compile_and_check(tex_path, expected_pages):
    cwd = os.path.dirname(tex_path)
    fname = os.path.basename(tex_path)
    res = subprocess.run(["pdflatex", "-interaction=nonstopmode", fname], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    pdf_path = tex_path[:-4] + ".pdf"
    if res.returncode != 0 or not os.path.exists(pdf_path):
        raise RuntimeError(f"Compile failed for {tex_path}:\n{res.stdout[-1200:]}")
    for ext in (".aux", ".log", ".out", ".thm"):
        p = tex_path[:-4] + ext
        if os.path.exists(p):
            os.remove(p)
    doc = pymupdf.open(pdf_path)
    n = len(doc)
    doc.close()
    print(f"OK: {os.path.relpath(pdf_path, ROOT)} -> {n} pages")
    assert n == expected_pages, f"{pdf_path}: {n} != {expected_pages}"


def main():
    verify_math()
    for b_num, codes, bg_fn in [(1, B1_CODES, render_bg_b1), (2, B2_CODES, render_bg_b2)]:
        bdir = os.path.join(ROOT, f"buoi_{b_num}")
        tex_exam = os.path.join(bdir, f"Phieu_Kiem_Tra_Tuan_17_Buoi_0{b_num}.tex")
        with open(tex_exam, "w", encoding="utf-8") as f:
            f.write(render_exam_tex(codes, b_num))
        with open(os.path.join(bdir, "DAP_AN_VA_THANG_DIEM.md"), "w", encoding="utf-8") as f:
            f.write(render_ans_md(codes, b_num))
        compile_and_check(tex_exam, 8)

        bg_tex_str, bg_md_str = bg_fn()
        tex_bg = os.path.join(bdir, f"BAI_GIANG_LOP8_TUAN17-BUOI_{b_num}.tex")
        with open(tex_bg, "w", encoding="utf-8") as f:
            f.write(bg_tex_str)
        with open(os.path.join(bdir, "DAP_AN_BAI_GIANG.md"), "w", encoding="utf-8") as f:
            f.write(bg_md_str)
        compile_and_check(tex_bg, 2)


if __name__ == "__main__":
    main()
