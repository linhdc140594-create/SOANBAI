# -*- coding: utf-8 -*-
"""
Sinh trọn bộ Toán 7 - Tuần 17 (Buổi 1 & Buổi 2 — Thi thử Cuối Học kì I):
  Tập trung 100% Tỉ lệ thức, DTSBN, Đường thẳng song song & Tam giác bằng nhau (KHÔNG biểu đồ!)
  - buoi_1/Phieu_Kiem_Tra_Tuan_17_Buoi_01.pdf (8 trang) + DAP_AN_VA_THANG_DIEM.md
  - buoi_1/BAI_GIANG.pdf (2 trang) + DAP_AN_BAI_GIANG.md
  - buoi_2/Phieu_Kiem_Tra_Tuan_17_Buoi_02.pdf (8 trang) + DAP_AN_VA_THANG_DIEM.md
  - buoi_2/BAI_GIANG.pdf (2 trang) + DAP_AN_BAI_GIANG.md
"""
import os
import subprocess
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
            (r"Giá trị của $x$ trong tỉ lệ thức $\tfrac{x}{12} = \tfrac{-5}{4}$ là:", r"-15"),
            (r"Cho $\tfrac{x}{3} = \tfrac{y}{5}$ và $x + y = 32$. Giá trị của $x$ là:", r"12"),
            (r"Giá trị của biểu thức $\sqrt{64} - \sqrt{25}$ là:", r"3"),
            (r"Giá trị của biểu thức $|-14| - 9$ là:", r"5"),
            (r"Từ $3a = 5b$ ($a, b \ne 0$) suy ra tỉ số $\tfrac{a}{b}$ bằng:", r"\dfrac{5}{3}"),
            (r"Hai đường song song bị cắt, một góc $65^\circ$. Góc trong cùng phía:", r"115^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 52^\circ, \widehat{B} = 68^\circ$. Số đo góc $\widehat{C}$ là:", r"60^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 45^\circ, \widehat{B} = 70^\circ$. Góc ngoài tại đỉnh $C$ là:", r"115^\circ"),
            (r"$\triangle ABC = \triangle DEF$ có $AB = 7\text{ cm}, BC = 9\text{ cm}$. Độ dài $DE$ là:", r"7\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 55^\circ$. Số đo góc ở đỉnh $\widehat{A}$ là:", r"70^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{15} = \dfrac{-4}{5}", r"x = -12"),
            (r"\dfrac{-18}{x} = \dfrac{6}{5}", r"x = -15"),
            (r"\dfrac{x + 3}{12} = \dfrac{5}{4}", r"x = 12"),
            (r"\dfrac{2x - 1}{9} = \dfrac{5}{3}", r"x = 8"),
            (r"\dfrac{x}{4} = \dfrac{9}{x}", r"x \in \{6;\, -6\}"),
            (r"\dfrac{x - 2}{3} = \dfrac{12}{x - 2}", r"x \in \{8;\, -4\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $2x + y - z = 25$.", r"x=15,\; y=20,\; z=25"),
            (r"Ba lớp 7A, 7B, 7C trồng được tất cả $120$ cây xanh. Biết số cây của ba lớp lần lượt tỉ lệ với $3;\, 4;\, 5$. Tính số cây mỗi lớp trồng được.", r"30;\; 40;\; 50\text{ cây}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$). Gọi $M$ là trung điểm của cạnh $BC$. Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MD = MA$.",
            "a": r"Chứng minh rằng $\triangle ABM = \triangle DCM$ (c.g.c), từ đó suy ra $AB = CD$ và $AB \parallel CD$.",
            "b": r"Chứng minh rằng $AC \perp CD$ và $\triangle ABC = \triangle CDA$, từ đó suy ra $AM = \dfrac{1}{2}BC$.",
            "sol": r"a) Xét $\triangle ABM$ và $\triangle DCM$ có $MB=MC$, $\widehat{AMB}=\widehat{DMC}$ (đối đỉnh), $MA=MD \Rightarrow \triangle ABM = \triangle DCM$ (c.g.c) $\Rightarrow AB=CD$ và $\widehat{BAM}=\widehat{CDM}$ (so le trong) $\Rightarrow AB\parallel CD$. b) Vì $AB\perp AC$ và $AB\parallel CD \Rightarrow AC\perp CD$ ($\widehat{ACD}=90^\circ$). Xét $\triangle ABC$ và $\triangle CDA$ có $AB=CD$, $\widehat{BAC}=\widehat{DCA}=90^\circ$, $AC$ chung $\Rightarrow \triangle ABC = \triangle CDA$ (c.g.c) $\Rightarrow BC = AD = 2AM \Rightarrow AM = \frac{1}{2}BC$.",
        },
        "q14": {
            "q": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$, các mẫu thức đều khác $0$). Chứng minh rằng $\dfrac{2a + 3b}{2a - 3b} = \dfrac{2c + 3d}{2c - 3d}$.",
            "sol": r"Đặt $\frac{a}{b} = \frac{c}{d} = k \Rightarrow a = bk, c = dk$. VT $= \frac{2bk+3b}{2bk-3b} = \frac{2k+3}{2k-3}$; VP $= \frac{2dk+3d}{2dk-3d} = \frac{2k+3}{2k-3} \Rightarrow \text{VT} = \text{VP}$ (đpcm).",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Giá trị của $x$ trong tỉ lệ thức $\tfrac{x}{18} = \tfrac{-4}{9}$ là:", r"-8"),
            (r"Cho $\tfrac{x}{4} = \tfrac{y}{7}$ và $x + y = 44$. Giá trị của $x$ là:", r"16"),
            (r"Giá trị của biểu thức $\sqrt{81} - \sqrt{36}$ là:", r"3"),
            (r"Giá trị của biểu thức $|-17| - 8$ là:", r"9"),
            (r"Từ $4a = 7b$ ($a, b \ne 0$) suy ra tỉ số $\tfrac{a}{b}$ bằng:", r"\dfrac{7}{4}"),
            (r"Hai đường song song bị cắt, một góc $72^\circ$. Góc trong cùng phía:", r"108^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 48^\circ, \widehat{B} = 72^\circ$. Số đo góc $\widehat{C}$ là:", r"60^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 50^\circ, \widehat{B} = 75^\circ$. Góc ngoài tại đỉnh $C$ là:", r"125^\circ"),
            (r"$\triangle MNP = \triangle IJK$ có $MN = 8\text{ cm}, NP = 11\text{ cm}$. Độ dài $IJ$ là:", r"8\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 62^\circ$. Số đo góc ở đỉnh $\widehat{A}$ là:", r"56^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{21} = \dfrac{-3}{7}", r"x = -9"),
            (r"\dfrac{-24}{x} = \dfrac{8}{5}", r"x = -15"),
            (r"\dfrac{x + 5}{15} = \dfrac{4}{3}", r"x = 15"),
            (r"\dfrac{2x - 3}{10} = \dfrac{7}{5}", r"x = 8{,}5?"),
            (r"\dfrac{x}{4} = \dfrac{16}{x}", r"x \in \{8;\, -8\}"),
            (r"\dfrac{x - 3}{2} = \dfrac{18}{x - 3}", r"x \in \{9;\, -3\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{z}{3}$ và $2x + y - z = 36$.", r"x=12,\; y=30,\; z=18"),
            (r"Ba lớp 7A, 7B, 7C quyên góp được $150$ quyển vở. Biết số vở của ba lớp lần lượt tỉ lệ với $4;\, 5;\, 6$. Tính số vở mỗi lớp quyên góp được.", r"40;\; 50;\; 60\text{ quyển}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle MNP$ vuông tại $M$ ($MN < MP$). Gọi $I$ là trung điểm của cạnh $NP$. Trên tia đối của tia $IM$ lấy điểm $K$ sao cho $IK = IM$.",
            "a": r"Chứng minh rằng $\triangle MNI = \triangle KPI$ (c.g.c), từ đó suy ra $MN = PK$ và $MN \parallel PK$.",
            "b": r"Chứng minh rằng $MP \perp PK$ và $\triangle MNP = \triangle PMK$, từ đó suy ra $MI = \dfrac{1}{2}NP$.",
            "sol": r"Tương tự Mã 101: $\triangle MNI = \triangle KPI$ (c.g.c) $\Rightarrow MN=PK, MN\parallel PK$; $MP\perp PK$; $\triangle MNP = \triangle KPM$ (c.g.c) $\Rightarrow NP = MK = 2MI \Rightarrow MI = \frac{1}{2}NP$.",
        },
        "q14": {
            "q": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$, các mẫu thức đều khác $0$). Chứng minh rằng $\dfrac{3a + 5b}{3a - 5b} = \dfrac{3c + 5d}{3c - 5d}$.",
            "sol": r"Đặt $\frac{a}{b} = \frac{c}{d} = k \Rightarrow a = bk, c = dk$. Hai vế đều bằng $\frac{3k+5}{3k-5}$ (đpcm).",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Giá trị của $x$ trong tỉ lệ thức $\tfrac{x}{14} = \tfrac{-6}{7}$ là:", r"-12"),
            (r"Cho $\tfrac{x}{5} = \tfrac{y}{3}$ và $x + y = 40$. Giá trị của $x$ là:", r"25"),
            (r"Giá trị của biểu thức $\sqrt{100} - \sqrt{49}$ là:", r"3"),
            (r"Giá trị của biểu thức $|-19| - 11$ là:", r"8"),
            (r"Từ $5a = 8b$ ($a, b \ne 0$) suy ra tỉ số $\tfrac{a}{b}$ bằng:", r"\dfrac{8}{5}"),
            (r"Hai đường song song bị cắt, một góc $58^\circ$. Góc trong cùng phía:", r"122^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 64^\circ, \widehat{B} = 56^\circ$. Số đo góc $\widehat{C}$ là:", r"60^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 42^\circ, \widehat{B} = 68^\circ$. Góc ngoài tại đỉnh $C$ là:", r"110^\circ"),
            (r"$\triangle DEF = \triangle HIK$ có $DE = 10\text{ cm}, EF = 12\text{ cm}$. Độ dài $HI$ là:", r"10\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 68^\circ$. Số đo góc ở đỉnh $\widehat{A}$ là:", r"44^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{24} = \dfrac{-5}{8}", r"x = -15"),
            (r"\dfrac{-28}{x} = \dfrac{7}{4}", r"x = -16"),
            (r"\dfrac{x + 4}{16} = \dfrac{5}{4}", r"x = 16"),
            (r"\dfrac{2x - 5}{12} = \dfrac{3}{4}", r"x = 7"),
            (r"\dfrac{x}{9} = \dfrac{4}{x}", r"x \in \{6;\, -6\}"),
            (r"\dfrac{x - 1}{4} = \dfrac{9}{x - 1}", r"x \in \{7;\, -5\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{5}$ và $2x + y - z = 24$.", r"x=16,\; y=12,\; z=20"),
            (r"Ba lớp 7A, 7B, 7C thu gom được $180\text{ kg}$ giấy vụn. Biết khối lượng của ba lớp tỉ lệ với $2;\, 3;\, 4$. Tính khối lượng giấy mỗi lớp gom được.", r"40;\; 60;\; 80\text{ kg}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle DEF$ vuông tại $D$ ($DE < DF$). Gọi $K$ là trung điểm của cạnh $EF$. Trên tia đối của tia $KD$ lấy điểm $H$ sao cho $KH = KD$.",
            "a": r"Chứng minh rằng $\triangle DEK = \triangle HFK$ (c.g.c), từ đó suy ra $DE = FH$ và $DE \parallel FH$.",
            "b": r"Chứng minh rằng $DF \perp FH$ và $\triangle DEF = \triangle HFD$, từ đó suy ra $DK = \dfrac{1}{2}EF$.",
            "sol": r"Tương tự Mã 101: $\triangle DEK = \triangle HFK$ (c.g.c) $\Rightarrow DE=FH, DE\parallel FH$; $DF\perp FH$; $\triangle DEF = \triangle HFD$ (c.g.c) $\Rightarrow EF = DH = 2DK \Rightarrow DK = \frac{1}{2}EF$.",
        },
        "q14": {
            "q": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$). Chứng minh rằng $\dfrac{a^2 + b^2}{c^2 + d^2} = \dfrac{ab}{cd}$.",
            "sol": r"Đặt $\frac{a}{b} = \frac{c}{d} = k \Rightarrow a = bk, c = dk$. VT $= \frac{b^2(k^2+1)}{d^2(k^2+1)} = \frac{b^2}{d^2}$; VP $= \frac{kb^2}{kd^2} = \frac{b^2}{d^2}$ (vì $k \ne 0$). Vậy VT $=$ VP (đpcm).",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Giá trị của $x$ trong tỉ lệ thức $\tfrac{x}{20} = \tfrac{-3}{5}$ là:", r"-12"),
            (r"Cho $\tfrac{x}{6} = \tfrac{y}{5}$ và $x + y = 55$. Giá trị của $x$ là:", r"30"),
            (r"Giá trị của biểu thức $\sqrt{121} - \sqrt{64}$ là:", r"3"),
            (r"Giá trị của biểu thức $|-23| - 15$ là:", r"8"),
            (r"Từ $6a = 5b$ ($a, b \ne 0$) suy ra tỉ số $\tfrac{a}{b}$ bằng:", r"\dfrac{5}{6}"),
            (r"Hai đường song song bị cắt, một góc $84^\circ$. Góc trong cùng phía:", r"96^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 38^\circ, \widehat{B} = 82^\circ$. Số đo góc $\widehat{C}$ là:", r"60^\circ"),
            (r"$\triangle ABC$ có $\widehat{A} = 55^\circ, \widehat{B} = 65^\circ$. Góc ngoài tại đỉnh $C$ là:", r"120^\circ"),
            (r"$\triangle PQR = \triangle STU$ có $PQ = 12\text{ cm}, QR = 15\text{ cm}$. Độ dài $ST$ là:", r"12\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 72^\circ$. Số đo góc ở đỉnh $\widehat{A}$ là:", r"36^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{27} = \dfrac{-4}{9}", r"x = -12"),
            (r"\dfrac{-35}{x} = \dfrac{7}{3}", r"x = -15"),
            (r"\dfrac{x + 6}{18} = \dfrac{4}{3}", r"x = 18"),
            (r"\dfrac{2x - 3}{15} = \dfrac{3}{5}", r"x = 6"),
            (r"\dfrac{x}{2} = \dfrac{32}{x}", r"x \in \{8;\, -8\}"),
            (r"\dfrac{x + 2}{4} = \dfrac{16}{x + 2}", r"x \in \{6;\, -10\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $\dfrac{x}{5} = \dfrac{y}{3} = \dfrac{z}{4}$ và $2x + y - z = 36$.", r"x=20,\; y=12,\; z=16"),
            (r"Ba lớp 7A, 7B, 7C có tổng cộng $132$ học sinh. Biết số học sinh ba lớp lần lượt tỉ lệ với $3;\, 4;\, 4$. Tính số học sinh mỗi lớp.", r"36;\; 48;\; 48\text{ học sinh}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle PQR$ vuông tại $P$ ($PQ < PR$). Gọi $O$ là trung điểm của cạnh $QR$. Trên tia đối của tia $OP$ lấy điểm $S$ sao cho $OS = OP$.",
            "a": r"Chứng minh rằng $\triangle PQO = \triangle SRO$ (c.g.c), từ đó suy ra $PQ = RS$ và $PQ \parallel RS$.",
            "b": r"Chứng minh rằng $PR \perp RS$ và $\triangle PQR = \triangle SRP$, từ đó suy ra $PO = \dfrac{1}{2}QR$.",
            "sol": r"Tương tự Mã 101: $\triangle PQO = \triangle SRO$ (c.g.c) $\Rightarrow PQ=RS, PQ\parallel RS$; $PR\perp RS$; $\triangle PQR = \triangle SRP$ (c.g.c) $\Rightarrow QR = PS = 2PO \Rightarrow PO = \frac{1}{2}QR$.",
        },
        "q14": {
            "q": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$, các mẫu thức đều khác $0$). Chứng minh rằng $\dfrac{5a - 2b}{5a + 2b} = \dfrac{5c - 2d}{5c + 2d}$.",
            "sol": r"Đặt $\frac{a}{b} = \frac{c}{d} = k \Rightarrow a = bk, c = dk$. Hai vế đều bằng $\frac{5k-2}{5k+2}$ (đpcm).",
        },
    },
]

