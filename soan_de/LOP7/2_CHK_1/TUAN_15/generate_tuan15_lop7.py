# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 7 - Tuần 15 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md: Header 3 cột (Họ & Tên | Mã HS 4 ô | <MÃ> - 1/2),
Footer chính giữa đáy trang (TOÁN 7 - TUẦN 15 - BUỔI 1/2), 8 trang chuẩn/buổi.
"""
import os, shutil, subprocess, pymupdf
from fractions import Fraction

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
\fancyfoot[C]{{\small\textbf{{TOÁN 7 - TUẦN 15 - BUỔI {buoi_num}}}}}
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
        c11_title = d.get("c11_title", "Thực hiện phép tính (tính hợp lý nếu có thể):")
        parts.append(rf'''
\vspace{{1.2mm}}
\noindent\textbf{{Câu 11 (3,0 điểm). {c11_title}}}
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

# ==================== DỮ LIỆU BUỔI 1 (TỈ LỆ THỨC & TÍNH CHẤT DTSBN) ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Từ đẳng thức $2x = 5y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\frac{5}{2}"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{7}$ và $y - x = 15$. Giá trị của $y$ là:", "35"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{6} = \dfrac{-5}{3}$ là:", "-10"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{12}{x} = \dfrac{4}{5}$ là:", "15"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{4} = \dfrac{9}{x}$ là:", "6"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{5}$ và $x + y = 32$. Giá trị của $x$ là:", "12"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4}$ và $x + y + z = 45$. Giá trị của $z$ là:", "20"),
            (r"Cho $3x = 4y$ và $x + y = 28$. Giá trị của $x$ là:", "16"),
            (r"Tam giác $ABC$ có $\widehat{A} = 50^\circ, \widehat{B} = 65^\circ$. Số đo góc $\widehat{C}$ là:", r"65^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=45^\circ, \widehat{B}=75^\circ$) bằng:", r"120^\circ"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{12} = \dfrac{-5}{4}$", r"$x = -15$"),
            (r"$\dfrac{18}{x} = \dfrac{-6}{5}$", r"$x = -15$"),
            (r"$\dfrac{x - 3}{4} = \dfrac{5}{2}$", r"$x = 13$"),
            (r"$\dfrac{2x + 1}{5} = \dfrac{9}{3}$", r"$x = 7$"),
            (r"$\dfrac{x}{9} = \dfrac{4}{x}$", r"$x \in \{6; -6\}$"),
            (r"$\dfrac{x - 2}{3} = \dfrac{12}{x - 2}$", r"$x \in \{8; -4\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$\dfrac{x}{5} = \dfrac{y}{7}$ và $y - x = 12$", r"$x = 30, y = 42$"),
            (r"$4x = 3y$ và $x + y = 35$", r"$x = 15, y = 20$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{4}$ và $2x + y = 30$", r"$x = 9, y = 12$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{5}$ và $x + y - z = 14$", r"$x = 28, y = 21, z = 35$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào Tết trồng cây, ba lớp 7A, 7B, 7C trồng được tổng cộng $180$ cây xanh. Biết số cây trồng được của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $4; 5; 6$.",
        "c13_a": r"Tính số cây xanh mỗi lớp 7A, 7B, 7C đã trồng.",
        "c13_b": r"Hỏi lớp 7C trồng nhiều hơn lớp 7A bao nhiêu phần trăm số cây của lớp 7A?",
        "c13_ans": r"a) 7A: $48$ cây, 7B: $60$ cây, 7C: $72$ cây. b) Nhiều hơn $\frac{72-48}{48}\cdot 100\% = 50\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{2a + 3b}{2a - 3b} = \dfrac{2c + 3d}{2c - 3d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk$. Khi đó $\text{VT} = \frac{b(2k+3)}{b(2k-3)} = \frac{2k+3}{2k-3} = \text{VP}$ (đpcm).",
    },
    {
        "code": "102",
        "short": [
            (r"Từ đẳng thức $3x = 7y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\frac{7}{3}"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{8}$ và $y - x = 20$. Giá trị của $y$ là:", "32"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{8} = \dfrac{-3}{4}$ là:", "-6"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{15}{x} = \dfrac{5}{7}$ là:", "21"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{2} = \dfrac{18}{x}$ là:", "6"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{5}$ và $x + y = 36$. Giá trị của $x$ là:", "16"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 60$. Giá trị của $z$ là:", "25"),
            (r"Cho $2x = 5y$ và $x + y = 21$. Giá trị của $x$ là:", "15"),
            (r"Tam giác $ABC$ có $\widehat{A} = 40^\circ, \widehat{B} = 70^\circ$. Số đo góc $\widehat{C}$ là:", r"70^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=55^\circ, \widehat{B}=60^\circ$) bằng:", r"115^\circ"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{15} = \dfrac{-4}{5}$", r"$x = -12$"),
            (r"$\dfrac{21}{x} = \dfrac{-7}{4}$", r"$x = -12$"),
            (r"$\dfrac{x + 2}{6} = \dfrac{5}{3}$", r"$x = 8$"),
            (r"$\dfrac{3x - 2}{4} = \dfrac{5}{2}$", r"$x = 4$"),
            (r"$\dfrac{x}{4} = \dfrac{16}{x}$", r"$x \in \{8; -8\}$"),
            (r"$\dfrac{x + 1}{2} = \dfrac{8}{x + 1}$", r"$x \in \{3; -5\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$\dfrac{x}{4} = \dfrac{y}{9}$ và $y - x = 20$", r"$x = 16, y = 36$"),
            (r"$5x = 2y$ và $x + y = 42$", r"$x = 12, y = 30$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5}$ và $2x + y = 27$", r"$x = 6, y = 15$"),
            (r"$\dfrac{x}{5} = \dfrac{y}{4} = \dfrac{z}{6}$ và $x + y - z = 18$", r"$x = 30, y = 24, z = 36$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào quyên góp sách thư viện, ba lớp 7A, 7B, 7C quyên góp được tổng cộng $180$ quyển sách. Biết số sách của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $3; 4; 5$.",
        "c13_a": r"Tính số quyển sách mỗi lớp 7A, 7B, 7C đã quyên góp.",
        "c13_b": r"Hỏi lớp 7C quyên góp nhiều hơn lớp 7B bao nhiêu phần trăm số sách của lớp 7B?",
        "c13_ans": r"a) 7A: $45$ quyển, 7B: $60$ quyển, 7C: $75$ quyển. b) Nhiều hơn $\frac{75-60}{60}\cdot 100\% = 25\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{3a + 2b}{3a - 2b} = \dfrac{3c + 2d}{3c - 2d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk \Rightarrow \text{VT} = \frac{3k+2}{3k-2} = \text{VP}$ (đpcm).",
    },
    {
        "code": "103",
        "short": [
            (r"Từ đẳng thức $4x = 9y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\frac{9}{4}"),
            (r"Cho $\dfrac{x}{5} = \dfrac{y}{9}$ và $y - x = 16$. Giá trị của $y$ là:", "36"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{9} = \dfrac{-4}{3}$ là:", "-12"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{18}{x} = \dfrac{6}{5}$ là:", "15"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{3} = \dfrac{27}{x}$ là:", "9"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{7}$ và $x + y = 45$. Giá trị của $x$ là:", "10"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{z}{3}$ và $x + y + z = 50$. Giá trị của $y$ là:", "25"),
            (r"Cho $4x = 5y$ và $x + y = 27$. Giá trị của $x$ là:", "15"),
            (r"Tam giác $ABC$ có $\widehat{A} = 55^\circ, \widehat{B} = 65^\circ$. Số đo góc $\widehat{C}$ là:", r"60^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=65^\circ, \widehat{B}=50^\circ$) bằng:", r"115^\circ"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{14} = \dfrac{-3}{7}$", r"$x = -6$"),
            (r"$\dfrac{24}{x} = \dfrac{-8}{5}$", r"$x = -15$"),
            (r"$\dfrac{x - 4}{9} = \dfrac{4}{3}$", r"$x = 16$"),
            (r"$\dfrac{2x + 3}{5} = \dfrac{9}{3}$", r"$x = 6$"),
            (r"$\dfrac{x}{3} = \dfrac{27}{x}$", r"$x \in \{9; -9\}$"),
            (r"$\dfrac{x - 3}{5} = \dfrac{5}{x - 3}$", r"$x \in \{8; -2\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$\dfrac{x}{3} = \dfrac{y}{8}$ và $y - x = 25$", r"$x = 15, y = 40$"),
            (r"$7x = 3y$ và $x + y = 50$", r"$x = 15, y = 35$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3}$ và $2x + y = 33$", r"$x = 12, y = 9$"),
            (r"$\dfrac{x}{6} = \dfrac{y}{5} = \dfrac{z}{7}$ và $x + y - z = 20$", r"$x = 30, y = 25, z = 35$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào thu gom giấy vụn, ba lớp 7A, 7B, 7C thu gom được tổng cộng $180\text{ kg}$ giấy. Biết khối lượng giấy của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $5; 6; 7$.",
        "c13_a": r"Tính khối lượng giấy vụn mỗi lớp 7A, 7B, 7C đã thu gom.",
        "c13_b": r"Hỏi lớp 7C thu gom nhiều hơn lớp 7A bao nhiêu phần trăm khối lượng của lớp 7A?",
        "c13_ans": r"a) 7A: $50\text{ kg}$, 7B: $60\text{ kg}$, 7C: $70\text{ kg}$. b) Nhiều hơn $\frac{70-50}{50}\cdot 100\% = 40\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{5a + 2b}{5a - 2b} = \dfrac{5c + 2d}{5c - 2d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk \Rightarrow \text{VT} = \frac{5k+2}{5k-2} = \text{VP}$ (đpcm).",
    },
    {
        "code": "104",
        "short": [
            (r"Từ đẳng thức $5x = 8y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\frac{8}{5}"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{7}$ và $y - x = 25$. Giá trị của $y$ là:", "35"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{10} = \dfrac{-3}{5}$ là:", "-6"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{24}{x} = \dfrac{8}{3}$ là:", "9"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{4} = \dfrac{16}{x}$ là:", "8"),
            (r"Cho $\dfrac{x}{5} = \dfrac{y}{3}$ và $x + y = 40$. Giá trị của $x$ là:", "25"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{2}$ và $x + y + z = 54$. Giá trị của $x$ là:", "24"),
            (r"Cho $3x = 5y$ và $x + y = 32$. Giá trị của $x$ là:", "20"),
            (r"Tam giác $ABC$ có $\widehat{A} = 70^\circ, \widehat{B} = 55^\circ$. Số đo góc $\widehat{C}$ là:", r"55^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=50^\circ, \widehat{B}=80^\circ$) bằng:", r"130^\circ"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{16} = \dfrac{-5}{8}$", r"$x = -10$"),
            (r"$\dfrac{27}{x} = \dfrac{-9}{4}$", r"$x = -12$"),
            (r"$\dfrac{x + 5}{8} = \dfrac{7}{4}$", r"$x = 9$"),
            (r"$\dfrac{3x + 2}{5} = \dfrac{8}{2}$", r"$x = 6$"),
            (r"$\dfrac{x}{5} = \dfrac{20}{x}$", r"$x \in \{10; -10\}$"),
            (r"$\dfrac{x + 2}{4} = \dfrac{9}{x + 2}$", r"$x \in \{4; -8\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$\dfrac{x}{6} = \dfrac{y}{11}$ và $y - x = 15$", r"$x = 18, y = 33$"),
            (r"$5x = 4y$ và $x + y = 45$", r"$x = 20, y = 25$"),
            (r"$\dfrac{x}{5} = \dfrac{y}{2}$ và $2x + y = 36$", r"$x = 15, y = 6$"),
            (r"$\dfrac{x}{7} = \dfrac{y}{4} = \dfrac{z}{6}$ và $x + y - z = 25$", r"$x = 35, y = 20, z = 30$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào ủng hộ đồng bào vùng cao, ba lớp 7A, 7B, 7C quyên góp được tổng cộng $180$ chiếc áo ấm. Biết số áo của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $3; 5; 7$.",
        "c13_a": r"Tính số chiếc áo ấm mỗi lớp 7A, 7B, 7C đã quyên góp.",
        "c13_b": r"Hỏi lớp 7C quyên góp nhiều hơn lớp 7B bao nhiêu phần trăm số áo của lớp 7B?",
        "c13_ans": r"a) 7A: $36$ áo, 7B: $60$ áo, 7C: $84$ áo. b) Nhiều hơn $\frac{84-60}{60}\cdot 100\% = 40\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{4a + 3b}{4a - 3b} = \dfrac{4c + 3d}{4c - 3d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk \Rightarrow \text{VT} = \frac{4k+3}{4k-3} = \text{VP}$ (đpcm).",
    },
]

# ==================== DỮ LIỆU BUỔI 2 (TỈ LỆ THỨC, DTSBN & HÌNH HỌC TAM GIÁC) ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Từ đẳng thức $3x = 7y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\dfrac{7}{3}"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{10} = \dfrac{-3}{5}$ là:", "-6"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{15}{x} = \dfrac{-5}{4}$ là:", "-12"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{3} = \dfrac{12}{x}$ là:", "6"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{5}$ và $x + y = 36$. Giá trị của $x$ là:", "16"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $65^\circ$. Góc còn lại bằng:", r"65^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $110^\circ$. Góc kia bằng:", r"70^\circ"),
            (r"Tam giác $ABC$ cân tại $A$ có $\widehat{A} = 40^\circ$. Số đo góc $\widehat{B}$ là:", r"70^\circ"),
            (r"Tam giác $ABC$ cân tại $A$ có $\widehat{B} = 55^\circ$. Số đo góc $\widehat{A}$ là:", r"70^\circ"),
            (r"Biết $\triangle ABC = \triangle DEF$, $AB = 6\text{ cm}, BC = 8\text{ cm}$. Độ dài $EF$:", r"8\text{ cm}"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{16} = \dfrac{-3}{4}$", r"$x = -12$"),
            (r"$\dfrac{21}{x} = \dfrac{-7}{5}$", r"$x = -15$"),
            (r"$\dfrac{x + 4}{6} = \dfrac{5}{3}$", r"$x = 6$"),
            (r"$\dfrac{3x - 1}{5} = \dfrac{8}{2}$", r"$x = 7$"),
            (r"$\dfrac{2x - 3}{3} = \dfrac{x + 5}{2}$", r"$x = 21$"),
            (r"$\dfrac{x - 1}{4} = \dfrac{9}{x - 1}$", r"$x \in \{7; -5\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$5x = 3y$ và $y - x = 14$", r"$x = 21, y = 35$"),
            (r"$\dfrac{x}{5} = \dfrac{y}{3}$ và $2x - y = 28$", r"$x = 20, y = 12$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{3};\; \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 70$", r"$x = 16, y = 24, z = 30$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $2x + y - z = 25$", r"$x = 15, y = 20, z = 25$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$), tia phân giác của $\widehat{B}$ cắt cạnh $AC$ tại $D$. Kẻ $DE \perp BC$ tại $E$ ($E \in BC$).",
        "c13_a": r"Chứng minh $\triangle ABD = \triangle EBD$ và suy ra $BA = BE$.",
        "c13_b": r"Chứng minh $BD$ là đường trung trực của đoạn thẳng $AE$. Gọi $K$ là giao điểm của hai đường thẳng $BA$ và $ED$, chứng minh $DK = DC$.",
        "c13_ans": r"a) $\triangle ABD = \triangle EBD$ (ch-gn) $\Rightarrow BA = BE, DA = DE$. b) $BA=BE, DA=DE \Rightarrow BD$ trung trực $AE$; $\triangle DAK = \triangle DEC$ (g.c.g) $\Rightarrow DK = DC$.",
        "c14_stem": r"Tìm ba số $x, y, z$ biết $\dfrac{x - 1}{2} = \dfrac{y - 2}{3} = \dfrac{z - 3}{4}$ và $2x + 3y - z = 50$.",
        "c14_ans": r"Áp dụng tính chất DTSBN: $\frac{2x-2}{4}=\frac{3y-6}{9}=\frac{z-3}{4} = \frac{(2x+3y-z)-2-6+3}{4+9-4} = \frac{50-5}{9} = 5 \Rightarrow x=11, y=17, z=23$.",
    },
    {
        "code": "102",
        "short": [
            (r"Từ đẳng thức $4x = 9y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\dfrac{9}{4}"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{12} = \dfrac{-5}{6}$ là:", "-10"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{18}{x} = \dfrac{-6}{5}$ là:", "-15"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{2} = \dfrac{18}{x}$ là:", "6"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{7}$ và $x + y = 50$. Giá trị của $x$ là:", "15"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $72^\circ$. Góc còn lại bằng:", r"72^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $125^\circ$. Góc kia bằng:", r"55^\circ"),
            (r"Tam giác $MNP$ cân tại $M$ có $\widehat{M} = 50^\circ$. Số đo góc $\widehat{N}$ là:", r"65^\circ"),
            (r"Tam giác $MNP$ cân tại $M$ có $\widehat{N} = 65^\circ$. Số đo góc $\widehat{M}$ là:", r"50^\circ"),
            (r"Biết $\triangle MNP = \triangle HIK$, $MN = 5\text{ cm}, NP = 9\text{ cm}$. Độ dài $IK$:", r"9\text{ cm}"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{18} = \dfrac{-4}{9}$", r"$x = -8$"),
            (r"$\dfrac{24}{x} = \dfrac{-8}{3}$", r"$x = -9$"),
            (r"$\dfrac{x - 5}{8} = \dfrac{3}{4}$", r"$x = 11$"),
            (r"$\dfrac{2x + 3}{7} = \dfrac{9}{3}$", r"$x = 9$"),
            (r"$\dfrac{3x - 1}{4} = \dfrac{2x + 5}{3}$", r"$x = 23$"),
            (r"$\dfrac{x + 2}{3} = \dfrac{12}{x + 2}$", r"$x \in \{4; -8\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$7x = 4y$ và $y - x = 15$", r"$x = 20, y = 35$"),
            (r"$\dfrac{x}{6} = \dfrac{y}{5}$ và $2x - y = 28$", r"$x = 24, y = 20$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{4};\; \dfrac{y}{2} = \dfrac{z}{3}$ và $x + y + z = 52$", r"$x = 12, y = 16, z = 24$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{z}{3}$ và $2x + y - z = 30$", r"$x = 10, y = 25, z = 15$"),
        ],
        "c13_stem": r"Cho $\triangle MNP$ vuông tại $M$ ($MN < MP$), tia phân giác của $\widehat{N}$ cắt cạnh $MP$ tại $D$. Kẻ $DE \perp NP$ tại $E$ ($E \in NP$).",
        "c13_a": r"Chứng minh $\triangle MND = \triangle END$ và suy ra $NM = NE$.",
        "c13_b": r"Chứng minh $ND$ là đường trung trực của đoạn thẳng $ME$. Gọi $K$ là giao điểm của hai đường thẳng $NM$ và $ED$, chứng minh $DK = DP$.",
        "c13_ans": r"a) $\triangle MND = \triangle END$ (ch-gn) $\Rightarrow NM = NE, DM = DE$. b) $ND$ trung trực $ME$; $\triangle DMK = \triangle DEP$ (g.c.g) $\Rightarrow DK = DP$.",
        "c14_stem": r"Tìm ba số $x, y, z$ biết $\dfrac{x - 2}{3} = \dfrac{y - 3}{4} = \dfrac{z - 4}{5}$ và $2x + y - z = 23$.",
        "c14_ans": r"Áp dụng tính chất DTSBN: $\frac{2x-4}{6}=\frac{y-3}{4}=\frac{z-4}{5} = \frac{(2x+y-z)-4-3+4}{6+4-5} = \frac{23-3}{5} = 4 \Rightarrow x=14, y=19, z=24$.",
    },
    {
        "code": "103",
        "short": [
            (r"Từ đẳng thức $5x = 8y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\dfrac{8}{5}"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{14} = \dfrac{-3}{7}$ là:", "-6"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{20}{x} = \dfrac{-4}{3}$ là:", "-15"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{4} = \dfrac{16}{x}$ là:", "8"),
            (r"Cho $\dfrac{x}{5} = \dfrac{y}{4}$ và $x + y = 45$. Giá trị của $x$ là:", "25"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $58^\circ$. Góc còn lại bằng:", r"58^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $105^\circ$. Góc kia bằng:", r"75^\circ"),
            (r"Tam giác $DEF$ cân tại $D$ có $\widehat{D} = 60^\circ$. Số đo góc $\widehat{E}$ là:", r"60^\circ"),
            (r"Tam giác $DEF$ cân tại $D$ có $\widehat{E} = 70^\circ$. Số đo góc $\widehat{D}$ là:", r"40^\circ"),
            (r"Biết $\triangle DEF = \triangle ABC$, $DE = 7\text{ cm}, EF = 11\text{ cm}$. Độ dài $BC$:", r"11\text{ cm}"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{21} = \dfrac{-2}{7}$", r"$x = -6$"),
            (r"$\dfrac{28}{x} = \dfrac{-7}{4}$", r"$x = -16$"),
            (r"$\dfrac{x + 6}{9} = \dfrac{4}{3}$", r"$x = 6$"),
            (r"$\dfrac{4x - 1}{5} = \dfrac{12}{4}$", r"$x = 4$"),
            (r"$\dfrac{2x + 3}{5} = \dfrac{x + 7}{3}$", r"$x = 26$"),
            (r"$\dfrac{x - 3}{2} = \dfrac{8}{x - 3}$", r"$x \in \{7; -1\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$6x = 5y$ và $y - x = 8$", r"$x = 40, y = 48$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3}$ và $2x - y = 25$", r"$x = 20, y = 15$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5};\; \dfrac{y}{3} = \dfrac{z}{2}$ và $x + y + z = 62$", r"$x = 12, y = 30, z = 20$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{5}$ và $2x + y - z = 24$", r"$x = 16, y = 12, z = 20$"),
        ],
        "c13_stem": r"Cho $\triangle DEF$ vuông tại $D$ ($DE < DF$), tia phân giác của $\widehat{E}$ cắt cạnh $DF$ tại $K$. Kẻ $KH \perp EF$ tại $H$ ($H \in EF$).",
        "c13_a": r"Chứng minh $\triangle DEK = \triangle HEK$ và suy ra $ED = EH$.",
        "c13_b": r"Chứng minh $EK$ là đường trung trực của đoạn thẳng $DH$. Gọi $I$ là giao điểm của hai đường thẳng $ED$ và $HK$, chứng minh $KI = KF$.",
        "c13_ans": r"a) $\triangle DEK = \triangle HEK$ (ch-gn) $\Rightarrow ED = EH, KD = KH$. b) $EK$ trung trực $DH$; $\triangle KDI = \triangle KHF$ (g.c.g) $\Rightarrow KI = KF$.",
        "c14_stem": r"Tìm ba số $x, y, z$ biết $\dfrac{x + 1}{2} = \dfrac{y + 2}{3} = \dfrac{z + 3}{4}$ và $3x - y + 2z = 59$.",
        "c14_ans": r"Áp dụng tính chất DTSBN: $\frac{3x+3}{6}=\frac{y+2}{3}=\frac{2z+6}{8} = \frac{(3x-y+2z)+3-2+6}{6-3+8} = \frac{59+7}{11} = 6 \Rightarrow x=11, y=16, z=21$.",
    },
    {
        "code": "104",
        "short": [
            (r"Từ đẳng thức $6x = 5y$ ($x, y \ne 0$), tỉ số $\dfrac{x}{y}$ bằng:", r"\dfrac{5}{6}"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{x}{15} = \dfrac{-4}{5}$ là:", "-12"),
            (r"Giá trị của $x$ thỏa mãn $\dfrac{27}{x} = \dfrac{-9}{4}$ là:", "-12"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{5} = \dfrac{20}{x}$ là:", "10"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{7}$ và $x + y = 54$. Giá trị của $x$ là:", "12"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $84^\circ$. Góc còn lại bằng:", r"84^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $135^\circ$. Góc kia bằng:", r"45^\circ"),
            (r"Tam giác $PQR$ cân tại $P$ có $\widehat{P} = 80^\circ$. Số đo góc $\widehat{Q}$ là:", r"50^\circ"),
            (r"Tam giác $PQR$ cân tại $P$ có $\widehat{Q} = 60^\circ$. Số đo góc $\widehat{P}$ là:", r"60^\circ"),
            (r"Biết $\triangle PQR = \triangle XYZ$, $PQ = 8\text{ cm}, QR = 12\text{ cm}$. Độ dài $YZ$:", r"12\text{ cm}"),
        ],
        "c11_title": r"Tìm $x$ trong các tỉ lệ thức sau:",
        "c11": [
            (r"$\dfrac{x}{24} = \dfrac{-5}{8}$", r"$x = -15$"),
            (r"$\dfrac{30}{x} = \dfrac{-6}{5}$", r"$x = -25$"),
            (r"$\dfrac{x - 7}{6} = \dfrac{5}{2}$", r"$x = 22$"),
            (r"$\dfrac{3x + 2}{7} = \dfrac{10}{5}$", r"$x = 4$"),
            (r"$\dfrac{3x + 1}{5} = \dfrac{2x + 4}{4}$", r"$x = 8$"),
            (r"$\dfrac{x + 1}{5} = \dfrac{5}{x + 1}$", r"$x \in \{4; -6\}$"),
        ],
        "c12_title": r"Tìm $x, y$ (và $z$) ứng dụng tính chất dãy tỉ số bằng nhau:",
        "c12": [
            (r"$8x = 5y$ và $y - x = 12$", r"$x = 20, y = 32$"),
            (r"$\dfrac{x}{5} = \dfrac{y}{4}$ và $2x - y = 36$", r"$x = 30, y = 24$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3};\; \dfrac{y}{2} = \dfrac{z}{5}$ và $x + y + z = 58$", r"$x = 16, y = 12, z = 30$"),
            (r"$\dfrac{x}{5} = \dfrac{y}{3} = \dfrac{z}{4}$ và $2x + y - z = 27$", r"$x = 15, y = 9, z = 12$"),
        ],
        "c13_stem": r"Cho $\triangle PQR$ vuông tại $P$ ($PQ < PR$), tia phân giác của $\widehat{Q}$ cắt cạnh $PR$ tại $M$. Kẻ $MN \perp QR$ tại $N$ ($N \in QR$).",
        "c13_a": r"Chứng minh $\triangle PQM = \triangle NQM$ và suy ra $QP = QN$.",
        "c13_b": r"Chứng minh $QM$ là đường trung trực của đoạn thẳng $PN$. Gọi $I$ là giao điểm của hai đường thẳng $QP$ và $NM$, chứng minh $MI = MR$.",
        "c13_ans": r"a) $\triangle PQM = \triangle NQM$ (ch-gn) $\Rightarrow QP = QN, MP = MN$. b) $QM$ trung trực $PN$; $\triangle MPI = \triangle MNR$ (g.c.g) $\Rightarrow MI = MR$.",
        "c14_stem": r"Tìm ba số $x, y, z$ biết $\dfrac{x - 1}{3} = \dfrac{y + 2}{4} = \dfrac{z - 3}{5}$ và $2x + y - z = 27$.",
        "c14_ans": r"Áp dụng tính chất DTSBN: $\frac{2x-2}{6}=\frac{y+2}{4}=\frac{z-3}{5} = \frac{(2x+y-z)-2+2+3}{6+4-5} = \frac{27+3}{5} = 6 \Rightarrow x=19, y=22, z=33$.",
    },
]

def write_answer_md(buoi_num, codes_data, out_path):
    lines = [f"# ĐÁP ÁN & THANG ĐIỂM — TOÁN 7 - TUẦN 15 - BUỔI {buoi_num}\n\n"]
    lines.append("## I. BẢNG ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 điểm — mỗi câu 0,25đ)\n\n")
    lines.append("| Câu | Mã 101 | Mã 102 | Mã 103 | Mã 104 |\n| :---: | :---: | :---: | :---: | :---: |\n")
    for i in range(10):
        row = [f"**{i+1}**"] + [f"${d['short'][i][1]}$" if any(c in d['short'][i][1] for c in "\\^_") else d['short'][i][1] for d in codes_data]
        lines.append("| " + " | ".join(row) + " |\n")
    lines.append("\n## II. ĐÁP ÁN TỰ LUẬN & BAREM CHI TIẾT (7,5 điểm)\n")
    for d in codes_data:
        lines.append(f"\n### Mã đề {d['code']}\n")
        lines.append("- **Câu 11 (3,0đ — mỗi ý 0,5đ):** " + "; ".join([f"{chr(97+i)}) {x[1]}" for i, x in enumerate(d["c11"])]) + ".\n")
        lines.append("- **Câu 12 (2,0đ — mỗi ý 0,5đ):** " + "; ".join([f"{chr(97+i)}) {x[1]}" for i, x in enumerate(d["c12"])]) + ".\n")
        lines.append(f"- **Câu 13 (2,0đ — mỗi ý a, b: 1,0đ, chia nhỏ 0,25đ):** {d['c13_ans']}\n")
        lines.append(f"- **Câu 14 (0,5đ — 0,25đ đánh giá + 0,25đ kết luận & dấu bằng):** {d['c14_ans']}\n")
    open(out_path, "w", encoding="utf-8").write("".join(lines))

def compile_session(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    os.makedirs(sub, exist_ok=True)
    shutil.copy2(EX_TEST_SRC, os.path.join(sub, "ex_test.sty"))
    tex_name = f"Phieu_Kiem_Tra_Tuan_15_Buoi_0{buoi_num}.tex"
    tex_path = os.path.join(sub, tex_name)
    pdf_path = tex_path[:-4] + ".pdf"
    for dk11, dk11_last, dk12b, dk13, dk14 in [
        (6, 6, 6, 10, 7), (6, 5, 6, 10, 7), (5, 6, 6, 10, 7),
        (5, 5, 6, 10, 7), (5, 5, 5, 10, 7), (5, 5, 5, 9, 7),
        (5, 5, 5, 9, 6), (5, 4, 5, 9, 6), (4, 5, 5, 9, 6),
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
        print(f"LOP7 Buoi {buoi_num} (11={dk11}/{dk11_last},12b={dk12b},13={dk13},14={dk14}) => {n} pages")
        if n == 8:
            break
    assert n == 8, f"Expected 8 pages, got {n}"
    write_answer_md(buoi_num, codes_data, os.path.join(sub, "DAP_AN_VA_THANG_DIEM.md"))

if __name__ == "__main__":
    # Verify exact solutions for Buoi 1 (Ti le thuc & DTSBN)
    assert (-15)/12 == -5/4 and 18/(-15) == -6/5 and (13-3)/4 == 5/2 and (2*7+1)/5 == 9/3
    assert (-12)/15 == -4/5 and 21/(-12) == -7/4 and (8+2)/6 == 5/3 and (3*4-2)/4 == 5/2
    assert (-6)/14 == -3/7 and 24/(-15) == -8/5 and (16-4)/9 == 4/3 and (2*6+3)/5 == 9/3
    assert (-10)/16 == -5/8 and 27/(-12) == -9/4 and (9+5)/8 == 7/4 and (3*6+2)/5 == 8/2
    # Buoi 1 c12 checks
    assert 30/5 == 42/7 and 42-30 == 12 and 4*15 == 3*20 and 15+20 == 35 and 28/4 == 21/3 == 35/5 and 28+21-35 == 14
    assert 16/4 == 36/9 and 36-16 == 20 and 5*12 == 2*30 and 12+30 == 42 and 30/5 == 24/4 == 36/6 and 30+24-36 == 18
    assert 15/3 == 40/8 and 40-15 == 25 and 7*15 == 3*35 and 15+35 == 50 and 30/6 == 25/5 == 35/7 and 30+25-35 == 20
    assert 18/6 == 33/11 and 33-18 == 15 and 5*20 == 4*25 and 20+25 == 45 and 35/7 == 20/4 == 30/6 and 35+20-30 == 25
    # Verify exact solutions for Buoi 2 (Ti le thuc, DTSBN & Hinh hoc)
    assert Fraction(-12, 16) == Fraction(-3, 4) and Fraction(21, -15) == Fraction(-7, 5) and Fraction(6+4, 6) == Fraction(5, 3) and Fraction(3*7-1, 5) == Fraction(8, 2) and Fraction(2*21-3, 3) == Fraction(21+5, 2)
    assert Fraction(-8, 18) == Fraction(-4, 9) and Fraction(24, -9) == Fraction(-8, 3) and Fraction(11-5, 8) == Fraction(3, 4) and Fraction(2*9+3, 7) == Fraction(9, 3) and Fraction(3*23-1, 4) == Fraction(2*23+5, 3)
    assert Fraction(-6, 21) == Fraction(-2, 7) and Fraction(28, -16) == Fraction(-7, 4) and Fraction(6+6, 9) == Fraction(4, 3) and Fraction(4*4-1, 5) == Fraction(12, 4) and Fraction(2*26+3, 5) == Fraction(26+7, 3)
    assert Fraction(-15, 24) == Fraction(-5, 8) and Fraction(30, -25) == Fraction(-6, 5) and Fraction(22-7, 6) == Fraction(5, 2) and Fraction(3*4+2, 7) == Fraction(10, 5) and Fraction(3*8+1, 5) == Fraction(2*8+4, 4)
    # Buoi 2 c12 & c14 checks
    assert 5*21 == 3*35 and 35-21 == 14 and 2*20-12 == 28 and 16+24+30 == 70 and 2*15+20-25 == 25
    assert 7*20 == 4*35 and 35-20 == 15 and 2*24-20 == 28 and 12+16+24 == 52 and 2*10+25-15 == 30
    assert 6*40 == 5*48 and 48-40 == 8 and 2*20-15 == 25 and 12+30+20 == 62 and 2*16+12-20 == 24
    assert 8*20 == 5*32 and 32-20 == 12 and 2*30-24 == 36 and 16+12+30 == 58 and 2*15+9-12 == 27
    # Buoi 2 c14 DTSBN checks
    assert (11-1)/2 == (17-2)/3 == (23-3)/4 == 5 and 2*11 + 3*17 - 23 == 50
    assert (14-2)/3 == (19-3)/4 == (24-4)/5 == 4 and 2*14 + 19 - 24 == 23
    assert (11+1)/2 == (16+2)/3 == (21+3)/4 == 6 and 3*11 - 16 + 2*21 == 59
    assert (19-1)/3 == (22+2)/4 == (33-3)/5 == 6 and 2*19 + 22 - 33 == 27
    print("ALL LOP7 BUOI 2 (TI LE THUC & DTSBN) CHECKS PASSED 100%!")
    compile_session(2, BUOI_2)
