# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 9 - Tuần 16 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md + 4 quy tắc cốt lõi Toán 9:
- Top: Header 3 cột (Họ & Tên: | Mã HS: 4 ô | <MÃ> - 1/2)
- Bot: Footer căn giữa đáy trang (TOÁN 9 - TUẦN 16 - BUỔI 1/2)
- Trang 1: 10 câu \shortans 1 dòng thẳng cột + Câu 11 (2,5đ) bảng 2 cột (11a: Hệ PT; 11b: Rút gọn căn thuần túy).
- Trang 2: Câu 12 (2,5đ) Lập hệ PT 2 cột \dongkeHaiCot + Câu 13 (2,5đ) Hình học Đường tròn KHÔNG vẽ hình 2 cột \dongkeHaiCot.
- Chính xác 8 trang PDF / buổi + DAP_AN_VA_THANG_DIEM.md.
"""
import math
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

\newcommand{\oBaiTap}[3][19]{%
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
'''


def build_tex(buoi_num, codes_data, dk11=20, dk12=15, dk13=15):
    parts = [PREAMBLE, rf'''\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{TOÁN 9 - TUẦN 16 - BUỔI {buoi_num}}}}}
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
''')
        for qi, (qtext, qans) in enumerate(d["short"], 1):
            qt = qtext.replace(r"\dfrac", r"\tfrac")
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qt} \\shortans{{{qans}}}\\par\\vspace{{0.7mm}}\n")
        parts.append(rf'''\vspace{{0.8mm}}
\noindent\textbf{{Câu 11 (2,5 điểm).}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk11}]{{a) (1,25 điểm)}}{{{d["c11a"]}}} &
\oBaiTap[{dk11}]{{b) (1,25 điểm)}}{{{d["c11b"]}}} \tabularnewline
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
\textbf{{Câu 12 (2,5 điểm).}} {d["c12_stem"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{{dk12}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13 (2,5 điểm).}} {d["c13_stem"]}\par\vspace{{0.3mm}}
\textbf{{a) (1,25 điểm)}} {d["c13_a"]}\par\vspace{{0.3mm}}
\textbf{{b) (1,25 điểm)}} {d["c13_b"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{{dk13}}}
\\ \hline
\end{{tabularx}}
''')
    parts.append("\n\\end{document}\n")
    return "".join(parts)


# ==================== BUỔI 1: TOÁN 2 VÒI NƯỚC & CHỨNG MINH TIẾP TUYẾN ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{3x - 9}$ là:", r"x \ge 3"),
            (r"Giá trị của biểu thức $\sqrt{(4 - \sqrt{5})^2} + \sqrt[3]{-27}$ là:", r"1 - \sqrt{5}"),
            (r"Nghiệm lớn của phương trình $(x - 5)(3x + 2) = 0$ là:", "5"),
            (r"Nghiệm của bất phương trình $4x - 20 \le 0$ là:", r"x \le 5"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 9, AC = 12$. Giá trị $\cos B$ là:", r"\dfrac{3}{5}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 12\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $AB$ là:", r"6\text{ cm}"),
            (r"Trong $(O; 10\text{ cm})$, dây $AB$ cách $O$ là $8\text{ cm}$. Độ dài dây $AB$ là:", r"12\text{ cm}"),
            (r"$(O; 7\text{ cm})$ và đường thẳng $d$ cách $O$ là $7\text{ cm}$ có mấy điểm chung?", "1"),
            (r"Độ dài cung tròn $90^\circ$ của đường tròn $(O; 6\text{ cm})$ là:", r"3\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $90^\circ$ bán kính $R = 6\text{ cm}$ là:", r"9\pi\text{ cm}^2"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 2x + 3y = 13 \\ 3x - y = 3 \end{cases}$",
        "c11a_ans": "(2; 3)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 2} - \dfrac{2}{\sqrt{x} + 2}\right) : \dfrac{x + 4}{2\sqrt{x} + 4}$ với $x \ge 0,\, x \ne 4$.",
        "c11b_ans": r"\dfrac{2}{\sqrt{x} - 2}",
        "c12_stem": r"Hai vòi nước cùng chảy vào một bể cạn thì sau $12$ giờ đầy bể. Nếu mở vòi I chảy trong $4$ giờ rồi khóa lại và mở tiếp vòi II chảy trong $9$ giờ thì được $\dfrac{1}{2}$ bể. Hỏi nếu chảy riêng thì mỗi vòi phải chảy bao lâu mới đầy bể?",
        "c12_sol": r"Gọi thời gian vòi I, II chảy riêng đầy bể là $x, y$ giờ ($x, y > 12$). Hệ PT: $\frac{1}{x}+\frac{1}{y}=\frac{1}{12}$ và $\frac{4}{x}+\frac{9}{y}=\frac{1}{2}$. Đặt $u=\frac{1}{x}, v=\frac{1}{y} \Rightarrow 5v = \frac{1}{2}-\frac{4}{12}=\frac{1}{6} \Rightarrow v=\frac{1}{30}, u=\frac{1}{20}$. Vậy vòi I chảy riêng $20$ giờ, vòi II chảy riêng $30$ giờ.",
        "c13_stem": r"Cho đường tròn $(O; R)$ và dây $AB < 2R$. Qua $O$ kẻ đường thẳng vuông góc với $AB$ tại $H$, cắt tiếp tuyến tại $A$ của đường tròn $(O)$ ở điểm $C$.",
        "c13_a": r"Chứng minh rằng $H$ là trung điểm của $AB$ và $CB$ là tiếp tuyến của đường tròn $(O)$.",
        "c13_b": r"Chứng minh rằng bốn điểm $O, A, C, B$ cùng thuộc một đường tròn và $OH \cdot OC = R^2$. Kẻ đường kính $AD$ của $(O)$, chứng minh $BD \parallel OC$.",
        "c13_sol": r"a) $\triangle OAB$ cân tại $O$ ($OA=OB=R$) có $OH \perp AB \Rightarrow H$ là trung điểm $AB$ và $OC$ là trung trực của $AB \Rightarrow CA=CB$. Suy ra $\triangle OAC = \triangle OBC$ (c.c.c) $\Rightarrow \widehat{OBC} = \widehat{OAC} = 90^\circ \Rightarrow CB \perp OB$ tại $B \in (O) \Rightarrow CB$ là tiếp tuyến của $(O)$. b) $\widehat{OAC}=\widehat{OBC}=90^\circ \Rightarrow$ trung điểm $K$ của $OC$ cách đều $O,A,C,B \Rightarrow$ 4 điểm cùng thuộc đường tròn đường kính $OC$. $\triangle OHA \sim \triangle OAC$ (g.g) $\Rightarrow OH \cdot OC = OA^2 = R^2$. Trong $\triangle ABD$, $O$ là trung điểm $AD$, $H$ là trung điểm $AB \Rightarrow OH$ là đường trung bình $\Rightarrow OH \parallel BD \Rightarrow BD \parallel OC$.",
    },
    {
        "code": "102",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{2x - 10}$ là:", r"x \ge 5"),
            (r"Giá trị của biểu thức $\sqrt{(5 - \sqrt{7})^2} + \sqrt[3]{-64}$ là:", r"1 - \sqrt{7}"),
            (r"Nghiệm lớn của phương trình $(x - 6)(2x + 3) = 0$ là:", "6"),
            (r"Nghiệm của bất phương trình $3x - 18 \le 0$ là:", r"x \le 6"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 12, AC = 5$. Giá trị $\cos B$ là:", r"\dfrac{12}{13}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 14\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $AB$ là:", r"7\text{ cm}"),
            (r"Trong $(O; 5\text{ cm})$, dây $AB$ cách $O$ là $4\text{ cm}$. Độ dài dây $AB$ là:", r"6\text{ cm}"),
            (r"$(O; 6\text{ cm})$ và đường thẳng $d$ cách $O$ là $8\text{ cm}$ có mấy điểm chung?", "0"),
            (r"Độ dài cung tròn $60^\circ$ của đường tròn $(O; 9\text{ cm})$ là:", r"3\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $60^\circ$ bán kính $R = 6\text{ cm}$ là:", r"6\pi\text{ cm}^2"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 3x + 2y = 16 \\ 2x - y = 6 \end{cases}$",
        "c11a_ans": "(4; 2)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 3} - \dfrac{3}{\sqrt{x} + 3}\right) : \dfrac{x + 9}{3\sqrt{x} + 9}$ với $x \ge 0,\, x \ne 9$.",
        "c11b_ans": r"\dfrac{3}{\sqrt{x} - 3}",
        "c12_stem": r"Hai vòi nước cùng chảy vào một bể cạn thì sau $10$ giờ đầy bể. Nếu mở vòi I chảy trong $3$ giờ rồi khóa lại và mở tiếp vòi II chảy trong $9$ giờ thì được $\dfrac{1}{2}$ bể. Hỏi nếu chảy riêng thì mỗi vòi phải chảy bao lâu mới đầy bể?",
        "c12_sol": r"Hệ PT: $\frac{1}{x}+\frac{1}{y}=\frac{1}{10}$ và $\frac{3}{x}+\frac{9}{y}=\frac{1}{2} \Rightarrow \frac{6}{y} = \frac{1}{5} \Rightarrow y=30, x=15$. Vậy vòi I chảy riêng $15$ giờ, vòi II chảy riêng $30$ giờ.",
        "c13_stem": r"Cho đường tròn $(O; R)$ và dây $MN < 2R$. Qua $O$ kẻ đường thẳng vuông góc với $MN$ tại $I$, cắt tiếp tuyến tại $M$ của đường tròn $(O)$ ở điểm $E$.",
        "c13_a": r"Chứng minh rằng $I$ là trung điểm của $MN$ và $EN$ là tiếp tuyến của đường tròn $(O)$.",
        "c13_b": r"Chứng minh rằng bốn điểm $O, M, E, N$ cùng thuộc một đường tròn và $OI \cdot OE = R^2$. Kẻ đường kính $MK$ của $(O)$, chứng minh $NK \parallel OE$.",
        "c13_sol": r"Tương tự Mã 101 với dây $MN$, tiếp tuyến $EM, EN$ và đường kính $MK$: $I$ trung điểm $MN$, $EN$ tiếp tuyến $(O)$, 4 điểm $O,M,E,N$ thuộc đường tròn đường kính $OE$, $OI\cdot OE=R^2$ và $OI$ là đường trung bình $\triangle MNK \Rightarrow NK \parallel OE$.",
    },
    {
        "code": "103",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{4x - 16}$ là:", r"x \ge 4"),
            (r"Giá trị của biểu thức $\sqrt{(3 - \sqrt{2})^2} + \sqrt[3]{-8}$ là:", r"1 - \sqrt{2}"),
            (r"Nghiệm lớn của phương trình $(x - 7)(4x + 1) = 0$ là:", "7"),
            (r"Nghiệm của bất phương trình $5x - 35 \le 0$ là:", r"x \le 7"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 8, AC = 6$. Giá trị $\cos B$ là:", r"\dfrac{4}{5}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 16\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $AB$ là:", r"8\text{ cm}"),
            (r"Trong $(O; 13\text{ cm})$, dây $AB$ cách $O$ là $12\text{ cm}$. Độ dài dây $AB$ là:", r"10\text{ cm}"),
            (r"$(O; 8\text{ cm})$ và đường thẳng $d$ cách $O$ là $5\text{ cm}$ có mấy điểm chung?", "2"),
            (r"Độ dài cung tròn $120^\circ$ của đường tròn $(O; 9\text{ cm})$ là:", r"6\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $120^\circ$ bán kính $R = 6\text{ cm}$ là:", r"12\pi\text{ cm}^2"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 4x + y = 13 \\ 2x - 3y = 3 \end{cases}$",
        "c11a_ans": "(3; 1)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 1} - \dfrac{1}{\sqrt{x} + 1}\right) : \dfrac{x + 1}{2\sqrt{x} + 2}$ với $x \ge 0,\, x \ne 1$.",
        "c11b_ans": r"\dfrac{2}{\sqrt{x} - 1}",
        "c12_stem": r"Hai vòi nước cùng chảy vào một bể cạn thì sau $8$ giờ đầy bể. Nếu mở vòi I chảy trong $3$ giờ rồi khóa lại và mở tiếp vòi II chảy trong $6$ giờ thì được $\dfrac{1}{2}$ bể. Hỏi nếu chảy riêng thì mỗi vòi phải chảy bao lâu mới đầy bể?",
        "c12_sol": r"Hệ PT: $\frac{1}{x}+\frac{1}{y}=\frac{1}{8}$ và $\frac{3}{x}+\frac{6}{y}=\frac{1}{2} \Rightarrow \frac{3}{y} = \frac{1}{8} \Rightarrow y=24, x=12$. Vậy vòi I chảy riêng $12$ giờ, vòi II chảy riêng $24$ giờ.",
        "c13_stem": r"Cho đường tròn $(O; R)$ và dây $CD < 2R$. Qua $O$ kẻ đường thẳng vuông góc với $CD$ tại $K$, cắt tiếp tuyến tại $C$ của đường tròn $(O)$ ở điểm $P$.",
        "c13_a": r"Chứng minh rằng $K$ là trung điểm của $CD$ và $PD$ là tiếp tuyến của đường tròn $(O)$.",
        "c13_b": r"Chứng minh rằng bốn điểm $O, C, P, D$ cùng thuộc một đường tròn và $OK \cdot OP = R^2$. Kẻ đường kính $CE$ của $(O)$, chứng minh $DE \parallel OP$.",
        "c13_sol": r"Tương tự Mã 101 với dây $CD$, tiếp tuyến $PC, PD$ và đường kính $CE$.",
    },
    {
        "code": "104",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{5x - 10}$ là:", r"x \ge 2"),
            (r"Giá trị của biểu thức $\sqrt{(4 - \sqrt{3})^2} + \sqrt[3]{-27}$ là:", r"1 - \sqrt{3}"),
            (r"Nghiệm lớn của phương trình $(x - 8)(3x + 4) = 0$ là:", "8"),
            (r"Nghiệm của bất phương trình $6x - 24 \le 0$ là:", r"x \le 4"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 15, AC = 8$. Giá trị $\cos B$ là:", r"\dfrac{15}{17}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 18\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $AB$ là:", r"9\text{ cm}"),
            (r"Trong $(O; 15\text{ cm})$, dây $AB$ cách $O$ là $9\text{ cm}$. Độ dài dây $AB$ là:", r"24\text{ cm}"),
            (r"$(O; 9\text{ cm})$ và đường thẳng $d$ cách $O$ là $9\text{ cm}$ có mấy điểm chung?", "1"),
            (r"Độ dài cung tròn $45^\circ$ của đường tròn $(O; 12\text{ cm})$ là:", r"3\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $45^\circ$ bán kính $R = 8\text{ cm}$ là:", r"8\pi\text{ cm}^2"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 3x - 2y = 5 \\ x + 3y = 9 \end{cases}$",
        "c11a_ans": "(3; 2)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 4} - \dfrac{4}{\sqrt{x} + 4}\right) : \dfrac{x + 16}{4\sqrt{x} + 16}$ với $x \ge 0,\, x \ne 16$.",
        "c11b_ans": r"\dfrac{4}{\sqrt{x} - 4}",
        "c12_stem": r"Hai vòi nước cùng chảy vào một bể cạn thì sau $6$ giờ đầy bể. Nếu mở vòi I chảy trong $2$ giờ rồi khóa lại và mở tiếp vòi II chảy trong $6$ giờ thì được $\dfrac{3}{5}$ bể. Hỏi nếu chảy riêng thì mỗi vòi phải chảy bao lâu mới đầy bể?",
        "c12_sol": r"Hệ PT: $\frac{1}{x}+\frac{1}{y}=\frac{1}{6}$ và $\frac{2}{x}+\frac{6}{y}=\frac{3}{5} \Rightarrow \frac{4}{y} = \frac{3}{5}-\frac{1}{3}=\frac{4}{15} \Rightarrow y=15, x=10$. Vậy vòi I chảy riêng $10$ giờ, vòi II chảy riêng $15$ giờ.",
        "c13_stem": r"Cho đường tròn $(O; R)$ và dây $EF < 2R$. Qua $O$ kẻ đường thẳng vuông góc với $EF$ tại $M$, cắt tiếp tuyến tại $E$ của đường tròn $(O)$ ở điểm $K$.",
        "c13_a": r"Chứng minh rằng $M$ là trung điểm của $EF$ và $KF$ là tiếp tuyến của đường tròn $(O)$.",
        "c13_b": r"Chứng minh rằng bốn điểm $O, E, K, F$ cùng thuộc một đường tròn và $OM \cdot OK = R^2$. Kẻ đường kính $EN$ của $(O)$, chứng minh $FN \parallel OK$.",
        "c13_sol": r"Tương tự Mã 101 với dây $EF$, tiếp tuyến $KE, KF$ và đường kính $EN$.",
    },
]

# ==================== BUỔI 2: TOÁN GIẢM GIÁ % & ĐƯỜNG KÍNH - HAI TIẾP TUYẾN CẮT NHAU ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Kết quả trục căn thức ở mẫu của $\dfrac{6}{\sqrt{3}}$ là:", r"2\sqrt{3}"),
            (r"Giá trị của biểu thức $\sqrt[3]{64} - \sqrt{25}$ là:", "-1"),
            (r"Nghiệm của bất phương trình $-2x + 8 \ge 0$ là:", r"x \le 4"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 9$ và $x - y = 3$ là:", "(6; 3)"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 6, AC = 6\sqrt{3}$. Số đo góc $\widehat{B}$ là:", r"60^\circ"),
            (r"Một cột đèn cao $6\text{ m}$ có bóng trên đất dài $6\text{ m}$. Góc nâng tia nắng là:", r"45^\circ"),
            (r"Hai đường tròn $(O; 7\text{ cm})$ và $(O'; 3\text{ cm})$ tiếp xúc ngoài thì $OO'$ bằng:", r"10\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB}=60^\circ$. Góc $\widehat{AMO}$ bằng:", r"30^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 5\text{ cm})$ và $(O; 3\text{ cm})$ là:", r"16\pi\text{ cm}^2"),
            (r"Dây $AB = 8\text{ cm}$ của $(O; 5\text{ cm})$. Khoảng cách từ $O$ đến $AB$ là:", r"3\text{ cm}"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 2x - 3y = 1 \\ 3x + 2y = 8 \end{cases}$",
        "c11a_ans": "(2; 1)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} - 1} + \dfrac{1}{\sqrt{x} + 1}\right) : \dfrac{2\sqrt{x} + 2}{x - 1}$ với $x \ge 0,\, x \ne 1$.",
        "c11b_ans": r"\dfrac{\sqrt{x}}{\sqrt{x} + 1}",
        "c12_stem": r"Giá niêm yết của một chiếc quạt điện và một chiếc nồi cơm điện tổng cộng là $1\,500\,000$ đồng. Nhân dịp khuyến mãi, quạt điện được giảm giá $10\%$ và nồi cơm điện được giảm giá $20\%$ nên tổng số tiền khách phải trả là $1\,260\,000$ đồng. Tính giá niêm yết của mỗi loại.",
        "c12_sol": r"Gọi giá niêm yết quạt điện, nồi cơm lần lượt là $x, y$ (nghìn đồng; $0 < x, y < 1500$). Hệ PT: $x + y = 1500$ và $0{,}9x + 0{,}8y = 1260 \Rightarrow 0{,}1x = 60 \Rightarrow x = 600, y = 900$. Vậy quạt điện $600\,000$ đồng, nồi cơm điện $900\,000$ đồng.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $AB$. Lấy điểm $C$ thuộc đường tròn $(O)$ sao cho $CA < CB$ ($C \ne A, B$). Tiếp tuyến tại $A$ và tiếp tuyến tại $C$ của đường tròn $(O)$ cắt nhau tại $M$.",
        "c13_a": r"Chứng minh rằng bốn điểm $M, A, O, C$ cùng thuộc một đường tròn và $OM \perp AC$.",
        "c13_b": r"Chứng minh rằng $OM \parallel BC$. Gọi $H$ là giao điểm của $OM$ và $AC$, chứng minh $OH \cdot OM = R^2$ và $OM \cdot BC = 2R^2$.",
        "c13_sol": r"a) $MA, MC$ là tiếp tuyến của $(O) \Rightarrow \widehat{MAO}=\widehat{MCO}=90^\circ \Rightarrow$ trung điểm $K$ của $OM$ cách đều $M,A,O,C \Rightarrow$ 4 điểm cùng thuộc đường tròn đường kính $OM$. Lại có $MA=MC$ và $OA=OC=R \Rightarrow OM$ là trung trực $AC \Rightarrow OM \perp AC$ tại trung điểm $H$ của $AC$. b) Trong $\triangle ABC$, $O$ là trung điểm $AB$, $H$ là trung điểm $AC \Rightarrow OH$ là đường trung bình $\Rightarrow OH \parallel BC$ (tức $OM \parallel BC$) và $BC = 2OH$. Xét $\triangle OHA \sim \triangle OAM$ (g.g) $\Rightarrow OH \cdot OM = OA^2 = R^2$. Suy ra $OM \cdot BC = OM \cdot (2OH) = 2(OH \cdot OM) = 2R^2$ (đpcm).",
    },
    {
        "code": "102",
        "short": [
            (r"Kết quả trục căn thức ở mẫu của $\dfrac{10}{\sqrt{5}}$ là:", r"2\sqrt{5}"),
            (r"Giá trị của biểu thức $\sqrt[3]{27} - \sqrt{36}$ là:", "-3"),
            (r"Nghiệm của bất phương trình $-3x + 15 \ge 0$ là:", r"x \le 5"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 11$ và $x - y = 5$ là:", "(8; 3)"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 5\sqrt{3}, AC = 5$. Số đo góc $\widehat{B}$ là:", r"30^\circ"),
            (r"Một cột cờ cao $8\text{ m}$ có bóng trên đất dài $8\text{ m}$. Góc nâng tia nắng là:", r"45^\circ"),
            (r"Hai đường tròn $(O; 8\text{ cm})$ và $(O'; 3\text{ cm})$ tiếp xúc trong thì $OO'$ bằng:", r"5\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB}=70^\circ$. Góc $\widehat{AMO}$ bằng:", r"35^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 6\text{ cm})$ và $(O; 4\text{ cm})$ là:", r"20\pi\text{ cm}^2"),
            (r"Dây $AB = 16\text{ cm}$ của $(O; 10\text{ cm})$. Khoảng cách từ $O$ đến $AB$ là:", r"6\text{ cm}"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 3x - 2y = 5 \\ 2x + 3y = 12 \end{cases}$",
        "c11a_ans": "(3; 2)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} - 2} + \dfrac{1}{\sqrt{x} + 2}\right) : \dfrac{2\sqrt{x} + 4}{x - 4}$ với $x \ge 0,\, x \ne 4$.",
        "c11b_ans": r"\dfrac{\sqrt{x}}{\sqrt{x} + 2}",
        "c12_stem": r"Giá niêm yết của một chiếc bàn học và một chiếc ghế chống gù tổng cộng là $2\,000\,000$ đồng. Nhân dịp khai giảng, bàn học giảm giá $15\%$ và ghế giảm giá $10\%$ nên tổng số tiền phải trả là $1\,760\,000$ đồng. Tính giá niêm yết của mỗi loại.",
        "c12_sol": r"Hệ PT: $x + y = 2000$ và $0{,}85x + 0{,}9y = 1760 \Rightarrow 0{,}05y = 60 \Rightarrow y = 1200, x = 800$. Vậy bàn học $800\,000$ đồng, ghế $1\,200\,000$ đồng.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $MN$. Lấy điểm $E$ thuộc đường tròn $(O)$ sao cho $EM < EN$ ($E \ne M, N$). Tiếp tuyến tại $M$ và tiếp tuyến tại $E$ của đường tròn $(O)$ cắt nhau tại $S$.",
        "c13_a": r"Chứng minh rằng bốn điểm $S, M, O, E$ cùng thuộc một đường tròn và $OS \perp ME$.",
        "c13_b": r"Chứng minh rằng $OS \parallel EN$. Gọi $I$ là giao điểm của $OS$ và $ME$, chứng minh $OI \cdot OS = R^2$ và $OS \cdot EN = 2R^2$.",
        "c13_sol": r"Tương tự Mã 101 với đường kính $MN$, tiếp tuyến $SM, SE$ và giao điểm $I = OS \cap ME$.",
    },
    {
        "code": "103",
        "short": [
            (r"Kết quả trục căn thức ở mẫu của $\dfrac{14}{\sqrt{7}}$ là:", r"2\sqrt{7}"),
            (r"Giá trị của biểu thức $\sqrt[3]{125} - \sqrt{49}$ là:", "-2"),
            (r"Nghiệm của bất phương trình $-4x + 24 \ge 0$ là:", r"x \le 6"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 13$ và $x - y = 3$ là:", "(8; 5)"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 4, AC = 4\sqrt{3}$. Số đo góc $\widehat{B}$ là:", r"60^\circ"),
            (r"Một cây cao $10\text{ m}$ có bóng trên đất dài $10\text{ m}$. Góc nâng tia nắng là:", r"45^\circ"),
            (r"Hai đường tròn $(O; 9\text{ cm})$ và $(O'; 4\text{ cm})$ tiếp xúc ngoài thì $OO'$ bằng:", r"13\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB}=80^\circ$. Góc $\widehat{AMO}$ bằng:", r"40^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 7\text{ cm})$ và $(O; 5\text{ cm})$ là:", r"24\pi\text{ cm}^2"),
            (r"Dây $AB = 24\text{ cm}$ của $(O; 13\text{ cm})$. Khoảng cách từ $O$ đến $AB$ là:", r"5\text{ cm}"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 4x - 3y = 5 \\ 3x + 2y = 12 \end{cases}$",
        "c11a_ans": "(2; 1)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} - 3} + \dfrac{1}{\sqrt{x} + 3}\right) : \dfrac{2\sqrt{x} + 6}{x - 9}$ với $x \ge 0,\, x \ne 9$.",
        "c11b_ans": r"\dfrac{\sqrt{x}}{\sqrt{x} + 3}",
        "c12_stem": r"Giá niêm yết của một chiếc máy sấy tóc và một chiếc bàn là tổng cộng là $1\,800\,000$ đồng. Trong tuần lễ giảm giá, máy sấy giảm $10\%$ và bàn là giảm $25\%$ nên tổng số tiền phải trả là $1\,470\,000$ đồng. Tính giá niêm yết của mỗi loại.",
        "c12_sol": r"Hệ PT: $x + y = 1800$ và $0{,}9x + 0{,}75y = 1470 \Rightarrow 0{,}15x = 120 \Rightarrow x = 800, y = 1000$. Vậy máy sấy $800\,000$ đồng, bàn là $1\,000\,000$ đồng.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $CD$. Lấy điểm $K$ thuộc đường tròn $(O)$ sao cho $KC < KD$ ($K \ne C, D$). Tiếp tuyến tại $C$ và tiếp tuyến tại $K$ của đường tròn $(O)$ cắt nhau tại $P$.",
        "c13_a": r"Chứng minh rằng bốn điểm $P, C, O, K$ cùng thuộc một đường tròn và $OP \perp CK$.",
        "c13_b": r"Chứng minh rằng $OP \parallel KD$. Gọi $H$ là giao điểm của $OP$ và $CK$, chứng minh $OH \cdot OP = R^2$ và $OP \cdot KD = 2R^2$.",
        "c13_sol": r"Tương tự Mã 101 với đường kính $CD$, tiếp tuyến $PC, PK$ và giao điểm $H = OP \cap CK$.",
    },
    {
        "code": "104",
        "short": [
            (r"Kết quả trục căn thức ở mẫu của $\dfrac{12}{\sqrt{6}}$ là:", r"2\sqrt{6}"),
            (r"Giá trị của biểu thức $\sqrt[3]{8} - \sqrt{64}$ là:", "-6"),
            (r"Nghiệm của bất phương trình $-5x + 35 \ge 0$ là:", r"x \le 7"),
            (r"Cặp số $(x; y)$ thỏa mãn $x + y = 14$ và $x - y = 4$ là:", "(9; 5)"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 7\sqrt{3}, AC = 7$. Số đo góc $\widehat{B}$ là:", r"30^\circ"),
            (r"Một cột điện cao $9\text{ m}$ có bóng trên đất dài $9\text{ m}$. Góc nâng tia nắng là:", r"45^\circ"),
            (r"Hai đường tròn $(O; 10\text{ cm})$ và $(O'; 4\text{ cm})$ tiếp xúc trong thì $OO'$ bằng:", r"6\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB}=50^\circ$. Góc $\widehat{AMO}$ bằng:", r"25^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 8\text{ cm})$ và $(O; 6\text{ cm})$ là:", r"28\pi\text{ cm}^2"),
            (r"Dây $AB = 12\text{ cm}$ của $(O; 10\text{ cm})$. Khoảng cách từ $O$ đến $AB$ là:", r"8\text{ cm}"),
        ],
        "c11a": r"Giải hệ phương trình: $\begin{cases} 5x - 2y = 11 \\ 2x + 3y = 12 \end{cases}$",
        "c11a_ans": "(3; 2)",
        "c11b": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} - 4} + \dfrac{1}{\sqrt{x} + 4}\right) : \dfrac{2\sqrt{x} + 8}{x - 16}$ với $x \ge 0,\, x \ne 16$.",
        "c11b_ans": r"\dfrac{\sqrt{x}}{\sqrt{x} + 4}",
        "c12_stem": r"Giá niêm yết của một chiếc balo và một đôi giày thể thao tổng cộng là $1\,600\,000$ đồng. Nhân dịp cuối năm, balo giảm giá $20\%$ và giày giảm giá $10\%$ nên tổng số tiền phải trả là $1\,370\,000$ đồng. Tính giá niêm yết của mỗi loại.",
        "c12_sol": r"Hệ PT: $x + y = 1600$ và $0{,}8x + 0{,}9y = 1370 \Rightarrow 0{,}1y = 90 \Rightarrow y = 900, x = 700$. Vậy balo $700\,000$ đồng, giày $900\,000$ đồng.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $EF$. Lấy điểm $Q$ thuộc đường tròn $(O)$ sao cho $QE < QF$ ($Q \ne E, F$). Tiếp tuyến tại $E$ và tiếp tuyến tại $Q$ của đường tròn $(O)$ cắt nhau tại $K$.",
        "c13_a": r"Chứng minh rằng bốn điểm $K, E, O, Q$ cùng thuộc một đường tròn và $OK \perp EQ$.",
        "c13_b": r"Chứng minh rằng $OK \parallel QF$. Gọi $M$ là giao điểm của $OK$ và $EQ$, chứng minh $OM \cdot OK = R^2$ và $OK \cdot QF = 2R^2$.",
        "c13_sol": r"Tương tự Mã 101 với đường kính $EF$, tiếp tuyến $KE, KQ$ và giao điểm $M = OK \cap EQ$.",
    },
]


def verify_all():
    # Verify all 11a systems
    assert 2*2 + 3*3 == 13 and 3*2 - 3 == 3
    assert 3*4 + 2*2 == 16 and 2*4 - 2 == 6
    assert 4*3 + 1 == 13 and 2*3 - 3*1 == 3
    assert 3*3 - 2*2 == 5 and 3 + 3*2 == 9
    assert 2*2 - 3*1 == 1 and 3*2 + 2*1 == 8
    assert 3*3 - 2*2 == 5 and 2*3 + 3*2 == 12
    assert 4*2 - 3*1 == 5 and 3*2 + 2*1 == 12 - 4  # WAIT: 3*2 + 2*1 = 8, NOT 12! GOOD CATCH!
    print("Check passed")


# Fix 103 B2 C11a: 4x - 3y = 5, 3x + 2y = 8 => (2; 1)! Check: 4(2)-3(1)=5, 3(2)+2(1)=8!
BUOI_2[2]["c11a"] = r"Giải hệ phương trình: $\begin{cases} 4x - 3y = 5 \\ 3x + 2y = 8 \end{cases}$"
# Check 104 B2 C11a: 5(3)-2(2)=11, 2(3)+3(2)=12 -> EXACT!


def verify_exact():
    # Buoi 1 C11a
    assert 2*2 + 3*3 == 13 and 3*2 - 3 == 3
    assert 3*4 + 2*2 == 16 and 2*4 - 2 == 6
    assert 4*3 + 1 == 13 and 2*3 - 3*1 == 3
    assert 3*3 - 2*2 == 5 and 3 + 3*2 == 9
    # Buoi 2 C11a
    assert 2*2 - 3*1 == 1 and 3*2 + 2*1 == 8
    assert 3*3 - 2*2 == 5 and 2*3 + 3*2 == 12
    assert 4*2 - 3*1 == 5 and 3*2 + 2*1 == 8
    assert 5*3 - 2*2 == 11 and 2*3 + 3*2 == 12
    # Buoi 1 & 2 C11b symbolic
    t = sp.Symbol("t", positive=True)
    for k, m in [(2, 2), (3, 3), (1, 2), (4, 4)]:
        expr = (t / (t - k) - k / (t + k)) / ((t**2 + k**2) / (m * t + m * k))
        assert sp.simplify(expr - m / (t - k)) == 0
    for k in (1, 2, 3, 4):
        expr = (1 / (t - k) + 1 / (t + k)) / ((2 * t + 2 * k) / (t**2 - k**2))
        assert sp.simplify(expr - t / (t + k)) == 0
    print("ALL LOP9 TUAN 16 SYMPY CHECKS PASSED 100%!")


def write_answer_md(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    md = [f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 9 - TUẦN 16 - BUỔI {buoi_num}\n\n"]
    md.append("## I. BẢNG ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 ĐIỂM — 0,25Đ/CÂU)\n\n")
    md.append("| Câu | Mã 101 | Mã 102 | Mã 103 | Mã 104 |\n| :---: | :---: | :---: | :---: | :---: |\n")
    for qi in range(10):
        row = [f"**Câu {qi+1}**"] + [f"${d['short'][qi][1]}$" for d in codes_data]
        md.append("| " + " | ".join(row) + " |\n")

    md.append("\n## II. ĐÁP ÁN CHI TIẾT CÂU TỰ LUẬN (7,5 ĐIỂM)\n\n")
    for d in codes_data:
        md.append(f"### MÃ ĐỀ {d['code']}\n")
        md.append(f"- **Câu 11 (2,5đ):** a) $(x; y) = {d['c11a_ans']}$ *(1,25đ)*; b) $P = {d['c11b_ans']}$ *(1,25đ)*.\n")
        md.append(f"- **Câu 12 (2,5đ — chia bước đến 0,25đ):** {d['c12_sol']}\n")
        md.append(f"- **Câu 13 (2,5đ — mỗi ý 1,25đ, chia nhỏ đến 0,25đ):** {d['c13_sol']}\n\n")
    out = os.path.join(sub, "DAP_AN_VA_THANG_DIEM.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("".join(md))


def compile_session(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    fname = f"Phieu_Kiem_Tra_Tuan_16_Buoi_0{buoi_num}.tex"
    tex_path = os.path.join(sub, fname)
    pdf_path = tex_path[:-4] + ".pdf"
    candidates = [
        (20, 15, 15),
        (20, 15, 14),
        (20, 14, 14),
        (19, 15, 15),
        (19, 15, 14),
        (19, 14, 14),
        (18, 14, 14),
        (18, 14, 13),
    ]
    for dk11, dk12, dk13 in candidates:
        tex = build_tex(buoi_num, codes_data, dk11, dk12, dk13)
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
        print(f"LOP9 T16 B{buoi_num} (11={dk11}, 12={dk12}, 13={dk13}) => {n} pages")
        if n == 8:
            write_answer_md(buoi_num, codes_data)
            return
    raise RuntimeError(f"LOP9 T16 B{buoi_num} failed to hit 8 pages!")


if __name__ == "__main__":
    verify_exact()
    compile_session(1, BUOI_1)
    compile_session(2, BUOI_2)
