# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 8 - Tuần 15 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md: Header 3 cột (Họ & Tên | Mã HS 4 ô | <MÃ> - 1/2),
Footer chính giữa đáy trang (TOÁN 8 - TUẦN 15 - BUỔI 1/2), 8 trang chuẩn/buổi.
"""
import os, shutil, subprocess, pymupdf, sympy as sp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EX_TEST_SRC = r"d:\GitHub\SOANBAI-main\LOP6\2_CHK_1\TUAN_15\buoi_1\ex_test.sty"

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
\fancyfoot[C]{{\small\textbf{{TOÁN 8 - TUẦN 15 - BUỔI {buoi_num}}}}}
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
\oBaiTap[{dk11}]{{a)}}{{{c11[0][0]}}} & \oBaiTap[{dk11}]{{b)}}{{{c11[1][0]}}} \\
\hline
\oBaiTap[{dk11}]{{c)}}{{{c11[2][0]}}} & \oBaiTap[{dk11}]{{d)}}{{{c11[3][0]}}} \\
\hline
\oBaiTap[{dk11_last}]{{e)}}{{{c11[4][0]}}} & \oBaiTap[{dk11_last}]{{f)}}{{{c11[5][0]}}} \\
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

\noindent\textbf{{Câu 12 (2,0 điểm). {d["c12_title"]}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk12a}]{{a)}}{{{d["c12"][0][0]}}} & \oBaiTap[{dk12a}]{{b)}}{{{d["c12"][1][0]}}} \\
\hline
\oBaiTap[{dk12b}]{{c)}}{{{d["c12"][2][0]}}} & \oBaiTap[{dk12b}]{{d)}}{{{d["c12"][3][0]}}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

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

\vspace{{1.2mm}}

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
    parts.append("\\end{document}\n")
    return "".join(parts)

# ==================== BUỔI 1: HĐT, NHÂN TỬ, TÌM x & TỨ GIÁC ĐẶC BIỆT ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Khai triển $(x + 3)^2$ ta được đa thức:", r"x^2+6x+9"),
            (r"Giá trị của biểu thức $47^2 - 43^2$ là:", "360"),
            (r"Phân tích đa thức $x^2 - 9$ thành nhân tử ta được:", r"(x-3)(x+3)"),
            (r"Kết quả của phép chia $(6x^3y^2) : (2xy)$ là:", r"3x^2y"),
            (r"Điều kiện xác định của phân thức $\dfrac{x + 1}{x - 5}$ là:", r"x \ne 5"),
            (r"Rút gọn phân thức $\dfrac{x^2 - 4}{x + 2}$ (với $x \ne -2$) được:", r"x - 2"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=80^\circ, \widehat{B}=95^\circ, \widehat{C}=105^\circ$. Số đo $\widehat{D}$ là:", r"80^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 65^\circ$. Số đo góc $\widehat{B}$ là:", r"115^\circ"),
            (r"Tam giác $ABC$ có $BC = 14\text{ cm}$, đường trung bình $MN \parallel BC$ dài:", r"7\text{ cm}"),
            (r"Hình thoi có hai đường chéo $6\text{ cm}$ và $8\text{ cm}$. Độ dài cạnh hình thoi là:", r"5\text{ cm}"),
        ],
        "c11_title": r"Phân tích các đa thức sau thành nhân tử (ý a--d) và rút gọn (ý e--f):",
        "c11": [
            (r"$3x^2 - 12x$", r"$3x(x - 4)$"),
            (r"$x^2 - 6x + 9 - y^2$", r"$(x - 3 - y)(x - 3 + y)$"),
            (r"$x^2 - xy + 5x - 5y$", r"$(x - y)(x + 5)$"),
            (r"$x^2 - 5x + 6$", r"$(x - 2)(x - 3)$"),
            (r"$(x + 2)^2 - (x - 2)(x + 2)$", r"$4x + 8$"),
            (r"$(2x - 1)^2 + (2x + 1)^2 - 2(4x^2 - 1)$", r"$4$"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 3)^2 - x(x - 4) = 19$", r"$x = 1$"),
            (r"$5x(x - 2) - (x - 2) = 0$", r"$x \in \{2; \frac{1}{5}\}$"),
            (r"$(2x - 1)^2 - 9 = 0$", r"$x \in \{2; -1\}$"),
            (r"$x^3 - 16x = 0$", r"$x \in \{0; 4; -4\}$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ vuông tại $A$, đường trung tuyến $AM$. Gọi $D$ là trung điểm của cạnh $AB$, lấy điểm $E$ đối xứng với $M$ qua $D$.",
        "c13_a": r"Chứng minh tứ giác $AEBM$ là hình thoi.",
        "c13_b": r"Chứng minh tứ giác $AEMC$ là hình bình hành. Tìm điều kiện của $\triangle ABC$ để tứ giác $AEBM$ là hình vuông.",
        "c13_ans": r"a) $D$ trung điểm $AB, EM \Rightarrow AEBM$ hình bình hành; $DM$ đường trung bình $\triangle ABC \Rightarrow DM \parallel AC \perp AB \Rightarrow EM \perp AB \Rightarrow AEBM$ hình thoi. b) $EM \parallel AC, EM=2DM=AC \Rightarrow AEMC$ hình bình hành; $AEBM$ hình vuông $\Leftrightarrow AB = EM = AC \Leftrightarrow \triangle ABC$ vuông cân tại $A$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = x^2 - 4x + y^2 + 6y + 18$.",
        "c14_ans": r"$P = (x - 2)^2 + (y + 3)^2 + 5 \ge 5$. Vậy $\min P = 5$ khi $x = 2$ và $y = -3$.",
    },
    {
        "code": "102",
        "short": [
            (r"Khai triển $(x - 4)^2$ ta được đa thức:", r"x^2-8x+16"),
            (r"Giá trị của biểu thức $56^2 - 44^2$ là:", "1200"),
            (r"Phân tích đa thức $x^2 - 16$ thành nhân tử ta được:", r"(x-4)(x+4)"),
            (r"Kết quả của phép chia $(8x^4y^3) : (4x^2y)$ là:", r"2x^2y^2"),
            (r"Điều kiện xác định của phân thức $\dfrac{x - 2}{x + 3}$ là:", r"x \ne -3"),
            (r"Rút gọn phân thức $\dfrac{x^2 - 9}{x - 3}$ (với $x \ne 3$) được:", r"x + 3"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=70^\circ, \widehat{B}=110^\circ, \widehat{C}=85^\circ$. Số đo $\widehat{D}$ là:", r"95^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 75^\circ$. Số đo góc $\widehat{B}$ là:", r"105^\circ"),
            (r"Tam giác $ABC$ có $BC = 18\text{ cm}$, đường trung bình $MN \parallel BC$ dài:", r"9\text{ cm}"),
            (r"Hình thoi có hai đường chéo $12\text{ cm}$ và $16\text{ cm}$. Độ dài cạnh hình thoi là:", r"10\text{ cm}"),
        ],
        "c11_title": r"Phân tích các đa thức sau thành nhân tử (ý a--d) và rút gọn (ý e--f):",
        "c11": [
            (r"$4x^2 - 20x$", r"$4x(x - 5)$"),
            (r"$x^2 + 4x + 4 - y^2$", r"$(x + 2 - y)(x + 2 + y)$"),
            (r"$x^2 + xy - 3x - 3y$", r"$(x + y)(x - 3)$"),
            (r"$x^2 - 7x + 12$", r"$(x - 3)(x - 4)$"),
            (r"$(x + 3)^2 - (x - 3)(x + 3)$", r"$6x + 18$"),
            (r"$(3x - 1)^2 + (3x + 1)^2 - 2(9x^2 - 1)$", r"$4$"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 2)^2 - x(x - 5) = 22$", r"$x = 2$"),
            (r"$3x(x + 4) - (x + 4) = 0$", r"$x \in \{-4; \frac{1}{3}\}$"),
            (r"$(2x + 3)^2 - 25 = 0$", r"$x \in \{1; -4\}$"),
            (r"$x^3 - 25x = 0$", r"$x \in \{0; 5; -5\}$"),
        ],
        "c13_stem": r"Cho $\triangle MNP$ vuông tại $M$, đường trung tuyến $MI$. Gọi $K$ là trung điểm của cạnh $MN$, lấy điểm $Q$ đối xứng với $I$ qua $K$.",
        "c13_a": r"Chứng minh tứ giác $MQNI$ là hình thoi.",
        "c13_b": r"Chứng minh tứ giác $MQIP$ là hình bình hành. Tìm điều kiện của $\triangle MNP$ để tứ giác $MQNI$ là hình vuông.",
        "c13_ans": r"a) $K$ trung điểm $MN, IQ \Rightarrow MQNI$ hình bình hành; $KI \parallel MP \perp MN \Rightarrow IQ \perp MN \Rightarrow MQNI$ hình thoi. b) $IQ \parallel MP, IQ = MP \Rightarrow MQIP$ hình bình hành; $MQNI$ hình vuông $\Leftrightarrow MN = IQ = MP \Leftrightarrow \triangle MNP$ vuông cân tại $M$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = x^2 + 6x + y^2 - 2y + 14$.",
        "c14_ans": r"$P = (x + 3)^2 + (y - 1)^2 + 4 \ge 4$. Vậy $\min P = 4$ khi $x = -3$ và $y = 1$.",
    },
    {
        "code": "103",
        "short": [
            (r"Khai triển $(x + 5)^2$ ta được đa thức:", r"x^2+10x+25"),
            (r"Giá trị của biểu thức $63^2 - 37^2$ là:", "2600"),
            (r"Phân tích đa thức $x^2 - 25$ thành nhân tử ta được:", r"(x-5)(x+5)"),
            (r"Kết quả của phép chia $(12x^3y^4) : (3xy^2)$ là:", r"4x^2y^2"),
            (r"Điều kiện xác định của phân thức $\dfrac{2x + 1}{x - 7}$ là:", r"x \ne 7"),
            (r"Rút gọn phân thức $\dfrac{x^2 - 16}{x + 4}$ (với $x \ne -4$) được:", r"x - 4"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=90^\circ, \widehat{B}=85^\circ, \widehat{C}=115^\circ$. Số đo $\widehat{D}$ là:", r"70^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 55^\circ$. Số đo góc $\widehat{B}$ là:", r"125^\circ"),
            (r"Tam giác $ABC$ có $BC = 22\text{ cm}$, đường trung bình $MN \parallel BC$ dài:", r"11\text{ cm}"),
            (r"Hình thoi có hai đường chéo $10\text{ cm}$ và $24\text{ cm}$. Độ dài cạnh hình thoi là:", r"13\text{ cm}"),
        ],
        "c11_title": r"Phân tích các đa thức sau thành nhân tử (ý a--d) và rút gọn (ý e--f):",
        "c11": [
            (r"$5x^2 - 15x$", r"$5x(x - 3)$"),
            (r"$x^2 - 8x + 16 - y^2$", r"$(x - 4 - y)(x - 4 + y)$"),
            (r"$x^2 - xy + 4x - 4y$", r"$(x - y)(x + 4)$"),
            (r"$x^2 - 6x + 8$", r"$(x - 2)(x - 4)$"),
            (r"$(x + 4)^2 - (x - 4)(x + 4)$", r"$8x + 32$"),
            (r"$(2x - 3)^2 + (2x + 3)^2 - 2(4x^2 - 9)$", r"$36$"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 4)^2 - x(x - 2) = 36$", r"$x = 2$"),
            (r"$4x(x - 3) - (x - 3) = 0$", r"$x \in \{3; \frac{1}{4}\}$"),
            (r"$(3x - 2)^2 - 16 = 0$", r"$x \in \{2; -\frac{2}{3}\}$"),
            (r"$x^3 - 9x = 0$", r"$x \in \{0; 3; -3\}$"),
        ],
        "c13_stem": r"Cho $\triangle DEF$ vuông tại $D$, đường trung tuyến $DO$. Gọi $H$ là trung điểm của cạnh $DE$, lấy điểm $K$ đối xứng với $O$ qua $H$.",
        "c13_a": r"Chứng minh tứ giác $DKEO$ là hình thoi.",
        "c13_b": r"Chứng minh tứ giác $DKOF$ là hình bình hành. Tìm điều kiện của $\triangle DEF$ để tứ giác $DKEO$ là hình vuông.",
        "c13_ans": r"a) $H$ trung điểm $DE, OK \Rightarrow DKEO$ hình bình hành; $HO \parallel DF \perp DE \Rightarrow OK \perp DE \Rightarrow DKEO$ hình thoi. b) $OK \parallel DF, OK = DF \Rightarrow DKOF$ hình bình hành; $DKEO$ hình vuông $\Leftrightarrow DE = OK = DF \Leftrightarrow \triangle DEF$ vuông cân tại $D$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = x^2 - 8x + y^2 - 4y + 26$.",
        "c14_ans": r"$P = (x - 4)^2 + (y - 2)^2 + 6 \ge 6$. Vậy $\min P = 6$ khi $x = 4$ và $y = 2$.",
    },
    {
        "code": "104",
        "short": [
            (r"Khai triển $(x - 6)^2$ ta được đa thức:", r"x^2-12x+36"),
            (r"Giá trị của biểu thức $75^2 - 25^2$ là:", "5000"),
            (r"Phân tích đa thức $x^2 - 36$ thành nhân tử ta được:", r"(x-6)(x+6)"),
            (r"Kết quả của phép chia $(15x^5y^2) : (5x^2y)$ là:", r"3x^3y"),
            (r"Điều kiện xác định của phân thức $\dfrac{x + 4}{x - 9}$ là:", r"x \ne 9"),
            (r"Rút gọn phân thức $\dfrac{x^2 - 25}{x - 5}$ (với $x \ne 5$) được:", r"x + 5"),
            (r"Tứ giác $ABCD$ có $\widehat{A}=100^\circ, \widehat{B}=75^\circ, \widehat{C}=95^\circ$. Số đo $\widehat{D}$ là:", r"90^\circ"),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 80^\circ$. Số đo góc $\widehat{B}$ là:", r"100^\circ"),
            (r"Tam giác $ABC$ có $BC = 26\text{ cm}$, đường trung bình $MN \parallel BC$ dài:", r"13\text{ cm}"),
            (r"Hình thoi có hai đường chéo $16\text{ cm}$ và $30\text{ cm}$. Độ dài cạnh hình thoi là:", r"17\text{ cm}"),
        ],
        "c11_title": r"Phân tích các đa thức sau thành nhân tử (ý a--d) và rút gọn (ý e--f):",
        "c11": [
            (r"$6x^2 - 18x$", r"$6x(x - 3)$"),
            (r"$x^2 + 6x + 9 - y^2$", r"$(x + 3 - y)(x + 3 + y)$"),
            (r"$x^2 + xy - 6x - 6y$", r"$(x + y)(x - 6)$"),
            (r"$x^2 - 8x + 15$", r"$(x - 3)(x - 5)$"),
            (r"$(x + 5)^2 - (x - 5)(x + 5)$", r"$10x + 50$"),
            (r"$(x - 4)^2 + (x + 4)^2 - 2(x^2 - 16)$", r"$64$"),
        ],
        "c12_title": r"Tìm $x$, biết:",
        "c12": [
            (r"$(x + 1)^2 - x(x - 6) = 17$", r"$x = 2$"),
            (r"$2x(x + 5) - (x + 5) = 0$", r"$x \in \{-5; \frac{1}{2}\}$"),
            (r"$(2x - 5)^2 - 9 = 0$", r"$x \in \{4; 1\}$"),
            (r"$x^3 - 36x = 0$", r"$x \in \{0; 6; -6\}$"),
        ],
        "c13_stem": r"Cho $\triangle PQR$ vuông tại $P$, đường trung tuyến $PM$. Gọi $N$ là trung điểm của cạnh $PQ$, lấy điểm $K$ đối xứng với $M$ qua $N$.",
        "c13_a": r"Chứng minh tứ giác $PKQM$ là hình thoi.",
        "c13_b": r"Chứng minh tứ giác $PKMR$ là hình bình hành. Tìm điều kiện của $\triangle PQR$ để tứ giác $PKQM$ là hình vuông.",
        "c13_ans": r"a) $N$ trung điểm $PQ, MK \Rightarrow PKQM$ hình bình hành; $NM \parallel PR \perp PQ \Rightarrow MK \perp PQ \Rightarrow PKQM$ hình thoi. b) $MK \parallel PR, MK = PR \Rightarrow PKMR$ hình bình hành; $PKQM$ hình vuông $\Leftrightarrow PQ = MK = PR \Leftrightarrow \triangle PQR$ vuông cân tại $P$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = x^2 + 2x + y^2 + 8y + 20$.",
        "c14_ans": r"$P = (x + 1)^2 + (y + 4)^2 + 3 \ge 3$. Vậy $\min P = 3$ khi $x = -1$ và $y = -4$.",
    },
]

# ==================== BUỔI 2: PHÂN THỨC ĐẠI SỐ & THALÈS - PHÂN GIÁC ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{3x}{x^2 - 9}$ là:", r"x \ne \pm 3"),
            (r"Rút gọn phân thức $\dfrac{6x^2y}{9xy^2}$ ta được:", r"\frac{2x}{3y}"),
            (r"Kết quả của phép cộng $\dfrac{2x + 1}{x - 3} + \dfrac{x - 10}{x - 3}$ là:", "3"),
            (r"Kết quả của phép trừ $\dfrac{5x}{x + 2} - \dfrac{3x - 4}{x + 2}$ là:", "2"),
            (r"Giá trị của phân thức $\dfrac{x^2 - 1}{x + 1}$ tại $x = 5$ là:", "4"),
            (r"$\triangle ABC$ ($MN \parallel BC$): $AM=4, MB=6, AN=6$. Tính $NC$:", "9"),
            (r"$\triangle ABC$ ($DE \parallel BC$): $AD=3, AB=9, BC=15$. Tính $DE$:", "5"),
            (r"Đường trung bình $MN$ của $\triangle ABC$ dài $6{,}5\text{ cm}$. Cạnh $BC$:", r"13\text{ cm}"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=6, AC=9, DB=4$. Tính $DC$:", "6"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=8, AC=12, BC=10$. Tính $DB$:", "4"),
        ],
        "c11_title": r"Thực hiện phép tính và rút gọn các biểu thức sau (với ĐKXĐ):",
        "c11": [
            (r"$\dfrac{3x + 2}{x + 1} + \dfrac{x + 2}{x + 1}$", r"$4$"),
            (r"$\dfrac{x^2}{x - 2} - \dfrac{4}{x - 2}$", r"$x + 2$"),
            (r"$\dfrac{x^2 - 9}{2x} \cdot \dfrac{4x^2}{x + 3}$", r"$2x(x - 3)$"),
            (r"$\dfrac{x^2 - 4x + 4}{x + 5} : \dfrac{x - 2}{2x + 10}$", r"$2(x - 2)$"),
            (r"$\left(\dfrac{1}{x - 1} + \dfrac{1}{x + 1}\right) \cdot \dfrac{x^2 - 1}{2x}$", r"$1$"),
            (r"$\left(\dfrac{x}{x - 2} - \dfrac{2}{x + 2}\right) : \dfrac{x^2 + 4}{x^2 - 4}$", r"$1$"),
        ],
        "c12_title": r"Rút gọn, tính giá trị biểu thức (ý a--b) và tìm $x$ (ý c--d):",
        "c12": [
            (r"Rút gọn rồi tính $A = \dfrac{x^2 - 4}{x^2 - 4x + 4}$ tại $x = 4$", r"$A = \frac{x+2}{x-2} \Rightarrow A(4) = 3$"),
            (r"Rút gọn $B = \dfrac{x}{x - 3} + \dfrac{3}{3 - x}$", r"$B = 1$"),
            (r"Tìm $x$ biết $(x - 3)(2x + 5) = 0$", r"$x \in \{3; -\frac{5}{2}\}$"),
            (r"Tìm $x$ biết $\dfrac{x^2 - 9}{x - 3} = 0$ (ĐKXĐ: $x \ne 3$)", r"$x = -3$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ có $AB = 6\text{ cm}, AC = 12\text{ cm}, BC = 15\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ $DE \parallel AB$ ($E \in AC$).",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB, DC$ và $DE$.",
        "c13_b": r"Chứng minh $\triangle ADE$ cân tại $E$ và $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{DE}$.",
        "c13_ans": r"a) $\frac{DB}{DC}=\frac{6}{12}=\frac{1}{2}, DB+DC=15 \Rightarrow DB=5\text{ cm}, DC=10\text{ cm}$; $\frac{DE}{AB}=\frac{DC}{BC}=\frac{10}{15} \Rightarrow DE=4\text{ cm}$. b) $\widehat{EDA}=\widehat{DAB}=\widehat{DAE} \Rightarrow EA=ED$; $\frac{DE}{AB}=\frac{CE}{CA}=1-\frac{AE}{AC}=1-\frac{DE}{AC} \Rightarrow \frac{1}{AB}+\frac{1}{AC}=\frac{1}{DE}$.",
        "c14_stem": r"Cho $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Chứng minh $a^3 + b^3 + c^3 = 3abc$ và tính giá trị biểu thức $Q = \dfrac{a^2}{bc} + \dfrac{b^2}{ca} + \dfrac{c^2}{ab}$.",
        "c14_ans": r"$a^3+b^3+c^3-3abc=(a+b+c)(a^2+b^2+c^2-ab-bc-ca)=0 \Rightarrow a^3+b^3+c^3=3abc \Rightarrow Q = \frac{a^3+b^3+c^3}{abc} = 3$.",
    },
    {
        "code": "102",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{2x}{x^2 - 16}$ là:", r"x \ne \pm 4"),
            (r"Rút gọn phân thức $\dfrac{8x^2y}{12xy^2}$ ta được:", r"\frac{2x}{3y}"),
            (r"Kết quả của phép cộng $\dfrac{3x + 2}{x - 2} + \dfrac{x - 10}{x - 2}$ là:", "4"),
            (r"Kết quả của phép trừ $\dfrac{4x}{x + 3} - \dfrac{2x - 6}{x + 3}$ là:", "2"),
            (r"Giá trị của phân thức $\dfrac{x^2 - 4}{x + 2}$ tại $x = 7$ là:", "5"),
            (r"$\triangle ABC$ ($MN \parallel BC$): $AM=3, MB=6, AN=5$. Tính $NC$:", "10"),
            (r"$\triangle ABC$ ($DE \parallel BC$): $AD=4, AB=12, BC=18$. Tính $DE$:", "6"),
            (r"Đường trung bình $MN$ của $\triangle ABC$ dài $7{,}5\text{ cm}$. Cạnh $BC$:", r"15\text{ cm}"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=8, AC=12, DB=6$. Tính $DC$:", "9"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=6, AC=9, BC=10$. Tính $DB$:", "4"),
        ],
        "c11_title": r"Thực hiện phép tính và rút gọn các biểu thức sau (với ĐKXĐ):",
        "c11": [
            (r"$\dfrac{2x + 3}{x + 2} + \dfrac{x + 3}{x + 2}$", r"$3$"),
            (r"$\dfrac{x^2}{x - 3} - \dfrac{9}{x - 3}$", r"$x + 3$"),
            (r"$\dfrac{x^2 - 16}{3x} \cdot \dfrac{6x^2}{x + 4}$", r"$2x(x - 4)$"),
            (r"$\dfrac{x^2 - 6x + 9}{x + 4} : \dfrac{x - 3}{3x + 12}$", r"$3(x - 3)$"),
            (r"$\left(\dfrac{1}{x - 2} + \dfrac{1}{x + 2}\right) \cdot \dfrac{x^2 - 4}{2x}$", r"$1$"),
            (r"$\left(\dfrac{x}{x - 3} - \dfrac{3}{x + 3}\right) : \dfrac{x^2 + 9}{x^2 - 9}$", r"$1$"),
        ],
        "c12_title": r"Rút gọn, tính giá trị biểu thức (ý a--b) và tìm $x$ (ý c--d):",
        "c12": [
            (r"Rút gọn rồi tính $A = \dfrac{x^2 - 9}{x^2 - 6x + 9}$ tại $x = 6$", r"$A = \frac{x+3}{x-3} \Rightarrow A(6) = 3$"),
            (r"Rút gọn $B = \dfrac{x}{x - 4} + \dfrac{4}{4 - x}$", r"$B = 1$"),
            (r"Tìm $x$ biết $(x + 4)(3x - 2) = 0$", r"$x \in \{-4; \frac{2}{3}\}$"),
            (r"Tìm $x$ biết $\dfrac{x^2 - 16}{x - 4} = 0$ (ĐKXĐ: $x \ne 4$)", r"$x = -4$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ có $AB = 10\text{ cm}, AC = 15\text{ cm}, BC = 20\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ $DE \parallel AB$ ($E \in AC$).",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB, DC$ và $DE$.",
        "c13_b": r"Chứng minh $\triangle ADE$ cân tại $E$ và $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{DE}$.",
        "c13_ans": r"a) $\frac{DB}{DC}=\frac{10}{15}=\frac{2}{3}, DB+DC=20 \Rightarrow DB=8\text{ cm}, DC=12\text{ cm}$; $\frac{DE}{10}=\frac{12}{20} \Rightarrow DE=6\text{ cm}$. b) $\triangle ADE$ cân tại $E$; $\frac{1}{AB}+\frac{1}{AC}=\frac{1}{DE}$.",
        "c14_stem": r"Cho $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Chứng minh $a^3 + b^3 + c^3 = 3abc$ và tính giá trị biểu thức $Q = \dfrac{2a^2}{bc} + \dfrac{2b^2}{ca} + \dfrac{2c^2}{ab}$.",
        "c14_ans": r"$a^3+b^3+c^3=3abc \Rightarrow Q = \frac{2(a^3+b^3+c^3)}{abc} = 6$.",
    },
    {
        "code": "103",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{5x}{x^2 - 25}$ là:", r"x \ne \pm 5"),
            (r"Rút gọn phân thức $\dfrac{10x^2y}{15xy^2}$ ta được:", r"\frac{2x}{3y}"),
            (r"Kết quả của phép cộng $\dfrac{4x + 1}{x - 1} + \dfrac{x - 6}{x - 1}$ là:", "5"),
            (r"Kết quả của phép trừ $\dfrac{5x}{x + 4} - \dfrac{2x - 12}{x + 4}$ là:", "3"),
            (r"Giá trị của phân thức $\dfrac{x^2 - 9}{x + 3}$ tại $x = 8$ là:", "5"),
            (r"$\triangle ABC$ ($MN \parallel BC$): $AM=5, MB=10, AN=4$. Tính $NC$:", "8"),
            (r"$\triangle ABC$ ($DE \parallel BC$): $AD=5, AB=15, BC=21$. Tính $DE$:", "7"),
            (r"Đường trung bình $MN$ của $\triangle ABC$ dài $8{,}5\text{ cm}$. Cạnh $BC$:", r"17\text{ cm}"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=9, AC=12, DB=6$. Tính $DC$:", "8"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=10, AC=15, BC=15$. Tính $DB$:", "6"),
        ],
        "c11_title": r"Thực hiện phép tính và rút gọn các biểu thức sau (với ĐKXĐ):",
        "c11": [
            (r"$\dfrac{4x + 5}{x + 3} + \dfrac{x + 10}{x + 3}$", r"$5$"),
            (r"$\dfrac{x^2}{x - 4} - \dfrac{16}{x - 4}$", r"$x + 4$"),
            (r"$\dfrac{x^2 - 25}{4x} \cdot \dfrac{8x^2}{x + 5}$", r"$2x(x - 5)$"),
            (r"$\dfrac{x^2 - 2x + 1}{x + 3} : \dfrac{x - 1}{4x + 12}$", r"$4(x - 1)$"),
            (r"$\left(\dfrac{1}{x - 3} + \dfrac{1}{x + 3}\right) \cdot \dfrac{x^2 - 9}{2x}$", r"$1$"),
            (r"$\left(\dfrac{x}{x - 1} - \dfrac{1}{x + 1}\right) : \dfrac{x^2 + 1}{x^2 - 1}$", r"$1$"),
        ],
        "c12_title": r"Rút gọn, tính giá trị biểu thức (ý a--b) và tìm $x$ (ý c--d):",
        "c12": [
            (r"Rút gọn rồi tính $A = \dfrac{x^2 - 16}{x^2 - 8x + 16}$ tại $x = 6$", r"$A = \frac{x+4}{x-4} \Rightarrow A(6) = 5$"),
            (r"Rút gọn $B = \dfrac{x}{x - 5} + \dfrac{5}{5 - x}$", r"$B = 1$"),
            (r"Tìm $x$ biết $(x - 5)(2x - 7) = 0$", r"$x \in \{5; \frac{7}{2}\}$"),
            (r"Tìm $x$ biết $\dfrac{x^2 - 25}{x - 5} = 0$ (ĐKXĐ: $x \ne 5$)", r"$x = -5$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ có $AB = 9\text{ cm}, AC = 18\text{ cm}, BC = 21\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ $DE \parallel AB$ ($E \in AC$).",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB, DC$ và $DE$.",
        "c13_b": r"Chứng minh $\triangle ADE$ cân tại $E$ và $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{DE}$.",
        "c13_ans": r"a) $\frac{DB}{DC}=\frac{9}{18}=\frac{1}{2}, DB+DC=21 \Rightarrow DB=7\text{ cm}, DC=14\text{ cm}$; $\frac{DE}{9}=\frac{14}{21} \Rightarrow DE=6\text{ cm}$. b) $\triangle ADE$ cân tại $E$; $\frac{1}{AB}+\frac{1}{AC}=\frac{1}{DE}$.",
        "c14_stem": r"Cho $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Chứng minh $a^3 + b^3 + c^3 = 3abc$ và tính giá trị biểu thức $Q = \dfrac{3a^2}{bc} + \dfrac{3b^2}{ca} + \dfrac{3c^2}{ab}$.",
        "c14_ans": r"$a^3+b^3+c^3=3abc \Rightarrow Q = \frac{3(a^3+b^3+c^3)}{abc} = 9$.",
    },
    {
        "code": "104",
        "short": [
            (r"Điều kiện xác định của phân thức $\dfrac{4x}{x^2 - 4}$ là:", r"x \ne \pm 2"),
            (r"Rút gọn phân thức $\dfrac{12x^2y}{18xy^2}$ ta được:", r"\frac{2x}{3y}"),
            (r"Kết quả của phép cộng $\dfrac{2x - 1}{x - 4} + \dfrac{x - 11}{x - 4}$ là:", "3"),
            (r"Kết quả của phép trừ $\dfrac{6x}{x + 1} - \dfrac{3x - 3}{x + 1}$ là:", "3"),
            (r"Giá trị của phân thức $\dfrac{x^2 - 16}{x + 4}$ tại $x = 10$ là:", "6"),
            (r"$\triangle ABC$ ($MN \parallel BC$): $AM=6, MB=9, AN=4$. Tính $NC$:", "6"),
            (r"$\triangle ABC$ ($DE \parallel BC$): $AD=6, AB=18, BC=24$. Tính $DE$:", "8"),
            (r"Đường trung bình $MN$ của $\triangle ABC$ dài $9{,}5\text{ cm}$. Cạnh $BC$:", r"19\text{ cm}"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=10, AC=15, DB=8$. Tính $DC$:", "12"),
            (r"$\triangle ABC$, phân giác $AD$: $AB=12, AC=18, BC=20$. Tính $DB$:", "8"),
        ],
        "c11_title": r"Thực hiện phép tính và rút gọn các biểu thức sau (với ĐKXĐ):",
        "c11": [
            (r"$\dfrac{3x + 4}{x + 2} + \dfrac{x + 4}{x + 2}$", r"$4$"),
            (r"$\dfrac{x^2}{x - 5} - \dfrac{25}{x - 5}$", r"$x + 5$"),
            (r"$\dfrac{x^2 - 4}{5x} \cdot \dfrac{10x^2}{x + 2}$", r"$2x(x - 2)$"),
            (r"$\dfrac{x^2 - 8x + 16}{x + 2} : \dfrac{x - 4}{5x + 10}$", r"$5(x - 4)$"),
            (r"$\left(\dfrac{1}{x - 4} + \dfrac{1}{x + 4}\right) \cdot \dfrac{x^2 - 16}{2x}$", r"$1$"),
            (r"$\left(\dfrac{x}{x - 4} - \dfrac{4}{x + 4}\right) : \dfrac{x^2 + 16}{x^2 - 16}$", r"$1$"),
        ],
        "c12_title": r"Rút gọn, tính giá trị biểu thức (ý a--b) và tìm $x$ (ý c--d):",
        "c12": [
            (r"Rút gọn rồi tính $A = \dfrac{x^2 - 25}{x^2 - 10x + 25}$ tại $x = 7$", r"$A = \frac{x+5}{x-5} \Rightarrow A(7) = 6$"),
            (r"Rút gọn $B = \dfrac{x}{x - 6} + \dfrac{6}{6 - x}$", r"$B = 1$"),
            (r"Tìm $x$ biết $(x + 6)(4x - 3) = 0$", r"$x \in \{-6; \frac{3}{4}\}$"),
            (r"Tìm $x$ biết $\dfrac{x^2 - 36}{x - 6} = 0$ (ĐKXĐ: $x \ne 6$)", r"$x = -6$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ có $AB = 12\text{ cm}, AC = 24\text{ cm}, BC = 27\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ $DE \parallel AB$ ($E \in AC$).",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB, DC$ và $DE$.",
        "c13_b": r"Chứng minh $\triangle ADE$ cân tại $E$ và $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{DE}$.",
        "c13_ans": r"a) $\frac{DB}{DC}=\frac{12}{24}=\frac{1}{2}, DB+DC=27 \Rightarrow DB=9\text{ cm}, DC=18\text{ cm}$; $\frac{DE}{12}=\frac{18}{27} \Rightarrow DE=8\text{ cm}$. b) $\triangle ADE$ cân tại $E$; $\frac{1}{AB}+\frac{1}{AC}=\frac{1}{DE}$.",
        "c14_stem": r"Cho $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Chứng minh $a^3 + b^3 + c^3 = 3abc$ và tính giá trị biểu thức $Q = \dfrac{4a^2}{bc} + \dfrac{4b^2}{ca} + \dfrac{4c^2}{ab}$.",
        "c14_ans": r"$a^3+b^3+c^3=3abc \Rightarrow Q = \frac{4(a^3+b^3+c^3)}{abc} = 12$.",
    },
]

def write_answer_md(buoi_num, codes_data, out_path):
    lines = [f"# ĐÁP ÁN & THANG ĐIỂM — TOÁN 8 - TUẦN 15 - BUỔI {buoi_num}\n\n"]
    lines.append("## I. BẢNG ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 điểm — mỗi câu 0,25đ)\n\n")
    lines.append("| Câu | Mã 101 | Mã 102 | Mã 103 | Mã 104 |\n| :---: | :---: | :---: | :---: | :---: |\n")
    for i in range(10):
        row = [f"**{i+1}**"] + [f"${d['short'][i][1]}$" if any(c in d['short'][i][1] for c in "\\^_xy()") else d['short'][i][1] for d in codes_data]
        lines.append("| " + " | ".join(row) + " |\n")
    lines.append("\n## II. ĐÁP ÁN TỰ LUẬN & BAREM CHI TIẾT (7,5 điểm)\n")
    for d in codes_data:
        lines.append(f"\n### Mã đề {d['code']}\n")
        lines.append("- **Câu 11 (3,0đ — mỗi ý 0,5đ):** " + "; ".join([f"{chr(97+i)}) {x[1]}" for i, x in enumerate(d["c11"])]) + ".\n")
        lines.append("- **Câu 12 (2,0đ — mỗi ý 0,5đ):** " + "; ".join([f"{chr(97+i)}) {x[1]}" for i, x in enumerate(d["c12"])]) + ".\n")
        lines.append(f"- **Câu 13 (2,0đ — mỗi ý a, b: 1,0đ, chia nhỏ 0,25đ):** {d['c13_ans']}\n")
        lines.append(f"- **Câu 14 (0,5đ — 0,25đ biến đổi + 0,25đ kết luận & dấu bằng):** {d['c14_ans']}\n")
    open(out_path, "w", encoding="utf-8").write("".join(lines))

def compile_session(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    os.makedirs(sub, exist_ok=True)
    shutil.copy2(EX_TEST_SRC, os.path.join(sub, "ex_test.sty"))
    tex_name = f"Phieu_Kiem_Tra_Tuan_15_Buoi_0{buoi_num}.tex"
    tex_path = os.path.join(sub, tex_name)
    pdf_path = tex_path[:-4] + ".pdf"
    for dk11, dk11_last, dk12b, dk13, dk14 in [
        (6, 7, 6, 10, 7), (6, 6, 6, 10, 7), (6, 5, 6, 10, 7),
        (5, 6, 6, 10, 7), (5, 5, 6, 10, 7), (5, 5, 5, 10, 7),
        (5, 5, 5, 9, 7), (5, 5, 5, 9, 6), (5, 4, 5, 9, 6),
    ]:
        tex = build_tex(buoi_num, codes_data, dk11=dk11, dk11_last=dk11_last, dk12a=5, dk12b=dk12b, dk13=dk13, dk14=dk14)
        open(tex_path, "w", encoding="utf-8").write(tex)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext in (".aux", ".log"):
            p = tex_path[:-4] + ext
            if os.path.exists(p): os.remove(p)
        doc = pymupdf.open(pdf_path)
        n = len(doc)
        doc.close()
        print(f"LOP8 Buoi {buoi_num} (11={dk11}/{dk11_last},12b={dk12b},13={dk13},14={dk14}) => {n} pages")
        if n == 8:
            break
    assert n == 8, f"Expected 8 pages, got {n}"
    write_answer_md(buoi_num, codes_data, os.path.join(sub, "DAP_AN_VA_THANG_DIEM.md"))

if __name__ == "__main__":
    # Verify SymPy algebraic identities for Buoi 2 c11f: (x/(x-k) - k/(x+k)) / ((x^2+k^2)/(x^2-k^2)) == 1
    x = sp.Symbol("x")
    for k in (1, 2, 3, 4):
        expr = sp.simplify((x/(x-k) - k/(x+k)) / ((x**2 + k**2)/(x**2 - k**2)))
        assert expr == 1, f"Failed for k={k}: {expr}"
        expr2 = sp.simplify((1/(x-k) + 1/(x+k)) * (x**2 - k**2)/(2*x))
        assert expr2 == 1, f"Failed expr2 k={k}: {expr2}"
    print("ALL LOP8 SYMPY CHECKS PASSED 100%!")
    compile_session(1, BUOI_1)
    compile_session(2, BUOI_2)