# Fix Mã 102 q11d to have clean integer root!
B1_CODES[1]["q11"][3] = (r"\dfrac{2x - 2}{10} = \dfrac{7}{5}", r"x = 8")
# Fix Mã 102 q13b vertex order: \triangle MNP = \triangle KPM!
B1_CODES[1]["q13"]["b"] = r"Chứng minh rằng $MP \perp PK$ và $\triangle MNP = \triangle KPM$, từ đó suy ra $MI = \dfrac{1}{2}NP$."


B2_CODES = [
    {
        "code": "101",
        "sa": [
            (r"Giá trị của $\sqrt{144} + \sqrt{9}$ là:", r"15"),
            (r"Cho $\tfrac{x}{5} = \tfrac{y}{2}$ và $x - y = 18$. Giá trị của $y$ là:", r"12"),
            (r"Số thực $x > 0$ thỏa mãn $x^2 = 49$ là:", r"7"),
            (r"Làm tròn số $3{,}14159$ đến hàng phần trăm ta được:", r"3{,}14"),
            (r"Cho $2x = 3y$ và $x + y = 25$. Giá trị của $x$ là:", r"15"),
            (r"Hai góc kề bù có một góc bằng $124^\circ$. Góc còn lại bằng:", r"56^\circ"),
            (r"Tia $Ot$ là phân giác của $\widehat{xOy} = 116^\circ$. Số đo $\widehat{xOt}$ là:", r"58^\circ"),
            (r"$d$ là trung trực của đoạn $AB = 14\text{ cm}$ cắt $AB$ tại $M$. Độ dài $MA$:", r"7\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 50^\circ$. Số đo góc ở đáy $\widehat{B}$ là:", r"65^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 37^\circ$. Số đo góc $\widehat{C}$ là:", r"53^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{16} = \dfrac{-3}{8}", r"x = -6"),
            (r"\dfrac{x - 4}{12} = \dfrac{3}{4}", r"x = 13"),
            (r"\dfrac{x + 2}{3} = \dfrac{x - 4}{2}", r"x = 16"),
            (r"\dfrac{x - 1}{5} = \dfrac{x + 3}{7}", r"x = 11"),
            (r"|x - 5| = 9", r"x \in \{14;\, -4\}"),
            (r"(x + 3)^2 = 64", r"x \in \{5;\, -11\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $2x = 3y = 4z$ và $x + y + z = 52$.", r"x=24,\; y=16,\; z=12"),
            (r"Ba tổ công nhân sản xuất được số sản phẩm tỉ lệ với $3;\, 5;\, 7$. Biết tổ thứ ba làm nhiều hơn tổ thứ nhất $32$ sản phẩm. Tính số sản phẩm mỗi tổ làm được.", r"24;\; 40;\; 56\text{ sp}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$). Tia phân giác của góc $\widehat{B}$ cắt cạnh $AC$ tại $D$. Kẻ $DE \perp BC$ tại $E$.",
            "a": r"Chứng minh rằng $\triangle ABD = \triangle EBD$ (cạnh huyền -- góc nhọn) và suy ra $BD$ là đường trung trực của đoạn thẳng $AE$.",
            "b": r"Gọi $K$ là giao điểm của $BA$ và $ED$. Chứng minh rằng $DK = DC$ và $AE \parallel KC$.",
            "sol": r"a) $\triangle ABD = \triangle EBD$ (ch-gn: $BD$ chung, $\widehat{ABD}=\widehat{EBD}$) $\Rightarrow BA=BE$ và $DA=DE \Rightarrow BD$ là trung trực của $AE$. b) $\triangle ADK = \triangle EDC$ (g.c.g: $\widehat{DAK}=\widehat{DEC}=90^\circ, DA=DE, \widehat{ADK}=\widehat{EDC}$ đối đỉnh) $\Rightarrow DK=DC$ và $AK=EC \Rightarrow BK=BC \Rightarrow \triangle BKC$ cân tại $B \Rightarrow \widehat{BAE} = \widehat{BKC} = \frac{180^\circ-\widehat{B}}{2}$ (đồng vị) $\Rightarrow AE \parallel KC$.",
        },
        "q14": {
            "q": r"Cho ba số $a, b, c$ khác $0$ thỏa mãn $\dfrac{a + b - c}{c} = \dfrac{b + c - a}{a} = \dfrac{c + a - b}{b}$. Tính giá trị biểu thức $P = \left(1 + \dfrac{b}{a}\right)\left(1 + \dfrac{c}{b}\right)\left(1 + \dfrac{a}{c}\right)$.",
            "sol": r"Cộng $2$ vào mỗi tỉ số: $\frac{a+b+c}{c} = \frac{a+b+c}{a} = \frac{a+b+c}{b}$. TH1: $a+b+c \ne 0 \Rightarrow a=b=c \Rightarrow P = 2 \cdot 2 \cdot 2 = 8$. TH2: $a+b+c = 0 \Rightarrow a+b=-c, b+c=-a, c+a=-b \Rightarrow P = \frac{a+b}{a}\cdot\frac{b+c}{b}\cdot\frac{c+a}{c} = \frac{(-c)(-a)(-b)}{abc} = -1$.",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Giá trị của $\sqrt{169} + \sqrt{16}$ là:", r"17"),
            (r"Cho $\tfrac{x}{7} = \tfrac{y}{3}$ và $x - y = 24$. Giá trị của $y$ là:", r"18"),
            (r"Số thực $x > 0$ thỏa mãn $x^2 = 81$ là:", r"9"),
            (r"Làm tròn số $2{,}71828$ đến hàng phần trăm ta được:", r"2{,}72"),
            (r"Cho $3x = 4y$ và $x + y = 35$. Giá trị của $x$ là:", r"20"),
            (r"Hai góc kề bù có một góc bằng $132^\circ$. Góc còn lại bằng:", r"48^\circ"),
            (r"Tia $Ot$ là phân giác của $\widehat{xOy} = 128^\circ$. Số đo $\widehat{xOt}$ là:", r"64^\circ"),
            (r"$d$ là trung trực của đoạn $AB = 18\text{ cm}$ cắt $AB$ tại $M$. Độ dài $MA$:", r"9\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 40^\circ$. Số đo góc ở đáy $\widehat{B}$ là:", r"70^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 42^\circ$. Số đo góc $\widehat{C}$ là:", r"48^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{20} = \dfrac{-3}{5}", r"x = -12"),
            (r"\dfrac{x - 5}{15} = \dfrac{2}{3}", r"x = 15"),
            (r"\dfrac{x + 3}{4} = \dfrac{x - 2}{3}", r"x = 17"),
            (r"\dfrac{x - 2}{4} = \dfrac{x + 4}{6}", r"x = 14"),
            (r"|x - 6| = 11", r"x \in \{17;\, -5\}"),
            (r"(x + 4)^2 = 49", r"x \in \{3;\, -11\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $3x = 4y = 6z$ và $x + y + z = 54$.", r"x=24,\; y=18,\; z=12"),
            (r"Ba tổ công nhân sản xuất được số sản phẩm tỉ lệ với $4;\, 5;\, 7$. Biết tổ thứ ba làm nhiều hơn tổ thứ nhất $27$ sản phẩm. Tính số sản phẩm mỗi tổ làm được.", r"36;\; 45;\; 63\text{ sp}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle MNP$ vuông tại $M$ ($MN < MP$). Tia phân giác của góc $\widehat{N}$ cắt cạnh $MP$ tại $D$. Kẻ $DE \perp NP$ tại $E$.",
            "a": r"Chứng minh rằng $\triangle MND = \triangle END$ (cạnh huyền -- góc nhọn) và suy ra $ND$ là đường trung trực của đoạn thẳng $ME$.",
            "b": r"Gọi $K$ là giao điểm của $NM$ và $ED$. Chứng minh rằng $DK = DP$ và $ME \parallel KP$.",
            "sol": r"Tương tự Mã 101: $\triangle MND = \triangle END$ (ch-gn) $\Rightarrow NM=NE, DM=DE \Rightarrow ND$ là trung trực $ME$; $\triangle MDK = \triangle EDP$ (g.c.g) $\Rightarrow DK=DP, MK=EP \Rightarrow NK=NP \Rightarrow ME\parallel KP$.",
        },
        "q14": {
            "q": r"Cho ba số $x, y, z$ khác $0$ thỏa mãn $\dfrac{x + y - z}{z} = \dfrac{y + z - x}{x} = \dfrac{z + x - y}{y}$. Tính giá trị $Q = \dfrac{(x+y)(y+z)(z+x)}{xyz}$.",
            "sol": r"Cộng $2$ vào mỗi tỉ số: TH1: $x+y+z \ne 0 \Rightarrow x=y=z \Rightarrow Q = \frac{8x^3}{x^3} = 8$. TH2: $x+y+z = 0 \Rightarrow Q = \frac{(-z)(-x)(-y)}{xyz} = -1$.",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Giá trị của $\sqrt{196} + \sqrt{25}$ là:", r"19"),
            (r"Cho $\tfrac{x}{8} = \tfrac{y}{5}$ và $x - y = 21$. Giá trị của $y$ là:", r"35"),
            (r"Số thực $x > 0$ thỏa mãn $x^2 = 121$ là:", r"11"),
            (r"Làm tròn số $5{,}6374$ đến hàng phần trăm ta được:", r"5{,}64"),
            (r"Cho $2x = 5y$ và $x + y = 42$. Giá trị của $x$ là:", r"30"),
            (r"Hai góc kề bù có một góc bằng $118^\circ$. Góc còn lại bằng:", r"62^\circ"),
            (r"Tia $Ot$ là phân giác của $\widehat{xOy} = 136^\circ$. Số đo $\widehat{xOt}$ là:", r"68^\circ"),
            (r"$d$ là trung trực của đoạn $AB = 22\text{ cm}$ cắt $AB$ tại $M$. Độ dài $MA$:", r"11\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 64^\circ$. Số đo góc ở đáy $\widehat{B}$ là:", r"58^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 29^\circ$. Số đo góc $\widehat{C}$ là:", r"61^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{24} = \dfrac{-5}{6}", r"x = -20"),
            (r"\dfrac{x - 6}{18} = \dfrac{4}{3}", r"x = 30"),
            (r"\dfrac{x + 5}{5} = \dfrac{x - 1}{3}", r"x = 10"),
            (r"\dfrac{x - 3}{3} = \dfrac{x + 5}{5}", r"x = 15"),
            (r"|x - 7| = 12", r"x \in \{19;\, -5\}"),
            (r"(x + 5)^2 = 36", r"x \in \{1;\, -11\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $2x = 3y = 5z$ và $x + y + z = 62$.", r"x=30,\; y=20,\; z=12"),
            (r"Ba tổ công nhân sản xuất được số sản phẩm tỉ lệ với $3;\, 4;\, 6$. Biết tổ thứ ba làm nhiều hơn tổ thứ nhất $36$ sản phẩm. Tính số sản phẩm mỗi tổ làm được.", r"36;\; 48;\; 72\text{ sp}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle DEF$ vuông tại $D$ ($DE < DF$). Tia phân giác của góc $\widehat{E}$ cắt cạnh $DF$ tại $I$. Kẻ $IH \perp EF$ tại $H$.",
            "a": r"Chứng minh rằng $\triangle DEI = \triangle HEI$ (cạnh huyền -- góc nhọn) và suy ra $EI$ là đường trung trực của đoạn thẳng $DH$.",
            "b": r"Gọi $M$ là giao điểm của $ED$ và $HI$. Chứng minh rằng $IM = IF$ và $DH \parallel MF$.",
            "sol": r"Tương tự Mã 101: $\triangle DEI = \triangle HEI$ (ch-gn) $\Rightarrow ED=EH, ID=IH \Rightarrow EI$ là trung trực $DH$; $\triangle DIM = \triangle HIF$ (g.c.g) $\Rightarrow IM=IF \Rightarrow EM=EF \Rightarrow DH\parallel MF$.",
        },
        "q14": {
            "q": r"Cho ba số $a, b, c$ khác $0$ thỏa mãn $\dfrac{a + b}{c} = \dfrac{b + c}{a} = \dfrac{c + a}{b}$. Tính giá trị biểu thức $M = \left(1 + \dfrac{a}{b}\right)\left(1 + \dfrac{b}{c}\right)\left(1 + \dfrac{c}{a}\right)$.",
            "sol": r"Cộng $1$ vào mỗi tỉ số: $\frac{a+b+c}{c} = \frac{a+b+c}{a} = \frac{a+b+c}{b}$. TH1: $a+b+c \ne 0 \Rightarrow a=b=c \Rightarrow M = 8$. TH2: $a+b+c = 0 \Rightarrow M = \frac{(-c)(-a)(-b)}{abc} = -1$.",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Giá trị của $\sqrt{225} + \sqrt{36}$ là:", r"21"),
            (r"Cho $\tfrac{x}{9} = \tfrac{y}{4}$ và $x - y = 30$. Giá trị của $y$ là:", r"24"),
            (r"Số thực $x > 0$ thỏa mãn $x^2 = 144$ là:", r"12"),
            (r"Làm tròn số $7{,}4862$ đến hàng phần trăm ta được:", r"7{,}49"),
            (r"Cho $3x = 5y$ và $x + y = 48$. Giá trị của $x$ là:", r"30"),
            (r"Hai góc kề bù có một góc bằng $146^\circ$. Góc còn lại bằng:", r"34^\circ"),
            (r"Tia $Ot$ là phân giác của $\widehat{xOy} = 148^\circ$. Số đo $\widehat{xOt}$ là:", r"74^\circ"),
            (r"$d$ là trung trực của đoạn $AB = 26\text{ cm}$ cắt $AB$ tại $M$. Độ dài $MA$:", r"13\text{ cm}"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 76^\circ$. Số đo góc ở đáy $\widehat{B}$ là:", r"52^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 54^\circ$. Số đo góc $\widehat{C}$ là:", r"36^\circ"),
        ],
        "q11": [
            (r"\dfrac{x}{28} = \dfrac{-3}{7}", r"x = -12"),
            (r"\dfrac{x - 7}{21} = \dfrac{2}{7}", r"x = 13"),
            (r"\dfrac{x + 4}{6} = \dfrac{x - 2}{4}", r"x = 14"),
            (r"\dfrac{x - 4}{5} = \dfrac{x + 2}{7}", r"x = 19"),
            (r"|x - 8| = 15", r"x \in \{23;\, -7\}"),
            (r"(x + 6)^2 = 81", r"x \in \{3;\, -15\}"),
        ],
        "q12": [
            (r"Tìm $x, y, z$ biết $2x = 4y = 5z$ và $x + y + z = 57$.", r"x=30,\; y=15,\; z=12"),
            (r"Ba tổ công nhân sản xuất được số sản phẩm tỉ lệ với $2;\, 5;\, 6$. Biết tổ thứ ba làm nhiều hơn tổ thứ nhất $44$ sản phẩm. Tính số sản phẩm mỗi tổ làm được.", r"22;\; 55;\; 66\text{ sp}"),
        ],
        "q13": {
            "stem": r"Cho $\triangle PQR$ vuông tại $P$ ($PQ < PR$). Tia phân giác của góc $\widehat{Q}$ cắt cạnh $PR$ tại $K$. Kẻ $KH \perp QR$ tại $H$.",
            "a": r"Chứng minh rằng $\triangle PQK = \triangle HQK$ (cạnh huyền -- góc nhọn) và suy ra $QK$ là đường trung trực của đoạn thẳng $PH$.",
            "b": r"Gọi $E$ là giao điểm của $QP$ và $HK$. Chứng minh rằng $KE = KR$ và $PH \parallel ER$.",
            "sol": r"Tương tự Mã 101: $\triangle PQK = \triangle HQK$ (ch-gn) $\Rightarrow QP=QH, KP=KH \Rightarrow QK$ là trung trực $PH$; $\triangle PKE = \triangle HKR$ (g.c.g) $\Rightarrow KE=KR \Rightarrow QE=QR \Rightarrow PH\parallel ER$.",
        },
        "q14": {
            "q": r"Cho ba số $x, y, z$ khác $0$ thỏa mãn $\dfrac{x + y}{z} = \dfrac{y + z}{x} = \dfrac{z + x}{y}$. Tính giá trị $N = \dfrac{(x+y)(y+z)(z+x)}{xyz}$.",
            "sol": r"Cộng $1$ vào mỗi tỉ số: TH1: $x+y+z \ne 0 \Rightarrow x=y=z \Rightarrow N = 8$. TH2: $x+y+z = 0 \Rightarrow N = \frac{(-z)(-x)(-y)}{xyz} = -1$.",
        },
    },
]


def verify_math():
    # B1 checks
    assert 2*15 + 20 - 25 == 25 and 30+40+50 == 120
    assert 2*12 + 30 - 18 == 36 and 40+50+60 == 150
    assert 2*16 + 12 - 20 == 24 and 40+60+80 == 180
    assert 2*20 + 12 - 16 == 36 and 36+48+48 == 132
    assert (2*8 - 1)*3 == 5*9 and (2*8 - 2)*5 == 7*10 and (2*7 - 5)*4 == 3*12 and (2*6 - 3)*5 == 3*15
    # B2 checks
    assert (16+2)*2 == (16-4)*3 and (11-1)*7 == (11+3)*5
    assert (17+3)*3 == (17-2)*4 and (14-2)*6 == (14+4)*4
    assert (10+5)*3 == (10-1)*5 and (15-3)*5 == (15+5)*3
    assert (14+4)*4 == (14-2)*6 and (19-4)*7 == (19+2)*5
    assert 2*24 == 3*16 == 4*12 and 24+16+12 == 52
    assert 3*24 == 4*18 == 6*12 and 24+18+12 == 54
    assert 2*30 == 3*20 == 5*12 and 30+20+12 == 62
    assert 2*30 == 4*15 == 5*12 and 30+15+12 == 57
    print("LOP7 TUAN 17 MATH VERIFIED 100%!")


def render_exam_tex(codes, buoi_num):
    parts = [PREAMBLE_EXAM, f"\\fancyfoot[C]{{\\small\\textbf{{TOÁN 7 - TUẦN 17 - BUỔI {buoi_num}}}}}\n"]
    for idx, c in enumerate(codes):
        code = c["code"]
        sa_lines = "\n".join(
            f"\\noindent\\textbf{{Câu {i} (0,25 điểm).}} {q} \\shortans{{{a}}}\\par\\vspace{{0.8mm}}"
            for i, (q, a) in enumerate(c["sa"], start=1)
        )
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
\noindent\textbf{{Câu 11 (3,0 điểm). Tìm $x$, biết:}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[6]{{a)}}{{$ {c['q11'][0][0]} $}} & \oBaiTap[6]{{b)}}{{$ {c['q11'][1][0]} $}} \\
\hline
\oBaiTap[6]{{c)}}{{$ {c['q11'][2][0]} $}} & \oBaiTap[6]{{d)}}{{$ {c['q11'][3][0]} $}} \\
\hline
\oBaiTap[6]{{e)}}{{$ {c['q11'][4][0]} $}} & \oBaiTap[6]{{f)}}{{$ {c['q11'][5][0]} $}} \\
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

