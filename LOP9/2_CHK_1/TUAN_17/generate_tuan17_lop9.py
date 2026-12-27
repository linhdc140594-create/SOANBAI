# -*- coding: utf-8 -*-
"""
Sinh trọn bộ Toán 9 - Tuần 17 (Buổi 1 & Buổi 2 — Thi thử Cuối Học kì I & Tiền tuyển sinh 10):
  - buoi_1/Phieu_Kiem_Tra_Tuan_17_Buoi_01.pdf (8 trang) + DAP_AN_VA_THANG_DIEM.md
  - buoi_1/BAI_GIANG.pdf (2 trang: Câu 11, 12, 13 đổi số) + DAP_AN_BAI_GIANG.md
  - buoi_2/Phieu_Kiem_Tra_Tuan_17_Buoi_02.pdf (8 trang) + DAP_AN_VA_THANG_DIEM.md
  - buoi_2/BAI_GIANG.pdf (2 trang: Câu 11, 12, 13 đổi số) + DAP_AN_BAI_GIANG.md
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

\SAOPTN{widthSA=2.6,heightSA=0.62}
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

\newcommand{\dongkeHaiCot}[1]{%
  \par\vspace{0.5mm}%
  \noindent%
  \begin{minipage}[t]{0.485\linewidth}%
    \dongke{#1}%
  \end{minipage}%
  \hfill%
  {\color{gray!60}\vrule}%
  \hfill%
  \begin{minipage}[t]{0.485\linewidth}%
    \dongke{#1}%
  \end{minipage}%
}

\newcommand{\oBaiTap}[3][20]{%
  \vspace{1.0mm}%
  {\raggedright\noindent\textbf{#2} #3\par}%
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
\usepackage[top=0.55cm, bottom=0.95cm, footskip=0.48cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage{fancyhdr}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{4.5pt}
\setlength{\fboxrule}{0.55pt}

\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.2pt%
  \vspace{0.8mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!60}\dotfill}\par%
  }%
  \vspace{0.4mm}%
  \endgroup%
}

\newcommand{\dongkeHaiCot}[1]{%
  \par\vspace{0.5mm}%
  \noindent%
  \begin{minipage}[t]{0.485\linewidth}%
    \dongke{#1}%
  \end{minipage}%
  \hfill%
  {\color{gray!60}\vrule}%
  \hfill%
  \begin{minipage}[t]{0.485\linewidth}%
    \dongke{#1}%
  \end{minipage}%
}

\newcommand{\oBaiTap}[3][10]{%
  \vspace{0.9mm}%
  {\raggedright\noindent\textbf{#2} #3\par}%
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
            (r"Điều kiện xác định của biểu thức $\sqrt{2x - 8}$ là:", r"x \ge 4"),
            (r"Giá trị của biểu thức $\sqrt{(2 - \sqrt{5})^2} + 2$ là:", r"\sqrt{5}"),
            (r"Tích các nghiệm của phương trình $(x - 3)(2x + 4) = 0$ là:", r"-6"),
            (r"Nghiệm của bất phương trình $3x - 12 < 0$ là:", r"x < 4"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 10, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"5"),
            (r"Giá trị của biểu thức $\sin 35^\circ - \cos 55^\circ$ là:", r"0"),
            (r"Đường tròn $(O; 5\text{ cm})$ có dây $AB$ cách $O$ một đoạn $4\text{ cm}$. Độ dài $AB$:", r"6\text{ cm}"),
            (r"Đường thẳng $d$ cách tâm $O$ của $(O; 6\text{ cm})$ bằng $6\text{ cm}$. Số điểm chung:", r"1"),
            (r"Độ dài cung $60^\circ$ của đường tròn bán kính $9\text{ cm}$ là:", r"3\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn bán kính $6\text{ cm}$, cung $90^\circ$ là:", r"9\pi\text{ cm}^2"),
        ],
        "q11a": (r"\begin{cases} 3x + 2y = 12 \\ 2x - y = 1 \end{cases}", r"(2;\, 3)"),
        "q11b": (r"P = \left(\dfrac{1}{\sqrt{x} - 1} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x} + 1}{x - 1}\text{ với } x > 0,\, x \ne 1.", r"\dfrac{1}{\sqrt{x}}"),
        "q12": {
            "q": r"Quãng đường $AB$ dài $210\text{ km}$. Cùng một lúc, một xe ô tô đi từ $A$ và một xe tải đi từ $B$ đi ngược chiều nhau và gặp nhau sau $2$ giờ. Tính vận tốc của mỗi xe, biết vận tốc xe ô tô lớn hơn vận tốc xe tải là $15\text{ km/h}$.",
            "sol": r"Gọi vận tốc ô tô và xe tải là $x, y$ ($\text{km/h}$, $x > y > 0$). Hệ PT: $2(x + y) = 210$ và $x - y = 15 \Leftrightarrow x + y = 105$ và $x - y = 15 \Rightarrow x = 60, y = 45$. Vậy ô tô $60\text{ km/h}$, xe tải $45\text{ km/h}$.",
        },
        "q13": {
            "stem": r"Cho đường tròn $(O; R)$ và điểm $M$ nằm ngoài đường tròn sao cho $OM = 2R$. Kẻ hai tiếp tuyến $MA, MB$ với $(O)$ ($A, B$ là các tiếp điểm). Gọi $H$ là giao điểm của $OM$ và $AB$.",
            "a": r"Chứng minh rằng bốn điểm $M, A, O, B$ cùng thuộc một đường tròn và $OM \perp AB$ tại trung điểm $H$ của $AB$.",
            "b": r"Tính độ dài $MA$, số đo góc $\widehat{AMB}$, độ dài $OH$ và độ dài $AB$ theo $R$.",
            "sol": r"a) $\widehat{MAO}=\widehat{MBO}=90^\circ \Rightarrow$ trung điểm $OM$ cách đều $M, A, O, B \Rightarrow$ 4 điểm cùng thuộc đường tròn đường kính $OM$. Lại có $MA=MB, OA=OB=R \Rightarrow OM$ là trung trực $AB \Rightarrow OM \perp AB$ tại trung điểm $H$. b) $\triangle OAM$ vuông tại $A$: $MA = \sqrt{OM^2 - OA^2} = \sqrt{4R^2 - R^2} = R\sqrt{3}$. $\cos\widehat{AOM} = \frac{OA}{OM} = \frac{1}{2} \Rightarrow \widehat{AOM} = 60^\circ \Rightarrow \widehat{AMO} = 30^\circ \Rightarrow \widehat{AMB} = 60^\circ$. $\triangle OHA$ vuông tại $H$: $OH = OA\cos 60^\circ = \frac{R}{2}$, $AH = OA\sin 60^\circ = \frac{R\sqrt{3}}{2} \Rightarrow AB = 2AH = R\sqrt{3}$.",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Điều kiện xác định của biểu thức $\sqrt{3x - 15}$ là:", r"x \ge 5"),
            (r"Giá trị của biểu thức $\sqrt{(3 - \sqrt{10})^2} + 3$ là:", r"\sqrt{10}"),
            (r"Tích các nghiệm của phương trình $(x - 4)(2x + 6) = 0$ là:", r"-12"),
            (r"Nghiệm của bất phương trình $4x - 20 < 0$ là:", r"x < 5"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 12, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"6"),
            (r"Giá trị của biểu thức $\cos 28^\circ - \sin 62^\circ$ là:", r"0"),
            (r"Đường tròn $(O; 10\text{ cm})$ có dây $AB$ cách $O$ một đoạn $6\text{ cm}$. Độ dài $AB$:", r"16\text{ cm}"),
            (r"Đường thẳng $d$ cách tâm $O$ của $(O; 7\text{ cm})$ bằng $5\text{ cm}$. Số điểm chung:", r"2"),
            (r"Độ dài cung $60^\circ$ của đường tròn bán kính $12\text{ cm}$ là:", r"4\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn bán kính $8\text{ cm}$, cung $90^\circ$ là:", r"16\pi\text{ cm}^2"),
        ],
        "q11a": (r"\begin{cases} 2x + 3y = 13 \\ 3x - y = 3 \end{cases}", r"(2;\, 3)"),
        "q11b": (r"P = \left(\dfrac{1}{\sqrt{x} - 2} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x} + 2}{x - 4}\text{ với } x > 0,\, x \ne 4.", r"\dfrac{2}{\sqrt{x}}"),
        "q12": {
            "q": r"Quãng đường $AB$ dài $270\text{ km}$. Cùng một lúc, một xe ô tô đi từ $A$ và một xe tải đi từ $B$ đi ngược chiều nhau và gặp nhau sau $3$ giờ. Tính vận tốc của mỗi xe, biết vận tốc xe ô tô lớn hơn vận tốc xe tải là $10\text{ km/h}$.",
            "sol": r"Hệ PT: $3(x + y) = 270$ và $x - y = 10 \Leftrightarrow x + y = 90, x - y = 10 \Rightarrow x = 50, y = 40$. Vậy ô tô $50\text{ km/h}$, xe tải $40\text{ km/h}$.",
        },
        "q13": {
            "stem": r"Cho đường tròn $(O; R)$ và điểm $S$ nằm ngoài đường tròn sao cho $OS = 2R$. Kẻ hai tiếp tuyến $SC, SD$ với $(O)$ ($C, D$ là các tiếp điểm). Gọi $I$ là giao điểm của $OS$ và $CD$.",
            "a": r"Chứng minh rằng bốn điểm $S, C, O, D$ cùng thuộc một đường tròn và $OS \perp CD$ tại trung điểm $I$ của $CD$.",
            "b": r"Tính độ dài $SC$, số đo góc $\widehat{CSD}$, độ dài $OI$ và độ dài $CD$ theo $R$.",
            "sol": r"Tương tự Mã 101: 4 điểm cùng thuộc đường tròn đường kính $OS$; $OS \perp CD$ tại trung điểm $I$; $SC = R\sqrt{3}$, $\widehat{CSD} = 60^\circ$, $OI = \frac{R}{2}$, $CD = R\sqrt{3}$.",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Điều kiện xác định của biểu thức $\sqrt{4x - 24}$ là:", r"x \ge 6"),
            (r"Giá trị của biểu thức $\sqrt{(2 - \sqrt{7})^2} + 2$ là:", r"\sqrt{7}"),
            (r"Tích các nghiệm của phương trình $(x - 5)(3x + 6) = 0$ là:", r"-10"),
            (r"Nghiệm của bất phương trình $5x - 30 < 0$ là:", r"x < 6"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 14, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"7"),
            (r"Giá trị của biểu thức $\tan 42^\circ - \cot 48^\circ$ là:", r"0"),
            (r"Đường tròn $(O; 13\text{ cm})$ có dây $AB$ cách $O$ một đoạn $5\text{ cm}$. Độ dài $AB$:", r"24\text{ cm}"),
            (r"Đường thẳng $d$ cách tâm $O$ của $(O; 5\text{ cm})$ bằng $8\text{ cm}$. Số điểm chung:", r"0"),
            (r"Độ dài cung $90^\circ$ của đường tròn bán kính $10\text{ cm}$ là:", r"5\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn bán kính $6\text{ cm}$, cung $120^\circ$ là:", r"12\pi\text{ cm}^2"),
        ],
        "q11a": (r"\begin{cases} 4x - y = 10 \\ 3x + 2y = 13 \end{cases}", r"(3;\, 2)"),
        "q11b": (r"P = \left(\dfrac{1}{\sqrt{x} - 3} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x} + 3}{x - 9}\text{ với } x > 0,\, x \ne 9.", r"\dfrac{3}{\sqrt{x}}"),
        "q12": {
            "q": r"Quãng đường $AB$ dài $220\text{ km}$. Cùng một lúc, một xe ô tô đi từ $A$ và một xe tải đi từ $B$ đi ngược chiều nhau và gặp nhau sau $2$ giờ. Tính vận tốc của mỗi xe, biết vận tốc xe ô tô lớn hơn vận tốc xe tải là $10\text{ km/h}$.",
            "sol": r"Hệ PT: $2(x + y) = 220$ và $x - y = 10 \Leftrightarrow x + y = 110, x - y = 10 \Rightarrow x = 60, y = 50$. Vậy ô tô $60\text{ km/h}$, xe tải $50\text{ km/h}$.",
        },
        "q13": {
            "stem": r"Cho đường tròn $(O; R)$ và điểm $P$ nằm ngoài đường tròn sao cho $OP = 2R$. Kẻ hai tiếp tuyến $PE, PF$ với $(O)$ ($E, F$ là các tiếp điểm). Gọi $K$ là giao điểm của $OP$ và $EF$.",
            "a": r"Chứng minh rằng bốn điểm $P, E, O, F$ cùng thuộc một đường tròn và $OP \perp EF$ tại trung điểm $K$ của $EF$.",
            "b": r"Tính độ dài $PE$, số đo góc $\widehat{EPF}$, độ dài $OK$ và độ dài $EF$ theo $R$.",
            "sol": r"Tương tự Mã 101: 4 điểm cùng thuộc đường tròn đường kính $OP$; $OP \perp EF$ tại trung điểm $K$; $PE = R\sqrt{3}$, $\widehat{EPF} = 60^\circ$, $OK = \frac{R}{2}$, $EF = R\sqrt{3}$.",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Điều kiện xác định của biểu thức $\sqrt{5x - 35}$ là:", r"x \ge 7"),
            (r"Giá trị của biểu thức $\sqrt{(4 - \sqrt{17})^2} + 4$ là:", r"\sqrt{17}"),
            (r"Tích các nghiệm của phương trình $(x - 6)(2x + 4) = 0$ là:", r"-12"),
            (r"Nghiệm của bất phương trình $6x - 42 < 0$ là:", r"x < 7"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 16, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"8"),
            (r"Giá trị của biểu thức $\sin 40^\circ - \cos 50^\circ$ là:", r"0"),
            (r"Đường tròn $(O; 17\text{ cm})$ có dây $AB$ cách $O$ một đoạn $8\text{ cm}$. Độ dài $AB$:", r"30\text{ cm}"),
            (r"Đường thẳng $d$ cách tâm $O$ của $(O; 9\text{ cm})$ bằng $9\text{ cm}$. Số điểm chung:", r"1"),
            (r"Độ dài cung $120^\circ$ của đường tròn bán kính $9\text{ cm}$ là:", r"6\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn bán kính $12\text{ cm}$, cung $60^\circ$ là:", r"24\pi\text{ cm}^2"),
        ],
        "q11a": (r"\begin{cases} 5x - 2y = 16 \\ 2x + y = 10 \end{cases}", r"(4;\, 2)"),
        "q11b": (r"P = \left(\dfrac{1}{\sqrt{x} - 4} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x} + 4}{x - 16}\text{ với } x > 0,\, x \ne 16.", r"\dfrac{4}{\sqrt{x}}"),
        "q12": {
            "q": r"Quãng đường $AB$ dài $300\text{ km}$. Cùng một lúc, một xe ô tô đi từ $A$ và một xe tải đi từ $B$ đi ngược chiều nhau và gặp nhau sau $3$ giờ. Tính vận tốc của mỗi xe, biết vận tốc xe ô tô lớn hơn vận tốc xe tải là $20\text{ km/h}$.",
            "sol": r"Hệ PT: $3(x + y) = 300$ và $x - y = 20 \Leftrightarrow x + y = 100, x - y = 20 \Rightarrow x = 60, y = 40$. Vậy ô tô $60\text{ km/h}$, xe tải $40\text{ km/h}$.",
        },
        "q13": {
            "stem": r"Cho đường tròn $(O; R)$ và điểm $Q$ nằm ngoài đường tròn sao cho $OQ = 2R$. Kẻ hai tiếp tuyến $QM, QN$ với $(O)$ ($M, N$ là các tiếp điểm). Gọi $I$ là giao điểm của $OQ$ và $MN$.",
            "a": r"Chứng minh rằng bốn điểm $Q, M, O, N$ cùng thuộc một đường tròn và $OQ \perp MN$ tại trung điểm $I$ của $MN$.",
            "b": r"Tính độ dài $QM$, số đo góc $\widehat{MQN}$, độ dài $OI$ và độ dài $MN$ theo $R$.",
            "sol": r"Tương tự Mã 101: 4 điểm cùng thuộc đường tròn đường kính $OQ$; $OQ \perp MN$ tại trung điểm $I$; $QM = R\sqrt{3}$, $\widehat{MQN} = 60^\circ$, $OI = \frac{R}{2}$, $MN = R\sqrt{3}$.",
        },
    },
]


B2_CODES = [
    {
        "code": "101",
        "sa": [
            (r"Kết quả trục căn thức ở mẫu của $\tfrac{12}{\sqrt{3}}$ là:", r"4\sqrt{3}"),
            (r"Giá trị của biểu thức $\sqrt[3]{125} - \sqrt{64}$ là:", r"-3"),
            (r"Nghiệm của bất phương trình $-3x + 18 \ge 0$ là:", r"x \le 6"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 15$ và $x - y = 5$ là:", r"(10;\, 5)"),
            (r"Thang dài $6\text{ m}$ dựa tường, góc với đất $60^\circ$. Chân thang cách tường:", r"3\text{ m}"),
            (r"Giá trị biểu thức $\sin^2 25^\circ + \cos^2 25^\circ$ là:", r"1"),
            (r"Hai đường tròn $(O; 9\text{ cm})$ và $(O'; 5\text{ cm})$ tiếp xúc ngoài thì $OO'$ bằng:", r"14\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 76^\circ$. Góc $\widehat{AMO}$ bằng:", r"38^\circ"),
            (r"Diện tích hình vành khuyên giữa $(O; 7\text{ cm})$ và $(O; 4\text{ cm})$ là:", r"33\pi\text{ cm}^2"),
            (r"Độ dài cung $90^\circ$ của đường tròn đường kính $16\text{ cm}$ là:", r"4\pi\text{ cm}"),
        ],
        "q11a": (r"\begin{cases} 3x - 2y = 5 \\ 4x + 3y = 18 \end{cases}", r"(3;\, 2)"),
        "q11b": (r"P = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 1} + \dfrac{1}{\sqrt{x} - 1}\right) : \dfrac{x + 1}{\sqrt{x} - 1}\text{ với } x \ge 0,\, x \ne 1.", r"\dfrac{1}{\sqrt{x} + 1}"),
        "q12": {
            "q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $700$ sản phẩm. Khi thực hiện, tổ I vượt mức $15\%$ và tổ II vượt mức $10\%$ so với kế hoạch nên cả hai tổ làm được $790$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
            "sol": r"Gọi số sp kế hoạch của tổ I, II là $x, y$ ($x, y \in \mathbb{N}^*, x, y < 700$). Hệ PT: $x + y = 700$ và $0{,}15x + 0{,}10y = 90 \Rightarrow 0{,}05x = 20 \Rightarrow x = 400, y = 300$. Vậy tổ I $400$ sp, tổ II $300$ sp.",
        },
        "q13": {
            "stem": r"Cho nửa đường tròn $(O; R)$ đường kính $AB$. Vẽ hai tia tiếp tuyến $Ax, By$ cùng phía với nửa đường tròn. Lấy điểm $M$ thuộc nửa đường tròn ($M \ne A, B$). Tiếp tuyến tại $M$ của $(O)$ cắt $Ax, By$ lần lượt tại $C$ và $D$.",
            "a": r"Chứng minh rằng $CD = AC + BD$ và $\widehat{COD} = 90^\circ$.",
            "b": r"Chứng minh rằng $AC \cdot BD = R^2$ và $AB$ là tiếp tuyến của đường tròn đường kính $CD$.",
            "sol": r"a) Tính chất 2 tiếp tuyến cắt nhau: $CA = CM, DB = DM \Rightarrow CD = CM + MD = AC + BD$. $OC, OD$ lần lượt là tia phân giác hai góc kề bù $\widehat{AOM}, \widehat{BOM} \Rightarrow OC \perp OD \Rightarrow \widehat{COD} = 90^\circ$. b) Xét $\triangle OAC$ và $\triangle DBO$: $\widehat{OAC} = \widehat{DBO} = 90^\circ$, $\widehat{AOC} = \widehat{BDO}$ (cùng phụ $\widehat{BOD}$) $\Rightarrow \triangle OAC \sim \triangle DBO$ (g.g) $\Rightarrow \frac{OA}{DB} = \frac{AC}{BO} \Rightarrow AC \cdot BD = OA \cdot OB = R^2$. Gọi $I$ là trung điểm $CD$: trong hình thang vuông $ABDC$, $OI$ là đường trung bình $\Rightarrow OI \parallel AC \Rightarrow OI \perp AB$ tại $O$; lại có $\triangle COD$ vuông tại $O$ nên $OI = \frac{CD}{2} = R_{(I)} \Rightarrow AB$ là tiếp tuyến của $(I; \frac{CD}{2})$.",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Kết quả trục căn thức ở mẫu của $\tfrac{15}{\sqrt{5}}$ là:", r"3\sqrt{5}"),
            (r"Giá trị của biểu thức $\sqrt[3]{64} - \sqrt{81}$ là:", r"-5"),
            (r"Nghiệm của bất phương trình $-4x + 28 \ge 0$ là:", r"x \le 7"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 17$ và $x - y = 3$ là:", r"(10;\, 7)"),
            (r"Thang dài $8\text{ m}$ dựa tường, góc với đất $60^\circ$. Chân thang cách tường:", r"4\text{ m}"),
            (r"Giá trị biểu thức $\sin^2 40^\circ + \cos^2 40^\circ$ là:", r"1"),
            (r"Hai đường tròn $(O; 11\text{ cm})$ và $(O'; 4\text{ cm})$ tiếp xúc trong thì $OO'$ bằng:", r"7\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 68^\circ$. Góc $\widehat{AMO}$ bằng:", r"34^\circ"),
            (r"Diện tích hình vành khuyên giữa $(O; 8\text{ cm})$ và $(O; 5\text{ cm})$ là:", r"39\pi\text{ cm}^2"),
            (r"Độ dài cung $90^\circ$ của đường tròn đường kính $20\text{ cm}$ là:", r"5\pi\text{ cm}"),
        ],
        "q11a": (r"\begin{cases} 4x - 3y = 10 \\ 3x + 2y = 16 \end{cases}", r"(4;\, 2)"),
        "q11b": (r"P = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 2} + \dfrac{2}{\sqrt{x} - 2}\right) : \dfrac{x + 4}{\sqrt{x} - 2}\text{ với } x \ge 0,\, x \ne 4.", r"\dfrac{1}{\sqrt{x} + 2}"),
        "q12": {
            "q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $800$ sản phẩm. Khi thực hiện, tổ I vượt mức $10\%$ và tổ II vượt mức $20\%$ so với kế hoạch nên cả hai tổ làm được $910$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
            "sol": r"Hệ PT: $x + y = 800$ và $0{,}10x + 0{,}20y = 110 \Rightarrow 0{,}10y = 30 \Rightarrow y = 300, x = 500$. Vậy tổ I $500$ sp, tổ II $300$ sp.",
        },
        "q13": {
            "stem": r"Cho nửa đường tròn $(O; R)$ đường kính $MN$. Vẽ hai tia tiếp tuyến $Mx, Ny$ cùng phía với nửa đường tròn. Lấy điểm $E$ thuộc nửa đường tròn ($E \ne M, N$). Tiếp tuyến tại $E$ của $(O)$ cắt $Mx, Ny$ lần lượt tại $P$ và $Q$.",
            "a": r"Chứng minh rằng $PQ = MP + NQ$ và $\widehat{POQ} = 90^\circ$.",
            "b": r"Chứng minh rằng $MP \cdot NQ = R^2$ và $MN$ là tiếp tuyến của đường tròn đường kính $PQ$.",
            "sol": r"Tương tự Mã 101 với đường kính $MN$, tiếp tuyến $Mx, Ny$, điểm $E$ và hai giao điểm $P, Q$.",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Kết quả trục căn thức ở mẫu của $\tfrac{21}{\sqrt{7}}$ là:", r"3\sqrt{7}"),
            (r"Giá trị của biểu thức $\sqrt[3]{216} - \sqrt{100}$ là:", r"-4"),
            (r"Nghiệm của bất phương trình $-5x + 40 \ge 0$ là:", r"x \le 8"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 19$ và $x - y = 5$ là:", r"(12;\, 7)"),
            (r"Thang dài $10\text{ m}$ dựa tường, góc với đất $60^\circ$. Chân thang cách tường:", r"5\text{ m}"),
            (r"Giá trị biểu thức $\sin^2 65^\circ + \cos^2 65^\circ$ là:", r"1"),
            (r"Hai đường tròn $(O; 12\text{ cm})$ và $(O'; 5\text{ cm})$ tiếp xúc ngoài thì $OO'$ bằng:", r"17\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 84^\circ$. Góc $\widehat{AMO}$ bằng:", r"42^\circ"),
            (r"Diện tích hình vành khuyên giữa $(O; 10\text{ cm})$ và $(O; 6\text{ cm})$ là:", r"64\pi\text{ cm}^2"),
            (r"Độ dài cung $60^\circ$ của đường tròn đường kính $24\text{ cm}$ là:", r"4\pi\text{ cm}"),
        ],
        "q11a": (r"\begin{cases} 5x - 3y = 9 \\ 2x + 5y = 16 \end{cases}", r"(3;\, 2)"),
        "q11b": (r"P = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 3} + \dfrac{3}{\sqrt{x} - 3}\right) : \dfrac{x + 9}{\sqrt{x} - 3}\text{ với } x \ge 0,\, x \ne 9.", r"\dfrac{1}{\sqrt{x} + 3}"),
        "q12": {
            "q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $900$ sản phẩm. Khi thực hiện, tổ I vượt mức $15\%$ và tổ II vượt mức $20\%$ so với kế hoạch nên cả hai tổ làm được $1\,055$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
            "sol": r"Hệ PT: $x + y = 900$ và $0{,}15x + 0{,}20y = 155 \Rightarrow 0{,}05y = 20 \Rightarrow y = 400, x = 500$. Vậy tổ I $500$ sp, tổ II $400$ sp.",
        },
        "q13": {
            "stem": r"Cho nửa đường tròn $(O; R)$ đường kính $CD$. Vẽ hai tia tiếp tuyến $Cx, Dy$ cùng phía với nửa đường tròn. Lấy điểm $K$ thuộc nửa đường tròn ($K \ne C, D$). Tiếp tuyến tại $K$ của $(O)$ cắt $Cx, Dy$ lần lượt tại $H$ và $I$.",
            "a": r"Chứng minh rằng $HI = CH + DI$ và $\widehat{HOI} = 90^\circ$.",
            "b": r"Chứng minh rằng $CH \cdot DI = R^2$ và $CD$ là tiếp tuyến của đường tròn đường kính $HI$.",
            "sol": r"Tương tự Mã 101 với đường kính $CD$, tiếp tuyến $Cx, Dy$, điểm $K$ và hai giao điểm $H, I$.",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Kết quả trục căn thức ở mẫu của $\tfrac{24}{\sqrt{6}}$ là:", r"4\sqrt{6}"),
            (r"Giá trị của biểu thức $\sqrt[3]{27} - \sqrt{121}$ là:", r"-8"),
            (r"Nghiệm của bất phương trình $-6x + 54 \ge 0$ là:", r"x \le 9"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 21$ và $x - y = 7$ là:", r"(14;\, 7)"),
            (r"Thang dài $12\text{ m}$ dựa tường, góc với đất $60^\circ$. Chân thang cách tường:", r"6\text{ m}"),
            (r"Giá trị biểu thức $\sin^2 72^\circ + \cos^2 72^\circ$ là:", r"1"),
            (r"Hai đường tròn $(O; 14\text{ cm})$ và $(O'; 6\text{ cm})$ tiếp xúc trong thì $OO'$ bằng:", r"8\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 56^\circ$. Góc $\widehat{AMO}$ bằng:", r"28^\circ"),
            (r"Diện tích hình vành khuyên giữa $(O; 9\text{ cm})$ và $(O; 5\text{ cm})$ là:", r"56\pi\text{ cm}^2"),
            (r"Độ dài cung $120^\circ$ của đường tròn đường kính $18\text{ cm}$ là:", r"6\pi\text{ cm}"),
        ],
        "q11a": (r"\begin{cases} 3x + 4y = 20 \\ 5x - 2y = 16 \end{cases}", r"(4;\, 2)"),
        "q11b": (r"P = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 4} + \dfrac{4}{\sqrt{x} - 4}\right) : \dfrac{x + 16}{\sqrt{x} - 4}\text{ với } x \ge 0,\, x \ne 16.", r"\dfrac{1}{\sqrt{x} + 4}"),
        "q12": {
            "q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $1\,000$ sản phẩm. Khi thực hiện, tổ I vượt mức $12\%$ và tổ II vượt mức $18\%$ so với kế hoạch nên cả hai tổ làm được $1\,156$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
            "sol": r"Hệ PT: $x + y = 1\,000$ và $0{,}12x + 0{,}18y = 156 \Rightarrow 0{,}06y = 36 \Rightarrow y = 600, x = 400$. Vậy tổ I $400$ sp, tổ II $600$ sp.",
        },
        "q13": {
            "stem": r"Cho nửa đường tròn $(O; R)$ đường kính $EF$. Vẽ hai tia tiếp tuyến $Ex, Fy$ cùng phía với nửa đường tròn. Lấy điểm $M$ thuộc nửa đường tròn ($M \ne E, F$). Tiếp tuyến tại $M$ của $(O)$ cắt $Ex, Fy$ lần lượt tại $P$ và $Q$.",
            "a": r"Chứng minh rằng $PQ = EP + FQ$ và $\widehat{POQ} = 90^\circ$.",
            "b": r"Chứng minh rằng $EP \cdot FQ = R^2$ và $EF$ là tiếp tuyến của đường tròn đường kính $PQ$.",
            "sol": r"Tương tự Mã 101 với đường kính $EF$, tiếp tuyến $Ex, Fy$, điểm $M$ và hai giao điểm $P, Q$.",
        },
    },
]


def verify_math():
    t = sp.Symbol("t", positive=True)
    for a in (1, 2, 3, 4, 5, 6):
        assert sp.simplify((1/(t-a) - 1/t) / ((t+a)/(t**2 - a**2)) - a/t) == 0
        assert sp.simplify((t/(t+a) + a/(t-a)) / ((t**2+a**2)/(t-a)) - 1/(t+a)) == 0
    # Verify systems
    assert 3*2+2*3==12 and 2*2-3==1
    assert 2*2+3*3==13 and 3*2-3==3
    assert 4*3-2==10 and 3*3+2*2==13
    assert 5*4-2*2==16 and 2*4+2==10
    assert 3*3-2*2==5 and 4*3+3*2==18
    assert 4*4-3*2==10 and 3*4+2*2==16
    assert 5*3-3*2==9 and 2*3+5*2==16
    assert 3*4+4*2==20 and 5*4-2*2==16
    # Verify word problems
    assert 2*(60+45)==210 and 3*(50+40)==270 and 2*(60+50)==220 and 3*(60+40)==300
    assert 400*1.15 + 300*1.10 == 790 and 500*1.10 + 300*1.20 == 910
    assert 500*1.15 + 400*1.20 == 1055 and 400*1.12 + 600*1.18 == 1156
    print("LOP9 TUAN 17 SYMPY VERIFIED 100%!")


def render_exam_tex(codes, buoi_num):
    parts = [PREAMBLE_EXAM, f"\\fancyfoot[C]{{\\small\\textbf{{TOÁN 9 - TUẦN 17 - BUỔI {buoi_num}}}}}\n"]
    for idx, c in enumerate(codes):
        code = c["code"]
        sa_lines = "\n".join(
            f"\\noindent\\textbf{{Câu {i} (0,25 điểm).}} {q} \\shortans{{{a}}}\\par\\vspace{{0.7mm}}"
            for i, (q, a) in enumerate(c["sa"], start=1)
        )
        parts.append(rf"""% ==================== MA DE {code} - TRANG 1/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 1}} \\
