# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 7 - Tuần 16 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md:
- Top: Header 3 cột (Họ & Tên: | Mã HS: 4 ô | <MÃ> - 1/2)
- Bot: Footer căn giữa đáy trang (TOÁN 7 - TUẦN 16 - BUỔI 1/2)
- Chính xác 8 trang PDF / buổi (4 mã đề 101-104 x 2 trang A4) + DAP_AN_VA_THANG_DIEM.md
"""
import os
import subprocess
from fractions import Fraction
import pymupdf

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
\fancyfoot[C]{{\small\textbf{{TOÁN 7 - TUẦN 16 - BUỔI {buoi_num}}}}}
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


# ==================== BUỔI 1: TỈ LỆ THỨC, TỈ LỆ NGHỊCH & SỐ THỰC ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Cho $y$ tỉ lệ thuận với $x$ theo hệ số $k = -3$. Khi $x = 4$, giá trị $y$ là:", "-12"),
            (r"Cho $y$ tỉ lệ nghịch với $x$ theo hệ số $a = 24$. Khi $x = -6$, giá trị $y$ là:", "-4"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{15} = \dfrac{-2}{5}$ là:", "-6"),
            (r"Cho $5x = 3y$ và $x + y = 32$. Giá trị của $x$ là:", "12"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{5}$ và $x + y + z = 50$. Giá trị của $z$ là:", "25"),
            (r"Giá trị của biểu thức $\sqrt{49} - |-5|$ là:", "2"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{3} = \dfrac{27}{x}$ là:", "9"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 55^\circ$. Số đo góc $\widehat{A}$ bằng:", r"70^\circ"),
            (r"Cho $a \parallel b$ bị $c$ cắt tạo góc nhọn $65^\circ$. Góc đồng vị là:", r"65^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 35^\circ$. Số đo góc $\widehat{C}$ bằng:", r"55^\circ"),
        ],
        "c11_title": r"Tìm $x$ (ý a, b, c) và thực hiện phép tính hợp lý (ý d, e, f):",
        "c11": [
            (r"$\dfrac{14}{x} = \dfrac{-7}{5}$", "x = -10"),
            (r"$\dfrac{x - 3}{4} = \dfrac{9}{x - 3}$", r"x \in \{9; -3\}"),
            (r"$\dfrac{2x - 1}{3} = \dfrac{x + 4}{2}$", "x = 14"),
            (r"$\dfrac{5}{12} + \left(-\dfrac{3}{8}\right) + \dfrac{7}{12} - \dfrac{5}{8}$", "0"),
            (r"$\dfrac{-4}{9} \cdot \dfrac{5}{11} + \dfrac{-4}{9} \cdot \dfrac{6}{11} + \dfrac{13}{9}$", "1"),
            (r"$3 \cdot \sqrt{0{,}25} - \left|-\dfrac{1}{2}\right| + \left(-\dfrac{1}{2}\right)^2 \cdot 12$", "4"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$5x = 4y$ và $y - x = 6$", "x = 24, y = 30"),
            (r"$\dfrac{x}{3} = \dfrac{y}{5}$ và $2x + y = 33$", "x = 9, y = 15"),
            (r"$\dfrac{x}{2} = \dfrac{y}{3};\; \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 70$", "x = 16, y = 24, z = 30"),
            (r"$3x = 4y = 6z$ và $x + y + z = 27$", "x = 12, y = 9, z = 6"),
        ],
        "c13_stem": r"Ba đội máy cày có năng suất như nhau làm việc trên ba cánh đồng có diện tích bằng nhau. Đội I hoàn thành công việc trong $4$ ngày, đội II trong $6$ ngày và đội III trong $8$ ngày. Biết tổng số máy cày của cả ba đội là $39$ máy.",
        "c13_a": r"Tính số máy cày của mỗi đội.",
        "c13_b": r"Hỏi số máy cày của đội I nhiều hơn đội II bao nhiêu phần trăm số máy của đội II?",
        "c13_sol": r"a) Gọi số máy 3 đội là $x,y,z$ ($x,y,z\in\mathbb{N}^*$). Do tỉ lệ nghịch với thời gian nên $4x = 6y = 8z \Rightarrow \frac{x}{6}=\frac{y}{4}=\frac{z}{3} = \frac{39}{13} = 3 \Rightarrow x=18, y=12, z=9$ máy. b) $\frac{18-12}{12}\cdot 100\% = 50\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a, b, c, d \ne 0$). Chứng minh rằng $\dfrac{a^2 + b^2}{c^2 + d^2} = \dfrac{ab}{cd}$.",
        "c14_sol": r"Đặt $\frac{a}{b}=\frac{c}{d}=k$ ($k \ne 0$) $\Rightarrow a=bk, c=dk$. Khi đó $\text{VT} = \frac{b^2(k^2+1)}{d^2(k^2+1)} = \frac{b^2}{d^2}$ và $\text{VP} = \frac{b^2k}{d^2k} = \frac{b^2}{d^2}$. Vậy $\text{VT}=\text{VP}$ (đpcm).",
    },
    {
        "code": "102",
        "short": [
            (r"Cho $y$ tỉ lệ thuận với $x$ theo hệ số $k = -4$. Khi $x = 5$, giá trị $y$ là:", "-20"),
            (r"Cho $y$ tỉ lệ nghịch với $x$ theo hệ số $a = 30$. Khi $x = -5$, giá trị $y$ là:", "-6"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{18} = \dfrac{-5}{6}$ là:", "-15"),
            (r"Cho $4x = 5y$ và $x + y = 36$. Giá trị của $x$ là:", "20"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 48$. Giá trị của $z$ là:", "20"),
            (r"Giá trị của biểu thức $\sqrt{64} - |-6|$ là:", "2"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{2} = \dfrac{32}{x}$ là:", "8"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 65^\circ$. Số đo góc $\widehat{A}$ bằng:", r"50^\circ"),
            (r"Cho $a \parallel b$ bị $c$ cắt tạo góc nhọn $50^\circ$. Góc so le trong là:", r"50^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 42^\circ$. Số đo góc $\widehat{C}$ bằng:", r"48^\circ"),
        ],
        "c11_title": r"Tìm $x$ (ý a, b, c) và thực hiện phép tính hợp lý (ý d, e, f):",
        "c11": [
            (r"$\dfrac{18}{x} = \dfrac{-9}{4}$", "x = -8"),
            (r"$\dfrac{x + 2}{3} = \dfrac{12}{x + 2}$", r"x \in \{4; -8\}"),
            (r"$\dfrac{3x - 2}{4} = \dfrac{2x + 3}{3}$", "x = 18"),
            (r"$\dfrac{4}{15} + \left(-\dfrac{5}{9}\right) + \dfrac{11}{15} - \dfrac{4}{9}$", "0"),
            (r"$\dfrac{-5}{8} \cdot \dfrac{3}{13} + \dfrac{-5}{8} \cdot \dfrac{10}{13} + \dfrac{21}{8}$", "2"),
            (r"$4 \cdot \sqrt{0{,}09} - \left|-\dfrac{1}{5}\right| + \left(-\dfrac{1}{3}\right)^2 \cdot 18$", "3"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$6x = 5y$ và $y - x = 5$", "x = 25, y = 30"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3}$ và $2x + y = 33$", "x = 12, y = 9"),
            (r"$\dfrac{x}{3} = \dfrac{y}{4};\; \dfrac{y}{2} = \dfrac{z}{3}$ và $x + y + z = 39$", "x = 9, y = 12, z = 18"),
            (r"$2x = 3y = 4z$ và $x + y + z = 26$", "x = 12, y = 8, z = 6"),
        ],
        "c13_stem": r"Ba đội máy cày có năng suất như nhau làm việc trên ba cánh đồng có diện tích bằng nhau. Đội I hoàn thành công việc trong $3$ ngày, đội II trong $4$ ngày và đội III trong $6$ ngày. Biết tổng số máy cày của cả ba đội là $36$ máy.",
        "c13_a": r"Tính số máy cày của mỗi đội.",
        "c13_b": r"Hỏi số máy cày của đội II nhiều hơn đội III bao nhiêu phần trăm số máy của đội III?",
        "c13_sol": r"a) $3x = 4y = 6z \Rightarrow \frac{x}{4}=\frac{y}{3}=\frac{z}{2} = \frac{36}{9} = 4 \Rightarrow x=16, y=12, z=8$ máy. b) $\frac{12-8}{8}\cdot 100\% = 50\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a, b, c, d \ne 0$ và $c \ne \pm d$). Chứng minh rằng $\dfrac{a^2 - b^2}{c^2 - d^2} = \dfrac{ab}{cd}$.",
        "c14_sol": r"Đặt $\frac{a}{b}=\frac{c}{d}=k$ ($k \ne 0, k \ne \pm 1$) $\Rightarrow a=bk, c=dk$. Khi đó $\text{VT} = \frac{b^2(k^2-1)}{d^2(k^2-1)} = \frac{b^2}{d^2} = \text{VP}$ (đpcm).",
    },
    {
        "code": "103",
        "short": [
            (r"Cho $y$ tỉ lệ thuận với $x$ theo hệ số $k = -5$. Khi $x = 3$, giá trị $y$ là:", "-15"),
            (r"Cho $y$ tỉ lệ nghịch với $x$ theo hệ số $a = 36$. Khi $x = -4$, giá trị $y$ là:", "-9"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{21} = \dfrac{-4}{7}$ là:", "-12"),
            (r"Cho $3x = 7y$ và $x + y = 40$. Giá trị của $x$ là:", "28"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{z}{3}$ và $x + y + z = 60$. Giá trị của $z$ là:", "18"),
            (r"Giá trị của biểu thức $\sqrt{81} - |-7|$ là:", "2"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{4} = \dfrac{25}{x}$ là:", "10"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 70^\circ$. Số đo góc $\widehat{A}$ bằng:", r"40^\circ"),
            (r"Cho $a \parallel b$ bị $c$ cắt tạo góc nhọn $75^\circ$. Góc trong cùng phía:", r"105^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 28^\circ$. Số đo góc $\widehat{C}$ bằng:", r"62^\circ"),
        ],
        "c11_title": r"Tìm $x$ (ý a, b, c) và thực hiện phép tính hợp lý (ý d, e, f):",
        "c11": [
            (r"$\dfrac{20}{x} = \dfrac{-5}{3}$", "x = -12"),
            (r"$\dfrac{x - 4}{2} = \dfrac{18}{x - 4}$", r"x \in \{10; -2\}"),
            (r"$\dfrac{2x + 1}{5} = \dfrac{x + 6}{3}$", "x = 27"),
            (r"$\dfrac{7}{16} + \left(-\dfrac{3}{10}\right) + \dfrac{9}{16} - \dfrac{7}{10}$", "0"),
            (r"$\dfrac{-3}{7} \cdot \dfrac{4}{15} + \dfrac{-3}{7} \cdot \dfrac{11}{15} + \dfrac{17}{7}$", "2"),
            (r"$5 \cdot \sqrt{0{,}16} - |-1| + \left(-\dfrac{1}{2}\right)^2 \cdot 16$", "5"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$7x = 5y$ và $y - x = 8$", "x = 20, y = 28"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5}$ và $3x + y = 33$", "x = 6, y = 15"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5};\; \dfrac{y}{3} = \dfrac{z}{2}$ và $x + y + z = 62$", "x = 12, y = 30, z = 20"),
            (r"$2x = 5y = 10z$ và $x + y + z = 32$", "x = 20, y = 8, z = 4"),
        ],
        "c13_stem": r"Ba đội máy cày có năng suất như nhau làm việc trên ba cánh đồng có diện tích bằng nhau. Đội I hoàn thành công việc trong $2$ ngày, đội II trong $3$ ngày và đội III trong $6$ ngày. Biết tổng số máy cày của cả ba đội là $30$ máy.",
        "c13_a": r"Tính số máy cày của mỗi đội.",
        "c13_b": r"Hỏi số máy cày của đội I nhiều hơn đội II bao nhiêu phần trăm số máy của đội II?",
        "c13_sol": r"a) $2x = 3y = 6z \Rightarrow \frac{x}{3}=\frac{y}{2}=\frac{z}{1} = \frac{30}{6} = 5 \Rightarrow x=15, y=10, z=5$ máy. b) $\frac{15-10}{10}\cdot 100\% = 50\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a, b, c, d \ne 0$). Chứng minh rằng $\dfrac{a^2 + c^2}{b^2 + d^2} = \dfrac{ac}{bd}$.",
        "c14_sol": r"Đặt $\frac{a}{b}=\frac{c}{d}=k$ ($k\ne 0$) $\Rightarrow a=bk, c=dk$. Khi đó $\text{VT} = \frac{k^2(b^2+d^2)}{b^2+d^2} = k^2$ và $\text{VP} = \frac{bk \cdot dk}{bd} = k^2$. Vậy $\text{VT}=\text{VP}$ (đpcm).",
    },
    {
        "code": "104",
        "short": [
            (r"Cho $y$ tỉ lệ thuận với $x$ theo hệ số $k = -2$. Khi $x = 9$, giá trị $y$ là:", "-18"),
            (r"Cho $y$ tỉ lệ nghịch với $x$ theo hệ số $a = 40$. Khi $x = -8$, giá trị $y$ là:", "-5"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{24} = \dfrac{-3}{8}$ là:", "-9"),
            (r"Cho $2x = 7y$ và $x + y = 36$. Giá trị của $x$ là:", "28"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{5}$ và $x + y + z = 60$. Giá trị của $z$ là:", "25"),
            (r"Giá trị của biểu thức $\sqrt{100} - |-8|$ là:", "2"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{5} = \dfrac{20}{x}$ là:", "10"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{B} = 60^\circ$. Số đo góc $\widehat{A}$ bằng:", r"60^\circ"),
            (r"Cho $a \parallel b$ bị $c$ cắt tạo góc nhọn $80^\circ$. Góc trong cùng phía:", r"100^\circ"),
            (r"$\triangle ABC$ vuông tại $A$ có $\widehat{B} = 53^\circ$. Số đo góc $\widehat{C}$ bằng:", r"37^\circ"),
        ],
        "c11_title": r"Tìm $x$ (ý a, b, c) và thực hiện phép tính hợp lý (ý d, e, f):",
        "c11": [
            (r"$\dfrac{24}{x} = \dfrac{-8}{5}$", "x = -15"),
            (r"$\dfrac{x + 1}{5} = \dfrac{20}{x + 1}$", r"x \in \{9; -11\}"),
            (r"$\dfrac{3x + 1}{5} = \dfrac{2x + 4}{4}$", "x = 8"),
            (r"$\dfrac{5}{18} + \left(-\dfrac{4}{7}\right) + \dfrac{13}{18} - \dfrac{3}{7}$", "0"),
            (r"$\dfrac{-7}{11} \cdot \dfrac{5}{12} + \dfrac{-7}{11} \cdot \dfrac{7}{12} + \dfrac{18}{11}$", "1"),
            (r"$2 \cdot \sqrt{0{,}64} - \left|-\dfrac{3}{5}\right| + \left(-\dfrac{1}{4}\right)^2 \cdot 32$", "3"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$8x = 5y$ và $y - x = 9$", "x = 15, y = 24"),
            (r"$\dfrac{x}{5} = \dfrac{y}{4}$ và $2x + y = 42$", "x = 15, y = 12"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3};\; \dfrac{y}{2} = \dfrac{z}{5}$ và $x + y + z = 58$", "x = 16, y = 12, z = 30"),
            (r"$3x = 5y = 15z$ và $x + y + z = 36$", "x = 20, y = 12, z = 4"),
        ],
        "c13_stem": r"Ba đội máy cày có năng suất như nhau làm việc trên ba cánh đồng có diện tích bằng nhau. Đội I hoàn thành công việc trong $4$ ngày, đội II trong $5$ ngày và đội III trong $10$ ngày. Biết tổng số máy cày của cả ba đội là $44$ máy.",
        "c13_a": r"Tính số máy cày của mỗi đội.",
        "c13_b": r"Hỏi số máy cày của đội I nhiều hơn đội II bao nhiêu phần trăm số máy của đội II?",
        "c13_sol": r"a) $4x = 5y = 10z \Rightarrow \frac{x}{5}=\frac{y}{4}=\frac{z}{2} = \frac{44}{11} = 4 \Rightarrow x=20, y=16, z=8$ máy. b) $\frac{20-16}{16}\cdot 100\% = 25\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a, b, c, d \ne 0$ và $b \ne \pm d$). Chứng minh rằng $\dfrac{a^2 - c^2}{b^2 - d^2} = \dfrac{ac}{bd}$.",
        "c14_sol": r"Đặt $\frac{a}{b}=\frac{c}{d}=k$ ($k\ne 0$) $\Rightarrow a=bk, c=dk$. Khi đó $\text{VT} = \frac{k^2(b^2-d^2)}{b^2-d^2} = k^2 = \text{VP}$ (đpcm).",
    },
]

# ==================== BUỔI 2: TỔNG HỢP HK1, TAM GIÁC CÂN & BĐT TRỊ TUYỆT ĐỐI ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Làm tròn số $12{,}468$ với độ chính xác $0{,}05$ (đến hàng phần mười):", "12{,}5"),
            (r"Giá trị của biểu thức $|-7{,}5| + \sqrt{2{,}25}$ là:", "9"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{6} = \dfrac{15}{9}$ là:", "10"),
            (r"Cho $y = 5x$. Khi $y = -35$ thì giá trị của $x$ là:", "-7"),
            (r"Cho $xy = 48$. Khi $x = 12$ thì giá trị của $y$ là:", "4"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 40^\circ$. Số đo góc $\widehat{B}$ bằng:", r"70^\circ"),
            (r"$\triangle ABC = \triangle DEF$ có $AB = 7\text{ cm}, EF = 9\text{ cm}$. Độ dài $BC$ là:", r"9\text{ cm}"),
            (r"Đường trung trực của $AB = 12\text{ cm}$ cắt $AB$ tại $M$. Độ dài $AM$:", r"6\text{ cm}"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=50^\circ, \widehat{B}=65^\circ$) bằng:", r"115^\circ"),
            (r"Tia $Oz$ là phân giác của $\widehat{xOy} = 110^\circ$. Số đo $\widehat{xOz}$ bằng:", r"55^\circ"),
        ],
        "c11_title": r"Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$\dfrac{3}{14} + \left(-\dfrac{5}{8}\right) + \dfrac{11}{14} - \dfrac{3}{8}$", "0"),
            (r"$\dfrac{-5}{9} \cdot \dfrac{7}{12} + \dfrac{-5}{9} \cdot \dfrac{5}{12} + \dfrac{14}{9}$", "1"),
            (r"$4^2 - \sqrt{81} + |-15| \cdot \dfrac{2}{3}$", "17"),
            (r"$\left(\dfrac{1}{2} - \dfrac{3}{4}\right)^2 \cdot 16 + \sqrt{25}$", "6"),
            (r"$\dfrac{6^3 \cdot 4^2}{12^2 \cdot 3}$", "8"),
            (r"$3 \cdot \sqrt{0{,}36} - \left|-\dfrac{4}{5}\right| + \left(-\dfrac{1}{2}\right)^3 \cdot 8$", "0"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{2}{3}x - \dfrac{1}{2} = \dfrac{5}{6}$", "x = 2"),
            (r"$|2x - 3| = 7$", r"x \in \{5; -2\}"),
            (r"$(x - 4)^2 = 25$", r"x \in \{9; -1\}"),
            (r"$\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4}$ và $x + y - z = 12$", "x = 24, y = 36, z = 48"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ cân tại $A$ ($\widehat{A} < 90^\circ$). Gọi $M$ là trung điểm của cạnh $BC$.",
        "c13_a": r"Chứng minh $\triangle ABM = \triangle ACM$, từ đó suy ra $AM \perp BC$ và $AM$ là tia phân giác của $\widehat{BAC}$.",
        "c13_b": r"Kẻ $ME \perp AB$ ($E \in AB$) và $MF \perp AC$ ($F \in AC$). Chứng minh $\triangle MBE = \triangle MCF$, suy ra $ME = MF$ và $EF \parallel BC$.",
        "c13_sol": r"a) $\triangle ABM = \triangle ACM$ (c.c.c) $\Rightarrow \widehat{AMB}=\widehat{AMC}=90^\circ$ (kề bù) $\Rightarrow AM\perp BC$ và $\widehat{BAM}=\widehat{CAM}$. b) $\triangle MBE = \triangle MCF$ (ch-gn: $MB=MC, \widehat{B}=\widehat{C}$) $\Rightarrow ME=MF$ và $BE=CF \Rightarrow AE=AF \Rightarrow \triangle AEF$ cân tại $A \Rightarrow \widehat{AEF} = \frac{180^\circ-\widehat{A}}{2} = \widehat{B}$ (đồng vị) $\Rightarrow EF \parallel BC$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $A = |x - 2| + |x - 7| + 3$.",
        "c14_sol": r"Ta có $A = |x-2| + |7-x| + 3 \ge |(x-2)+(7-x)| + 3 = 5 + 3 = 8$. Dấu '=' xảy ra khi $(x-2)(7-x) \ge 0 \Leftrightarrow 2 \le x \le 7$. Vậy $\min A = 8$ khi $2 \le x \le 7$.",
    },
    {
        "code": "102",
        "short": [
            (r"Làm tròn số $15{,}372$ với độ chính xác $0{,}05$ (đến hàng phần mười):", "15{,}4"),
            (r"Giá trị của biểu thức $|-6{,}5| + \sqrt{6{,}25}$ là:", "9"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{8} = \dfrac{15}{12}$ là:", "10"),
            (r"Cho $y = 4x$. Khi $y = -28$ thì giá trị của $x$ là:", "-7"),
            (r"Cho $xy = 54$. Khi $x = 9$ thì giá trị của $y$ là:", "6"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 50^\circ$. Số đo góc $\widehat{B}$ bằng:", r"65^\circ"),
            (r"$\triangle MNP = \triangle IJK$ có $MN = 6\text{ cm}, JK = 11\text{ cm}$. Độ dài $NP$ là:", r"11\text{ cm}"),
            (r"Đường trung trực của $MN = 16\text{ cm}$ cắt $MN$ tại $I$. Độ dài $MI$:", r"8\text{ cm}"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=45^\circ, \widehat{B}=75^\circ$) bằng:", r"120^\circ"),
            (r"Tia $Oz$ là phân giác của $\widehat{xOy} = 130^\circ$. Số đo $\widehat{xOz}$ bằng:", r"65^\circ"),
        ],
        "c11_title": r"Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$\dfrac{5}{16} + \left(-\dfrac{7}{10}\right) + \dfrac{11}{16} - \dfrac{3}{10}$", "0"),
            (r"$\dfrac{-4}{7} \cdot \dfrac{5}{11} + \dfrac{-4}{7} \cdot \dfrac{6}{11} + \dfrac{18}{7}$", "2"),
            (r"$5^2 - \sqrt{64} + |-12| \cdot \dfrac{3}{4}$", "26"),
            (r"$\left(\dfrac{1}{3} - \dfrac{2}{3}\right)^2 \cdot 27 + \sqrt{36}$", "9"),
            (r"$\dfrac{8^2 \cdot 9^2}{12^2 \cdot 4}$", "9"),
            (r"$5 \cdot \sqrt{0{,}16} - |-1| + \left(-\dfrac{1}{2}\right)^3 \cdot 8$", "0"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{3}{4}x - \dfrac{1}{3} = \dfrac{7}{6}$", "x = 2"),
            (r"$|2x - 5| = 9$", r"x \in \{7; -2\}"),
            (r"$(x + 3)^2 = 36$", r"x \in \{3; -9\}"),
            (r"$\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y - z = 14$", "x = 21, y = 28, z = 35"),
        ],
        "c13_stem": r"Cho $\triangle MNP$ cân tại $M$ ($\widehat{M} < 90^\circ$). Gọi $I$ là trung điểm của cạnh $NP$.",
        "c13_a": r"Chứng minh $\triangle MNI = \triangle MPI$, từ đó suy ra $MI \perp NP$ và $MI$ là tia phân giác của $\widehat{NMP}$.",
        "c13_b": r"Kẻ $IH \perp MN$ ($H \in MN$) và $IK \perp MP$ ($K \in MP$). Chứng minh $\triangle INH = \triangle IPK$, suy ra $IH = IK$ và $HK \parallel NP$.",
        "c13_sol": r"Tương tự Mã 101 với $\triangle MNP$ cân tại $M$: $\triangle MNI=\triangle MPI$ (c.c.c) $\Rightarrow MI\perp NP$; $\triangle INH=\triangle IPK$ (ch-gn) $\Rightarrow IH=IK$ và $MH=MK \Rightarrow HK \parallel NP$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $A = |x - 1| + |x - 6| + 4$.",
        "c14_sol": r"$A = |x-1| + |6-x| + 4 \ge |(x-1)+(6-x)| + 4 = 5 + 4 = 9$. Vậy $\min A = 9$ khi $1 \le x \le 6$.",
    },
    {
        "code": "103",
        "short": [
            (r"Làm tròn số $18{,}643$ với độ chính xác $0{,}05$ (đến hàng phần mười):", "18{,}6"),
            (r"Giá trị của biểu thức $|-5{,}5| + \sqrt{2{,}25}$ là:", "7"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{9} = \dfrac{16}{12}$ là:", "12"),
            (r"Cho $y = 6x$. Khi $y = -42$ thì giá trị của $x$ là:", "-7"),
            (r"Cho $xy = 60$. Khi $x = 15$ thì giá trị của $y$ là:", "4"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 64^\circ$. Số đo góc $\widehat{B}$ bằng:", r"58^\circ"),
            (r"$\triangle DEF = \triangle PQR$ có $DE = 5\text{ cm}, QR = 13\text{ cm}$. Độ dài $EF$ là:", r"13\text{ cm}"),
            (r"Đường trung trực của $EF = 18\text{ cm}$ cắt $EF$ tại $K$. Độ dài $EK$:", r"9\text{ cm}"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=55^\circ, \widehat{B}=70^\circ$) bằng:", r"125^\circ"),
            (r"Tia $Oz$ là phân giác của $\widehat{xOy} = 140^\circ$. Số đo $\widehat{xOz}$ bằng:", r"70^\circ"),
        ],
        "c11_title": r"Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$\dfrac{7}{18} + \left(-\dfrac{4}{9}\right) + \dfrac{11}{18} - \dfrac{5}{9}$", "0"),
            (r"$\dfrac{-6}{11} \cdot \dfrac{4}{13} + \dfrac{-6}{11} \cdot \dfrac{9}{13} + \dfrac{17}{11}$", "1"),
            (r"$6^2 - \sqrt{100} + |-16| \cdot \dfrac{3}{4}$", "38"),
            (r"$\left(\dfrac{1}{2} - \dfrac{5}{6}\right)^2 \cdot 18 + \sqrt{49}$", "9"),
            (r"$\dfrac{10^2 \cdot 6^2}{15^2 \cdot 4}$", "4"),
            (r"$2 \cdot \sqrt{0{,}81} - \left|-\dfrac{4}{5}\right| + \left(-\dfrac{1}{2}\right)^3 \cdot 8$", "0"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{4}{5}x - \dfrac{2}{3} = \dfrac{14}{15}$", "x = 2"),
            (r"$|2x + 1| = 7$", r"x \in \{3; -4\}"),
            (r"$(x - 5)^2 = 16$", r"x \in \{9; 1\}"),
            (r"$\dfrac{x}{4} = \dfrac{y}{5} = \dfrac{z}{6}$ và $x + y - z = 15$", "x = 20, y = 25, z = 30"),
        ],
        "c13_stem": r"Cho $\triangle DEF$ cân tại $D$ ($\widehat{D} < 90^\circ$). Gọi $K$ là trung điểm của cạnh $EF$.",
        "c13_a": r"Chứng minh $\triangle DEK = \triangle DFK$, từ đó suy ra $DK \perp EF$ và $DK$ là tia phân giác của $\widehat{EDF}$.",
        "c13_b": r"Kẻ $KP \perp DE$ ($P \in DE$) và $KQ \perp DF$ ($Q \in DF$). Chứng minh $\triangle KEP = \triangle KFQ$, suy ra $KP = KQ$ và $PQ \parallel EF$.",
        "c13_sol": r"Tương tự Mã 101 với $\triangle DEF$ cân tại $D$: $\triangle DEK=\triangle DFK$ (c.c.c) $\Rightarrow DK\perp EF$; $\triangle KEP=\triangle KFQ$ (ch-gn) $\Rightarrow KP=KQ$ và $DP=DQ \Rightarrow PQ \parallel EF$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $A = |x + 2| + |x - 5| + 1$.",
        "c14_sol": r"$A = |x+2| + |5-x| + 1 \ge |(x+2)+(5-x)| + 1 = 7 + 1 = 8$. Vậy $\min A = 8$ khi $-2 \le x \le 5$.",
    },
    {
        "code": "104",
        "short": [
            (r"Làm tròn số $21{,}784$ với độ chính xác $0{,}05$ (đến hàng phần mười):", "21{,}8"),
            (r"Giá trị của biểu thức $|-4{,}5| + \sqrt{6{,}25}$ là:", "7"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{10} = \dfrac{18}{15}$ là:", "12"),
            (r"Cho $y = 3x$. Khi $y = -27$ thì giá trị của $x$ là:", "-9"),
            (r"Cho $xy = 72$. Khi $x = 12$ thì giá trị của $y$ là:", "6"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 80^\circ$. Số đo góc $\widehat{B}$ bằng:", r"50^\circ"),
            (r"$\triangle PQR = \triangle ABC$ có $PQ = 8\text{ cm}, BC = 14\text{ cm}$. Độ dài $QR$ là:", r"14\text{ cm}"),
            (r"Đường trung trực của $QR = 20\text{ cm}$ cắt $QR$ tại $H$. Độ dài $QH$:", r"10\text{ cm}"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=60^\circ, \widehat{B}=50^\circ$) bằng:", r"110^\circ"),
            (r"Tia $Oz$ là phân giác của $\widehat{xOy} = 150^\circ$. Số đo $\widehat{xOz}$ bằng:", r"75^\circ"),
        ],
        "c11_title": r"Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$\dfrac{9}{20} + \left(-\dfrac{5}{12}\right) + \dfrac{11}{20} - \dfrac{7}{12}$", "0"),
            (r"$\dfrac{-5}{12} \cdot \dfrac{7}{15} + \dfrac{-5}{12} \cdot \dfrac{8}{15} + \dfrac{29}{12}$", "2"),
            (r"$7^2 - \sqrt{121} + |-15| \cdot \dfrac{2}{5}$", "44"),
            (r"$\left(\dfrac{1}{4} - \dfrac{3}{4}\right)^2 \cdot 24 + \sqrt{64}$", "14"),
            (r"$\dfrac{12^2 \cdot 5^2}{15^2 \cdot 4}$", "4"),
            (r"$4 \cdot \sqrt{0{,}25} - |-1| + \left(-\dfrac{1}{2}\right)^3 \cdot 8$", "0"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{5}{6}x - \dfrac{1}{2} = \dfrac{7}{6}$", "x = 2"),
            (r"$|2x + 3| = 9$", r"x \in \{3; -6\}"),
            (r"$(x + 4)^2 = 49$", r"x \in \{3; -11\}"),
            (r"$\dfrac{x}{5} = \dfrac{y}{6} = \dfrac{z}{7}$ và $x + y - z = 16$", "x = 20, y = 24, z = 28"),
        ],
        "c13_stem": r"Cho $\triangle PQR$ cân tại $P$ ($\widehat{P} < 90^\circ$). Gọi $H$ là trung điểm của cạnh $QR$.",
        "c13_a": r"Chứng minh $\triangle PQH = \triangle PRH$, từ đó suy ra $PH \perp QR$ và $PH$ là tia phân giác của $\widehat{QPR}$.",
        "c13_b": r"Kẻ $HE \perp PQ$ ($E \in PQ$) và $HF \perp PR$ ($F \in PR$). Chứng minh $\triangle HQE = \triangle HRF$, suy ra $HE = HF$ và $EF \parallel QR$.",
        "c13_sol": r"Tương tự Mã 101 với $\triangle PQR$ cân tại $P$: $\triangle PQH=\triangle PRH$ (c.c.c) $\Rightarrow PH\perp QR$; $\triangle HQE=\triangle HRF$ (ch-gn) $\Rightarrow HE=HF$ và $PE=PF \Rightarrow EF \parallel QR$.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $A = |x + 3| + |x - 4| + 2$.",
        "c14_sol": r"$A = |x+3| + |4-x| + 2 \ge |(x+3)+(4-x)| + 2 = 7 + 2 = 9$. Vậy $\min A = 9$ khi $-3 \le x \le 4$.",
    },
]


def verify_all():
    # Buoi 1 C11 & C12 checks
    assert Fraction(14, -10) == Fraction(-7, 5) and Fraction(2*14-1, 3) == Fraction(14+4, 2)
    assert Fraction(18, -8) == Fraction(-9, 4) and Fraction(3*18-2, 4) == Fraction(2*18+3, 3)
    assert Fraction(20, -12) == Fraction(-5, 3) and Fraction(2*27+1, 5) == Fraction(27+6, 3)
    assert Fraction(24, -15) == Fraction(-8, 5) and Fraction(3*8+1, 5) == Fraction(2*8+4, 4)
    assert 3*Fraction(1,2) - Fraction(1,2) + Fraction(1,4)*12 == 4
    assert 4*Fraction(3,10) - Fraction(1,5) + Fraction(1,9)*18 == 3
    assert 5*Fraction(4,10) - 1 + Fraction(1,4)*16 == 5
    assert 2*Fraction(8,10) - Fraction(3,5) + Fraction(1,16)*32 == 3
    # Buoi 1 C12
    assert 5*24 == 4*30 and 30-24 == 6 and 2*9+15 == 33 and 16+24+30 == 70 and 3*12 == 4*9 == 6*6
    assert 6*25 == 5*30 and 30-25 == 5 and 2*12+9 == 33 and 9+12+18 == 39 and 2*12 == 3*8 == 4*6
    assert 7*20 == 5*28 and 28-20 == 8 and 3*6+15 == 33 and 12+30+20 == 62 and 2*20 == 5*8 == 10*4
    assert 8*15 == 5*24 and 24-15 == 9 and 2*15+12 == 42 and 16+12+30 == 58 and 3*20 == 5*12 == 15*4
    # Buoi 2 C11 & C12
    assert 3*Fraction(6,10) - Fraction(4,5) - 1 == 0
    assert 5*Fraction(4,10) - 1 - 1 == 0
    assert 2*Fraction(9,10) - Fraction(4,5) - 1 == 0
    assert 4*Fraction(5,10) - 1 - 1 == 0
    assert Fraction(2,3)*2 - Fraction(1,2) == Fraction(5,6)
    assert Fraction(3,4)*2 - Fraction(1,3) == Fraction(7,6)
    assert Fraction(4,5)*2 - Fraction(2,3) == Fraction(14,15)
    assert Fraction(5,6)*2 - Fraction(1,2) == Fraction(7,6)
    print("ALL LOP7 TUAN 16 MATH CHECKS PASSED 100%!")


def write_answer_md(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    md = [f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 7 - TUẦN 16 - BUỔI {buoi_num}\n\n"]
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
        print(f"LOP7 T16 B{buoi_num} (11={dk11}/{dk11_last}, 12={dk12a}/{dk12b}, 13={dk13}, 14={dk14}) => {n} pages")
        if n == 8:
            write_answer_md(buoi_num, codes_data)
            return
    raise RuntimeError(f"LOP7 T16 B{buoi_num} failed to hit 8 pages!")


if __name__ == "__main__":
    verify_all()
    compile_session(1, BUOI_1)
    compile_session(2, BUOI_2)