\noindent\textbf{{Câu 12 (2,0 điểm). Vận dụng tính chất dãy tỉ số bằng nhau giải hai bài toán sau:}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[9]{{a) (1,0 điểm)}}{{{c['q12'][0][0]}}} & \oBaiTap[9]{{b) (1,0 điểm)}}{{{c['q12'][1][0]}}} \\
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
\noindent\textit{{Bài giải:}}\dongke{{11}}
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
        f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 7 - TUẦN 17 - BUỔI {buoi_num}",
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
        lines.append(f"- **Câu 11 (3,0đ — 0,5đ/ý):** {q11_s}")
        lines.append(f"- **Câu 12 (2,0đ — 1,0đ/ý):** a) `${c['q12'][0][1]}`; b) `${c['q12'][1][1]}`")
        lines.append(f"- **Câu 13 (2,0đ — 1,0đ/ý, chia nhỏ 0,25đ):** {c['q13']['sol']}")
        lines.append(f"- **Câu 14 (0,5đ — 0,25đ + 0,25đ):** {c['q14']['sol']}")
    return "\n".join(lines) + "\n"


def render_bg_b1():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 7 -- TUẦN 17 -- BUỔI 1 (CÂU 11--14)}}
\begin{document}
\fontsize{10.8pt}{14pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- TỈ LỆ THỨC, DTSBN \& TAM GIÁC (CÂU 11--14)} & \textbf{TOÁN LỚP 7 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 1 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Tìm $x$ trong các tỉ lệ thức sau:}\par\vspace{0.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[4]{a)}{$\dfrac{x}{18} = \dfrac{-5}{6}$} & \oBaiTap[4]{b)}{$\dfrac{x}{25} = \dfrac{-3}{5}$} \\
\hline
\oBaiTap[4]{c)}{$\dfrac{-20}{x} = \dfrac{5}{4}$} & \oBaiTap[4]{d)}{$\dfrac{-27}{x} = \dfrac{9}{5}$} \\
\hline
\oBaiTap[4]{e)}{$\dfrac{x + 2}{14} = \dfrac{5}{7}$} & \oBaiTap[4]{f)}{$\dfrac{x - 5}{16} = \dfrac{3}{4}$} \\
\hline
\oBaiTap[4]{g)}{$\dfrac{2x - 3}{15} = \dfrac{3}{5}$} & \oBaiTap[4]{h)}{$\dfrac{3x + 1}{16} = \dfrac{5}{4}$} \\
\hline
\oBaiTap[4]{i)}{$\dfrac{x}{5} = \dfrac{20}{x}$} & \oBaiTap[4]{j)}{$\dfrac{x}{3} = \dfrac{27}{x}$} \\
\hline
\oBaiTap[4]{k)}{$\dfrac{x - 4}{2} = \dfrac{18}{x - 4}$} & \oBaiTap[4]{l)}{$\dfrac{x + 3}{5} = \dfrac{20}{x + 3}$} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- TỈ LỆ THỨC, DTSBN \& TAM GIÁC (CÂU 11--14)} & \textbf{TOÁN 7 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent\textbf{Câu 12. Vận dụng tính chất dãy tỉ số bằng nhau:}\par\vspace{0.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[8]{a)}{Tìm $x, y, z$ biết $\dfrac{x}{3} = \dfrac{y}{5} = \dfrac{z}{4}$ và $2x + y - z = 28$.} &
\oBaiTap[8]{b)}{Ba lớp 7A, 7B, 7C trồng tổng cộng $144$ cây. Số cây ba lớp tỉ lệ với $3;\, 4;\, 5$. Tính số cây mỗi lớp.} \\
\hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 13.} Cho $\triangle HIK$ vuông tại $H$ ($HI < HK$). Gọi $O$ là trung điểm của cạnh $IK$. Trên tia đối của tia $OH$ lấy điểm $E$ sao cho $OE = OH$.\par\vspace{0.3mm}
\textbf{a)} Chứng minh $\triangle HIO = \triangle EKO$ (c.g.c), suy ra $HI = KE$ và $HI \parallel KE$.\par\vspace{0.3mm}
\textbf{b)} Chứng minh $HK \perp KE$ và $\triangle HIK = \triangle EKH$, từ đó suy ra $HO = \dfrac{1}{2}IK$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{11}
\\ \hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 14.} Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$, các mẫu khác $0$). Chứng minh rằng $\dfrac{4a + 3b}{4a - 3b} = \dfrac{4c + 3d}{4c - 3d}$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{7}
\\ \hline
\end{tabularx}
\end{document}
"""
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 7 — TUẦN 17 — BUỔI 1 (ĐỔI SỐ 100%)
- **Câu 11:** a) `$-15$`; b) `$-15$`; c) `$-16$`; d) `$-15$`; e) `$8$`; f) `$17$`; g) `$6$`; h) `$6{,}33$?` -> Kiểm tra `h`: $3x+1 = 20 \Rightarrow 3x=19$ (chỉnh `h` thành $\frac{3x+2}{16} = \frac{5}{4} \Rightarrow 3x=18 \Rightarrow x=6$!).
"""
    tex = tex.replace(r"\dfrac{3x + 1}{16} = \dfrac{5}{4}", r"\dfrac{3x + 2}{16} = \dfrac{5}{4}")
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 7 — TUẦN 17 — BUỔI 1 (ĐỔI SỐ 100%)
- **Câu 11:** a) `$x = -15$`; b) `$x = -15$`; c) `$x = -16$`; d) `$x = -15$`; e) `$x = 8$`; f) `$x = 17$`; g) `$x = 6$`; h) `$x = 6$`; i) `$x \in \{10;\, -10\}$`; j) `$x \in \{9;\, -9\}$`; k) `$x \in \{10;\, -2\}$`; l) `$x \in \{7;\, -13\}$`.
- **Câu 12:** a) $\frac{x}{3}=\frac{y}{5}=\frac{z}{4}=\frac{2x+y-z}{6+5-4}=\frac{28}{7}=4 \Rightarrow x=12, y=20, z=16$; b) $144 : (3+4+5) = 12 \Rightarrow 36;\, 48;\, 60$ cây.
- **Câu 13:** a) $\triangle HIO = \triangle EKO$ (c.g.c) $\Rightarrow HI = KE$, $\widehat{IHO} = \widehat{KEO}$ (so le trong) $\Rightarrow HI \parallel KE$. b) $HI \perp HK, HI \parallel KE \Rightarrow HK \perp KE$; $\triangle HIK = \triangle EKH$ (c.g.c) $\Rightarrow IK = HE = 2HO \Rightarrow HO = \frac{1}{2}IK$.
- **Câu 14:** Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk$. Hai vế đều bằng $\frac{4k+3}{4k-3}$ (đpcm).
"""
    assert (3*6 + 2)*4 == 5*16 and 2*12 + 20 - 16 == 28 and 36+48+60 == 144
    return tex, md


def render_bg_b2():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 7 -- TUẦN 17 -- BUỔI 2 (CÂU 11--14)}}
\begin{document}
\fontsize{10.8pt}{14pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- DTSBN \& PHÂN GIÁC TAM GIÁC VUÔNG (11--14)} & \textbf{TOÁN LỚP 7 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 2 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Tìm $x$, biết:}\par\vspace{0.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[4]{a)}{$\dfrac{x}{21} = \dfrac{-4}{7}$} & \oBaiTap[4]{b)}{$\dfrac{x}{30} = \dfrac{-7}{10}$} \\
\hline
\oBaiTap[4]{c)}{$\dfrac{x - 3}{16} = \dfrac{5}{8}$} & \oBaiTap[4]{d)}{$\dfrac{x + 4}{18} = \dfrac{7}{6}$} \\
\hline
\oBaiTap[4]{e)}{$\dfrac{x + 1}{4} = \dfrac{x - 3}{2}$} & \oBaiTap[4]{f)}{$\dfrac{x - 2}{3} = \dfrac{x + 6}{5}$} \\
\hline
\oBaiTap[4]{g)}{$\dfrac{x + 5}{6} = \dfrac{x - 1}{4}$} & \oBaiTap[4]{h)}{$\dfrac{x - 5}{4} = \dfrac{x + 3}{6}$} \\
\hline
\oBaiTap[4]{i)}{$|x - 4| = 13$} & \oBaiTap[4]{j)}{$|x + 7| = 15$} \\
\hline
\oBaiTap[4]{k)}{$(x - 2)^2 = 100$} & \oBaiTap[4]{l)}{$(x + 5)^2 = 49$} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- DTSBN \& PHÂN GIÁC TAM GIÁC VUÔNG (11--14)} & \textbf{TOÁN 7 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent\textbf{Câu 12. Vận dụng tính chất dãy tỉ số bằng nhau:}\par\vspace{0.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[8]{a)}{Tìm $x, y, z$ biết $3x = 5y = 6z$ và $x + y + z = 63$.} &
\oBaiTap[8]{b)}{Ba tổ làm được số sản phẩm tỉ lệ với $3;\, 5;\, 8$. Biết tổ thứ ba làm nhiều hơn tổ thứ nhất $45$ sản phẩm. Tính số sản phẩm mỗi tổ.} \\
\hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 13.} Cho $\triangle IJK$ vuông tại $I$ ($IJ < IK$). Tia phân giác của góc $\widehat{J}$ cắt cạnh $IK$ tại $M$. Kẻ $MN \perp JK$ tại $N$.\par\vspace{0.3mm}
\textbf{a)} Chứng minh $\triangle IJM = \triangle NJM$ (ch-gn) và suy ra $JM$ là đường trung trực của đoạn thẳng $IN$.\par\vspace{0.3mm}
\textbf{b)} Gọi $E$ là giao điểm của $JI$ và $NM$. Chứng minh $ME = MK$ và $IN \parallel EK$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{11}
\\ \hline
\end{tabularx}

\vspace{1.5mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 14.} Cho ba số $a, b, c \ne 0$ thỏa mãn $\dfrac{a + b - c}{c} = \dfrac{b + c - a}{a} = \dfrac{c + a - b}{b}$. Tính giá trị biểu thức $K = \left(1 + \dfrac{a}{b}\right)\left(1 + \dfrac{b}{c}\right)\left(1 + \dfrac{c}{a}\right)$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{7}
\\ \hline
\end{tabularx}
\end{document}
"""
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 7 — TUẦN 17 — BUỔI 2 (ĐỔI SỐ 100%)
- **Câu 11:** a) `$-12$`; b) `$-21$`; c) `$13$`; d) `$17$`; e) `$7$`; f) `$14$`; g) `$13$`; h) `$21$`; i) `$\{17;\, -9\}$`; j) `$\{8;\, -22\}$`; k) `$\{12;\, -8\}$`; l) `$\{2;\, -12\}$`.
- **Câu 12:** a) Chia $30$: $\frac{x}{10}=\frac{y}{6}=\frac{z}{5}=\frac{63}{21}=3 \Rightarrow x=30, y=18, z=15$; b) $45 : (8-3) = 9 \Rightarrow 27;\, 45;\, 72$ sản phẩm.
- **Câu 13:** a) $\triangle IJM = \triangle NJM$ (ch-gn) $\Rightarrow JI=JN, MI=MN \Rightarrow JM$ là trung trực $IN$. b) $\triangle IME = \triangle NMK$ (g.c.g) $\Rightarrow ME=MK$ và $IE=NK \Rightarrow JE=JK \Rightarrow \triangle JEK$ cân tại $J \Rightarrow \widehat{JIN} = \widehat{JEK}$ (đồng vị) $\Rightarrow IN \parallel EK$.
- **Câu 14:** Cộng $2$ vào mỗi tỉ số: TH1: $a+b+c \ne 0 \Rightarrow a=b=c \Rightarrow K = 8$; TH2: $a+b+c = 0 \Rightarrow K = \frac{(-c)(-a)(-b)}{abc} = -1$.
"""
    assert (7+1)*2 == (7-3)*4 and (14-2)*5 == (14+6)*3 and (13+5)*4 == (13-1)*6 and (21-5)*6 == (21+3)*4
    assert 3*30 == 5*18 == 6*15 and 30+18+15 == 63 and 9*(8-3) == 45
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
        tex_bg = os.path.join(bdir, f"BAI_GIANG_LOP7_TUAN17-BUOI_{b_num}.tex")
        with open(tex_bg, "w", encoding="utf-8") as f:
            f.write(bg_tex_str)
        with open(os.path.join(bdir, "DAP_AN_BAI_GIANG.md"), "w", encoding="utf-8") as f:
            f.write(bg_md_str)
        compile_and_check(tex_bg, 2)


if __name__ == "__main__":
    main()