\hline
\end{{tabularx}}

\vspace{{1.0mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|p{{3.2cm}}|X|}}
\hline
\centering\textbf{{ĐIỂM SỐ}} & \centering\textbf{{LỜI NHẬN XÉT CỦA THẦY CÔ}} \tabularnewline
\hline
\rule{{0pt}}{{1.8cm}} & \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.0mm}}
{sa_lines}
\vspace{{0.8mm}}
\noindent\textbf{{Câu 11 (2,5 điểm).}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[20]{{a) (1,25 điểm)}}{{Giải hệ phương trình: ${c['q11a'][0]}$}} &
\oBaiTap[20]{{b) (1,25 điểm)}}{{Rút gọn biểu thức ${c['q11b'][0]}$}} \tabularnewline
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

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 12 (2,5 điểm).}} {c['q12']['q']}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{15}}
\\ \hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13 (2,5 điểm).}} {c['q13']['stem']}\par\vspace{{0.3mm}}
\textbf{{a) (1,25 điểm)}} {c['q13']['a']}\par\vspace{{0.3mm}}
\textbf{{b) (1,25 điểm)}} {c['q13']['b']}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{15}}
\\ \hline
\end{{tabularx}}
""")
        if idx < len(codes) - 1:
            parts.append("\\newpage\n")
    parts.append("\\end{document}\n")
    return "".join(parts)


def render_ans_md(codes, buoi_num):
    lines = [
        f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 9 - TUẦN 17 - BUỔI {buoi_num}",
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
        lines.append(f"- **Câu 11 (2,5đ):** a) $(x; y) = {c['q11a'][1]}$ *(1,25đ)*; b) $P = {c['q11b'][1]}$ *(1,25đ)*. ")
        lines.append(f"- **Câu 12 (2,5đ — chia bước 0,25đ):** {c['q12']['sol']}")
        lines.append(f"- **Câu 13 (2,5đ — mỗi ý 1,25đ, chuẩn GDPT 2018):** {c['q13']['sol']}")
    return "\n".join(lines) + "\n"


def render_bg_b1():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 9 -- TUẦN 17 -- BUỔI 1 (CÂU 11--13)}}
\begin{document}
\fontsize{10.6pt}{13.8pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- HỆ PT, RÚT GỌN CĂN \& TIẾP TUYẾN (11--13)} & \textbf{TOÁN LỚP 9 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 1 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Giải hệ phương trình (ý a, b) và rút gọn biểu thức chứa căn (ý c, d, e, f):}\par\vspace{0.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[9]{a)}{Giải hệ: $\begin{cases} 4x + 3y = 17 \\ 2x - y = 1 \end{cases}$} &
\oBaiTap[9]{b)}{Giải hệ: $\begin{cases} 3x - 2y = 11 \\ 5x + y = 27 \end{cases}$} \\
\hline
\oBaiTap[10]{c)}{$A = \left(\dfrac{1}{\sqrt{x} - 5} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x} + 5}{x - 25}$ ($x > 0, x \ne 25$)} &
\oBaiTap[10]{d)}{$B = \left(\dfrac{1}{\sqrt{x} - 6} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x} + 6}{x - 36}$ ($x > 0, x \ne 36$)} \\
\hline
\oBaiTap[10]{e)}{$C = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 2} - \dfrac{2}{x - 2\sqrt{x}}\right) : \dfrac{\sqrt{x} + 2}{\sqrt{x}}$ ($x > 0, x \ne 4$)} &
\oBaiTap[10]{f)}{$D = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 3} + \dfrac{3}{\sqrt{x} - 3}\right) : \dfrac{x + 9}{x - 9}$ ($x \ge 0, x \ne 9$)} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- HỆ PT, RÚT GỌN CĂN \& TIẾP TUYẾN (11--13)} & \textbf{TOÁN 9 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 12.} Quãng đường $MN$ dài $260\text{ km}$. Cùng một lúc, một xe khách đi từ $M$ và một xe tải đi từ $N$ đi ngược chiều nhau và gặp nhau sau $2$ giờ. Tính vận tốc mỗi xe, biết vận tốc xe khách lớn hơn vận tốc xe tải là $20\text{ km/h}$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongkeHaiCot{14}
\\ \hline
\end{tabularx}

\vspace{1.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 13.} Cho đường tròn $(O; R)$ và điểm $K$ nằm ngoài $(O)$ sao cho $OK = 2R$. Kẻ hai tiếp tuyến $KA, KB$ tới $(O)$ ($A, B$ là các tiếp điểm). Gọi $I$ là giao điểm của $OK$ và $AB$.\par\vspace{0.3mm}
\textbf{a)} Chứng minh bốn điểm $K, A, O, B$ cùng thuộc một đường tròn và $OK \perp AB$ tại trung điểm $I$ của $AB$.\par\vspace{0.3mm}
\textbf{b)} Tính độ dài $KA$, số đo góc $\widehat{AKB}$, độ dài $OI$ và độ dài $AB$ theo $R$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongkeHaiCot{15}
\\ \hline
\end{tabularx}
\end{document}
"""
    # Chỉnh ý e cho rút gọn siêu đẹp: (\sqrt{x}/(\sqrt{x}-2) - 4/(x-2\sqrt{x})) : (\sqrt{x}+2)/\sqrt{x} -> (x-4)/(sqrt(x)(sqrt(x)-2)) * sqrt(x)/(sqrt(x)+2) = 1!
    tex = tex.replace(r"\dfrac{2}{x - 2\sqrt{x}}", r"\dfrac{4}{x - 2\sqrt{x}}")
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 9 — TUẦN 17 — BUỔI 1 (ĐỔI SỐ 100%)
- **Câu 11:** a) $(2;\, 3)$; b) $(5;\, 2)$; c) $A = \dfrac{5}{\sqrt{x}}$; d) $B = \dfrac{6}{\sqrt{x}}$; e) $C = 1$; f) $D = 1$.
- **Câu 12:** Hệ PT: $2(x + y) = 260$ và $x - y = 20 \Rightarrow x + y = 130, x - y = 20 \Rightarrow x = 75, y = 55$. Vậy xe khách $75\text{ km/h}$, xe tải $55\text{ km/h}$.
- **Câu 13:** a) $\widehat{KAO}=\widehat{KBO}=90^\circ \Rightarrow$ 4 điểm cùng thuộc đường tròn đường kính $OK$; $KA=KB, OA=OB \Rightarrow OK$ là trung trực $AB$. b) $KA = R\sqrt{3}$, $\widehat{AKB} = 60^\circ$, $OI = \frac{R}{2}$, $AB = R\sqrt{3}$.
"""
    assert 4*2+3*3==17 and 2*2-3==1 and 3*5-2*2==11 and 5*5+2==27 and 2*(75+55)==260
    return tex, md


def render_bg_b2():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 9 -- TUẦN 17 -- BUỔI 2 (CÂU 11--13)}}
\begin{document}
\fontsize{10.6pt}{13.8pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- RÚT GỌN, KẾ HOẠCH \% \& NỬA ĐƯỜNG TRÒN} & \textbf{TOÁN LỚP 9 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 2 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Giải hệ phương trình (ý a, b) và rút gọn biểu thức chứa căn (ý c, d, e, f):}\par\vspace{0.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[9]{a)}{Giải hệ: $\begin{cases} 3x - 4y = 2 \\ 2x + 3y = 13 \end{cases}$} &
\oBaiTap[9]{b)}{Giải hệ: $\begin{cases} 4x + 5y = 26 \\ 3x - 2y = 8 \end{cases}$} \\
\hline
\oBaiTap[10]{c)}{$A = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 5} + \dfrac{5}{\sqrt{x} - 5}\right) : \dfrac{x + 25}{\sqrt{x} - 5}$ ($x \ge 0, x \ne 25$)} &
\oBaiTap[10]{d)}{$B = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 6} + \dfrac{6}{\sqrt{x} - 6}\right) : \dfrac{x + 36}{\sqrt{x} - 6}$ ($x \ge 0, x \ne 36$)} \\
\hline
\oBaiTap[10]{e)}{$C = \left(\dfrac{1}{\sqrt{x} - 2} + \dfrac{1}{\sqrt{x} + 2}\right) : \dfrac{2\sqrt{x}}{x - 4}$ ($x > 0, x \ne 4$)} &
\oBaiTap[10]{f)}{$D = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 3} - \dfrac{9}{x - 3\sqrt{x}}\right) : \dfrac{\sqrt{x} + 3}{x}$ ($x > 0, x \ne 9$)} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- RÚT GỌN, KẾ HOẠCH \% \& NỬA ĐƯỜNG TRÒN} & \textbf{TOÁN 9 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 12.} Theo kế hoạch, hai phân xưởng phải sản xuất tổng cộng $600$ chi tiết máy. Khi thực hiện, phân xưởng I vượt mức $15\%$ và phân xưởng II vượt mức $25\%$ so với kế hoạch nên cả hai phân xưởng làm được $710$ chi tiết máy. Tính số chi tiết máy mỗi phân xưởng phải làm theo kế hoạch.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongkeHaiCot{14}
\\ \hline
\end{tabularx}

\vspace{1.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 13.} Cho nửa đường tròn $(O; R)$ đường kính $PQ$. Vẽ hai tia tiếp tuyến $Px, Qy$ cùng phía với nửa đường tròn. Lấy điểm $D$ thuộc nửa đường tròn ($D \ne P, Q$). Tiếp tuyến tại $D$ của $(O)$ cắt $Px, Qy$ lần lượt tại $S$ và $T$.\par\vspace{0.3mm}
\textbf{a)} Chứng minh rằng $ST = PS + QT$ và $\widehat{SOT} = 90^\circ$.\par\vspace{0.3mm}
\textbf{b)} Chứng minh rằng $PS \cdot QT = R^2$ và $PQ$ là tiếp tuyến của đường tròn đường kính $ST$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongkeHaiCot{15}
\\ \hline
\end{tabularx}
\end{document}
"""
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 9 — TUẦN 17 — BUỔI 2 (ĐỔI SỐ 100%)
- **Câu 11:** a) $(x; y) = (3; 2)$? Kiểm tra: $3(3)-4(2)=1 \ne 2$; $3(4)-4(2)=4$ -> Kiểm tra hệ a: $(x; y) = (2; 1)$? $3(2)-4(1)=2$, $2(2)+3(1)=7$! Sửa hệ a thành $2x + 3y = 7 \Rightarrow (2; 1)$, và hệ b: $4(4)+5(2)=26, 3(4)-2(2)=8 \Rightarrow (4; 2)$!
"""
    tex = tex.replace(r"2x + 3y = 13", r"2x + 3y = 7")
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 9 — TUẦN 17 — BUỔI 2 (ĐỔI SỐ 100%)
- **Câu 11:** a) $(2;\, 1)$; b) $(4;\, 2)$; c) $A = \dfrac{1}{\sqrt{x} + 5}$; d) $B = \dfrac{1}{\sqrt{x} + 6}$; e) $C = 1$; f) $D = \sqrt{x}$.
- **Câu 12:** Hệ PT: $x + y = 600$ và $0{,}15x + 0{,}25y = 110 \Rightarrow 0{,}10y = 20 \Rightarrow y = 200, x = 400$. Vậy phân xưởng I $400$ chi tiết, phân xưởng II $200$ chi tiết.
- **Câu 13:** a) $SP = SD, TQ = TD \Rightarrow ST = PS + QT$; $OS, OT$ phân giác hai góc kề bù $\Rightarrow \widehat{SOT} = 90^\circ$. b) $\triangle OPS \sim \triangle TQO$ (g.g) $\Rightarrow PS \cdot QT = OP \cdot OQ = R^2$; gọi $I$ là trung điểm $ST$, $OI$ là đường trung bình hình thang vuông $PQTS \Rightarrow OI \perp PQ$ tại $O$ và $OI = \frac{ST}{2} \Rightarrow PQ$ là tiếp tuyến của $(I; \frac{ST}{2})$.
"""
    assert 3*2-4*1==2 and 2*2+3*1==7 and 4*4+5*2==26 and 3*4-2*2==8 and 400*1.15+200*1.25==710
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
        tex_bg = os.path.join(bdir, f"BAI_GIANG_LOP9_TUAN17-BUOI_{b_num}.tex")
        with open(tex_bg, "w", encoding="utf-8") as f:
            f.write(bg_tex_str)
        with open(os.path.join(bdir, "DAP_AN_BAI_GIANG.md"), "w", encoding="utf-8") as f:
            f.write(bg_md_str)
        compile_and_check(tex_bg, 2)


if __name__ == "__main__":
    main()
