# -*- coding: utf-8 -*-
import os
import subprocess
import pymupdf
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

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
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
'''

def build_session_tex(buoi_num, c11_title, c12_title, codes_data, dk11=6, dk12a=5, dk12b=6, dk13=10, dk14=7):
    parts = [PREAMBLE, rf"\fancyfoot[C]{{\small\textbf{{TOÁN 7 - TUẦN 14 - BUỔI {buoi_num}}}}}" + "\n"]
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
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qtext} \\shortans{{{qans}}}\\par\\vspace{{1.0mm}}\n")
        c11 = d["c11"]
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
\oBaiTap[{dk11}]{{e)}}{{{c11[4][0]}}} & \oBaiTap[{dk11}]{{f)}}{{{c11[5][0]}}} \\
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

\noindent\textbf{{Câu 12 (2,0 điểm). {c12_title}}}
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

def build_dap_an_md(buoi_num, topic, codes_data):
    lines = [
        f"# ĐÁP ÁN & BAREM THANG ĐIỂM -- TOÁN 7 TUẦN 14 BUỔI {buoi_num:02d}",
        f"## Chủ đề: {topic}",
        "",
        "## A. BẢNG ĐÁP ÁN TRẢ LỜI NGẮN (2,5 điểm -- 0,25đ/câu)",
        "",
        "| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 | Mã đề 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ]
    for qi in range(10):
        row = [f"**Câu {qi+1}**"] + [f"${d['short'][qi][1]}$" for d in codes_data]
        lines.append("| " + " | ".join(row) + " |")
    lines.extend(["", "---", "", "## B. HƯỚNG DẪN CHẤM TỰ LUẬN (7,5 điểm)", ""])
    for d in codes_data:
        lines.append(f"### MÃ ĐỀ: {d['code']}")
        lines.append("**Câu 11 (3,0 điểm -- 0,5đ/ý):**")
        for lbl, (_, sol) in zip(["a)", "b)", "c)", "d)", "e)", "f)"], d["c11"]):
            lines.append(f"- **{lbl}** {sol}")
        lines.append("")
        lines.append("**Câu 12 (2,0 điểm -- 0,5đ/ý):**")
        for lbl, (_, sol) in zip(["a)", "b)", "c)", "d)"], d["c12"]):
            lines.append(f"- **{lbl}** {sol}")
        lines.append("")
        lines.append(f"**Câu 13 (2,0 điểm):** {d['c13_sol']}")
        lines.append("")
        lines.append(f"**Câu 14 (0,5 điểm):** {d['c14_sol']}")
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)

# =============================================================================
# TOÁN 7 - BUỔI 01: BIỂU ĐỒ HÌNH QUẠT TRÒN & CHUYÊN SÂU TỈ LỆ THỨC (x-a)/b = c/d
# =============================================================================
B1_DATA = [
    {
        "code": "101",
        "short": [
            (r"Tìm $x$ biết $\dfrac{x}{6} = \dfrac{5}{3}$:", "10"),
            (r"Tìm $x$ biết $\dfrac{x}{-4} = \dfrac{9}{6}$:", "-6"),
            (r"Tìm $x$ biết $\dfrac{x - 1}{4} = \dfrac{3}{2}$:", "7"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{3}$ và $x + y = 25$. Giá trị của $x$ là:", "10"),
            (r"Từ đẳng thức $2 \cdot 9 = 3 \cdot 6$, giá trị của tỉ số $\dfrac{2}{3}$ bằng:", r"\dfrac{6}{9}"),
            (r"Tìm $x$ biết $\dfrac{15}{x} = \dfrac{3}{4}$:", "20"),
            (r"Tìm số dương $x$ biết $\dfrac{x}{4} = \dfrac{9}{x}$:", "6"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{5}$ và $y - x = 8$. Giá trị của $y$ là:", "20"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4}$ và $x + y + z = 27$. Giá trị của $z$ là:", "12"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 40^\circ$. Số đo $\widehat{B}$ là:", r"70^\circ"),
        ],
        "c11": [
            (r"$\dfrac{x - 2}{5} = \dfrac{3}{5}$", r"$x - 2 = 3 \Rightarrow \mathbf{x = 5}$"),
            (r"$\dfrac{x + 3}{4} = \dfrac{5}{2}$", r"$x + 3 = 10 \Rightarrow \mathbf{x = 7}$"),
            (r"$\dfrac{x - 5}{6} = \dfrac{-2}{3}$", r"$x - 5 = -4 \Rightarrow \mathbf{x = 1}$"),
            (r"$\dfrac{x + 1}{-8} = \dfrac{3}{4}$", r"$x + 1 = -6 \Rightarrow \mathbf{x = -7}$"),
            (r"$\dfrac{2x - 1}{3} = \dfrac{5}{3}$", r"$2x - 1 = 5 \Rightarrow 2x = 6 \Rightarrow \mathbf{x = 3}$"),
            (r"$\dfrac{3x + 2}{5} = \dfrac{-4}{5}$", r"$3x + 2 = -4 \Rightarrow 3x = -6 \Rightarrow \mathbf{x = -2}$"),
        ],
        "c12": [
            (r"$\dfrac{2x - 3}{4} = \dfrac{5}{2}$", r"$2x - 3 = 10 \Rightarrow 2x = 13 \Rightarrow \mathbf{x = \dfrac{13}{2}}$"),
            (r"$\dfrac{x - 1}{3} = \dfrac{27}{x - 1}$", r"$(x - 1)^2 = 81 \Rightarrow x - 1 = \pm 9 \Rightarrow \mathbf{x \in \{10; -8\}}$"),
            (r"$\dfrac{|x - 2|}{5} = \dfrac{3}{5}$", r"$|x - 2| = 3 \Rightarrow \mathbf{x \in \{5; -1\}}$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{5}$ và $y - x = 12$", r"$\dfrac{x}{3} = \dfrac{y}{5} = \dfrac{y - x}{5 - 3} = 6 \Rightarrow \mathbf{x = 18, y = 30}$"),
        ],
        "c13_stem": r"Cho tam giác $ABC$ cân tại $A$ ($AB = AC$). Kẻ tia phân giác $AD$ của góc $\widehat{BAC}$ ($D \in BC$).",
        "c13_a": r"Chứng minh rằng $\triangle ABD = \triangle ACD$.",
        "c13_b": r"Chứng minh rằng $AD \perp BC$ và $AD$ là đường trung trực của đoạn thẳng $BC$.",
        "c13_sol": r"a) Xét $\triangle ABD$ và $\triangle ACD$: $AB = AC$ (gt), $\widehat{BAD} = \widehat{CAD}$ (gt), $AD$ chung $\Rightarrow \triangle ABD = \triangle ACD$ (c.g.c) *(1,0đ)*. b) Suy ra $DB = DC$ và $\widehat{ADB} = \widehat{ADC}$. Vì $\widehat{ADB} + \widehat{ADC} = 180^\circ$ (kề bù) nên $\widehat{ADB} = \widehat{ADC} = 90^\circ \Rightarrow AD \perp BC$ tại trung điểm $D$ của $BC$, do đó $AD$ là đường trung trực của $BC$ *(1,0đ)*.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ (với giả thiết các tỉ số đều có nghĩa). Chứng minh rằng $\dfrac{2a + 3b}{2a - 3b} = \dfrac{2c + 3d}{2c - 3d}$.",
        "c14_sol": r"Đặt $\dfrac{a}{b} = \dfrac{c}{d} = k \Rightarrow a = bk, c = dk$. Khi đó $\text{VT} = \dfrac{b(2k+3)}{b(2k-3)} = \dfrac{2k+3}{2k-3}$ và $\text{VP} = \dfrac{d(2k+3)}{d(2k-3)} = \dfrac{2k+3}{2k-3} \Rightarrow \text{VT} = \text{VP}$ (đpcm).",
    },
    {
        "code": "102",
        "short": [
            (r"Tìm $x$ biết $\dfrac{x}{8} = \dfrac{3}{4}$:", "6"),
            (r"Tìm $x$ biết $\dfrac{x}{-6} = \dfrac{10}{12}$:", "-5"),
            (r"Tìm $x$ biết $\dfrac{x - 2}{6} = \dfrac{2}{3}$:", "6"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{4}$ và $x + y = 28$. Giá trị của $x$ là:", "12"),
            (r"Từ đẳng thức $4 \cdot 6 = 3 \cdot 8$, giá trị của tỉ số $\dfrac{4}{3}$ bằng:", r"\dfrac{8}{6}"),
            (r"Tìm $x$ biết $\dfrac{12}{x} = \dfrac{4}{5}$:", "15"),
            (r"Tìm số dương $x$ biết $\dfrac{x}{4} = \dfrac{16}{x}$:", "8"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{5}$ và $y - x = 9$. Giá trị của $y$ là:", "15"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{5}$ và $x + y + z = 30$. Giá trị của $z$ là:", "15"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 50^\circ$. Số đo $\widehat{B}$ là:", r"65^\circ"),
        ],
        "c11": [
            (r"$\dfrac{x - 3}{7} = \dfrac{4}{7}$", r"$x - 3 = 4 \Rightarrow \mathbf{x = 7}$"),
            (r"$\dfrac{x + 4}{6} = \dfrac{3}{2}$", r"$x + 4 = 9 \Rightarrow \mathbf{x = 5}$"),
            (r"$\dfrac{x - 4}{8} = \dfrac{-3}{4}$", r"$x - 4 = -6 \Rightarrow \mathbf{x = -2}$"),
            (r"$\dfrac{x + 2}{-9} = \dfrac{2}{3}$", r"$x + 2 = -6 \Rightarrow \mathbf{x = -8}$"),
            (r"$\dfrac{2x - 3}{5} = \dfrac{7}{5}$", r"$2x - 3 = 7 \Rightarrow 2x = 10 \Rightarrow \mathbf{x = 5}$"),
            (r"$\dfrac{3x + 5}{4} = \dfrac{-7}{4}$", r"$3x + 5 = -7 \Rightarrow 3x = -12 \Rightarrow \mathbf{x = -4}$"),
        ],
        "c12": [
            (r"$\dfrac{2x - 1}{6} = \dfrac{5}{3}$", r"$2x - 1 = 10 \Rightarrow 2x = 11 \Rightarrow \mathbf{x = \dfrac{11}{2}}$"),
            (r"$\dfrac{x - 2}{4} = \dfrac{16}{x - 2}$", r"$(x - 2)^2 = 64 \Rightarrow x - 2 = \pm 8 \Rightarrow \mathbf{x \in \{10; -6\}}$"),
            (r"$\dfrac{|x - 3|}{4} = \dfrac{5}{4}$", r"$|x - 3| = 5 \Rightarrow \mathbf{x \in \{8; -2\}}$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5}$ và $y - x = 15$", r"$\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{y - x}{5 - 2} = 5 \Rightarrow \mathbf{x = 10, y = 25}$"),
        ],
        "c13_stem": r"Cho tam giác $MNP$ cân tại $M$ ($MN = MP$). Kẻ tia phân giác $MI$ của góc $\widehat{NMP}$ ($I \in NP$).",
        "c13_a": r"Chứng minh rằng $\triangle MNI = \triangle MPI$.",
        "c13_b": r"Chứng minh rằng $MI \perp NP$ và $MI$ là đường trung trực của đoạn thẳng $NP$.",
        "c13_sol": r"a) $\triangle MNI = \triangle MPI$ (c.g.c) vì $MN = MP$, $\widehat{NMI} = \widehat{PMI}$, $MI$ chung *(1,0đ)*. b) Suy ra $IN = IP$ và $\widehat{MIN} = \widehat{MIP} = 90^\circ \Rightarrow MI \perp NP$ tại trung điểm $I$ của $NP \Rightarrow MI$ là trung trực của $NP$ *(1,0đ)*.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ (với giả thiết các tỉ số đều có nghĩa). Chứng minh rằng $\dfrac{3a + 2b}{3a - 2b} = \dfrac{3c + 2d}{3c - 2d}$.",
        "c14_sol": r"Đặt $\dfrac{a}{b} = \dfrac{c}{d} = k \Rightarrow a = bk, c = dk$. Hai vế đều rút gọn thành $\dfrac{3k+2}{3k-2}$ (đpcm).",
    },
    {
        "code": "103",
        "short": [
            (r"Tìm $x$ biết $\dfrac{x}{9} = \dfrac{4}{3}$:", "12"),
            (r"Tìm $x$ biết $\dfrac{x}{-8} = \dfrac{5}{4}$:", "-10"),
            (r"Tìm $x$ biết $\dfrac{x - 3}{8} = \dfrac{3}{4}$:", "9"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{5}$ và $x + y = 36$. Giá trị của $x$ là:", "16"),
            (r"Từ đẳng thức $5 \cdot 8 = 4 \cdot 10$, giá trị của tỉ số $\dfrac{5}{4}$ bằng:", r"\dfrac{10}{8}"),
            (r"Tìm $x$ biết $\dfrac{18}{x} = \dfrac{6}{7}$:", "21"),
            (r"Tìm số dương $x$ biết $\dfrac{x}{3} = \dfrac{27}{x}$:", "9"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{7}$ và $y - x = 12$. Giá trị của $y$ là:", "21"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 24$. Giá trị của $z$ là:", "10"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 60^\circ$. Số đo $\widehat{B}$ là:", r"60^\circ"),
        ],
        "c11": [
            (r"$\dfrac{x - 4}{9} = \dfrac{5}{9}$", r"$x - 4 = 5 \Rightarrow \mathbf{x = 9}$"),
            (r"$\dfrac{x + 5}{8} = \dfrac{3}{2}$", r"$x + 5 = 12 \Rightarrow \mathbf{x = 7}$"),
            (r"$\dfrac{x - 6}{10} = \dfrac{-4}{5}$", r"$x - 6 = -8 \Rightarrow \mathbf{x = -2}$"),
            (r"$\dfrac{x + 3}{-6} = \dfrac{5}{3}$", r"$x + 3 = -10 \Rightarrow \mathbf{x = -13}$"),
            (r"$\dfrac{2x - 5}{7} = \dfrac{9}{7}$", r"$2x - 5 = 9 \Rightarrow 2x = 14 \Rightarrow \mathbf{x = 7}$"),
            (r"$\dfrac{3x + 4}{5} = \dfrac{-8}{5}$", r"$3x + 4 = -8 \Rightarrow 3x = -12 \Rightarrow \mathbf{x = -4}$"),
        ],
        "c12": [
            (r"$\dfrac{2x - 5}{8} = \dfrac{3}{4}$", r"$2x - 5 = 6 \Rightarrow 2x = 11 \Rightarrow \mathbf{x = \dfrac{11}{2}}$"),
            (r"$\dfrac{x - 3}{4} = \dfrac{9}{x - 3}$", r"$(x - 3)^2 = 36 \Rightarrow x - 3 = \pm 6 \Rightarrow \mathbf{x \in \{9; -3\}}$"),
            (r"$\dfrac{|x - 4|}{3} = \dfrac{7}{3}$", r"$|x - 4| = 7 \Rightarrow \mathbf{x \in \{11; -3\}}$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{7}$ và $y - x = 16$", r"$\dfrac{x}{3} = \dfrac{y}{7} = \dfrac{y - x}{7 - 3} = 4 \Rightarrow \mathbf{x = 12, y = 28}$"),
        ],
        "c13_stem": r"Cho tam giác $DEF$ cân tại $D$ ($DE = DF$). Kẻ tia phân giác $DH$ của góc $\widehat{EDF}$ ($H \in EF$).",
        "c13_a": r"Chứng minh rằng $\triangle DEH = \triangle DFH$.",
        "c13_b": r"Chứng minh rằng $DH \perp EF$ và $DH$ là đường trung trực của đoạn thẳng $EF$.",
        "c13_sol": r"a) $\triangle DEH = \triangle DFH$ (c.g.c) *(1,0đ)*. b) $HE = HF$ và $\widehat{DHE} = \widehat{DHF} = 90^\circ \Rightarrow DH \perp EF$ tại trung điểm $H$ nên $DH$ là trung trực của $EF$ *(1,0đ)*.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ (với giả thiết các tỉ số đều có nghĩa). Chứng minh rằng $\dfrac{4a + b}{4a - b} = \dfrac{4c + d}{4c - d}$.",
        "c14_sol": r"Đặt $\dfrac{a}{b} = \dfrac{c}{d} = k \Rightarrow a = bk, c = dk$. Hai vế đều bằng $\dfrac{4k+1}{4k-1}$ (đpcm).",
    },
    {
        "code": "104",
        "short": [
            (r"Tìm $x$ biết $\dfrac{x}{10} = \dfrac{7}{5}$:", "14"),
            (r"Tìm $x$ biết $\dfrac{x}{-9} = \dfrac{4}{3}$:", "-12"),
            (r"Tìm $x$ biết $\dfrac{x - 4}{6} = \dfrac{5}{3}$:", "14"),
            (r"Cho $\dfrac{x}{5} = \dfrac{y}{6}$ và $x + y = 44$. Giá trị của $x$ là:", "20"),
            (r"Từ đẳng thức $3 \cdot 10 = 5 \cdot 6$, giá trị của tỉ số $\dfrac{3}{5}$ bằng:", r"\dfrac{6}{10}"),
            (r"Tìm $x$ biết $\dfrac{20}{x} = \dfrac{5}{6}$:", "24"),
            (r"Tìm số dương $x$ biết $\dfrac{x}{5} = \dfrac{20}{x}$:", "10"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{7}$ và $y - x = 15$. Giá trị của $y$ là:", "35"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 33$. Giá trị của $z$ là:", "15"),
            (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 80^\circ$. Số đo $\widehat{B}$ là:", r"50^\circ"),
        ],
        "c11": [
            (r"$\dfrac{x - 5}{8} = \dfrac{3}{8}$", r"$x - 5 = 3 \Rightarrow \mathbf{x = 8}$"),
            (r"$\dfrac{x + 6}{10} = \dfrac{4}{5}$", r"$x + 6 = 8 \Rightarrow \mathbf{x = 2}$"),
            (r"$\dfrac{x - 7}{9} = \dfrac{-2}{3}$", r"$x - 7 = -6 \Rightarrow \mathbf{x = 1}$"),
            (r"$\dfrac{x + 4}{-10} = \dfrac{3}{5}$", r"$x + 4 = -6 \Rightarrow \mathbf{x = -10}$"),
            (r"$\dfrac{2x - 7}{9} = \dfrac{5}{9}$", r"$2x - 7 = 5 \Rightarrow 2x = 12 \Rightarrow \mathbf{x = 6}$"),
            (r"$\dfrac{3x + 1}{7} = \dfrac{-8}{7}$", r"$3x + 1 = -8 \Rightarrow 3x = -9 \Rightarrow \mathbf{x = -3}$"),
        ],
        "c12": [
            (r"$\dfrac{2x - 7}{6} = \dfrac{1}{2}$", r"$2x - 7 = 3 \Rightarrow 2x = 10 \Rightarrow \mathbf{x = 5}$"),
            (r"$\dfrac{x - 4}{5} = \dfrac{5}{x - 4}$", r"$(x - 4)^2 = 25 \Rightarrow x - 4 = \pm 5 \Rightarrow \mathbf{x \in \{9; -1\}}$"),
            (r"$\dfrac{|x - 5|}{7} = \dfrac{2}{7}$", r"$|x - 5| = 2 \Rightarrow \mathbf{x \in \{7; 3\}}$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{7}$ và $y - x = 18$", r"$\dfrac{x}{4} = \dfrac{y}{7} = \dfrac{y - x}{7 - 4} = 6 \Rightarrow \mathbf{x = 24, y = 42}$"),
        ],
        "c13_stem": r"Cho tam giác $PQR$ cân tại $P$ ($PQ = PR$). Kẻ tia phân giác $PK$ của góc $\widehat{QPR}$ ($K \in QR$).",
        "c13_a": r"Chứng minh rằng $\triangle PQK = \triangle PRK$.",
        "c13_b": r"Chứng minh rằng $PK \perp QR$ và $PK$ là đường trung trực của đoạn thẳng $QR$.",
        "c13_sol": r"a) $\triangle PQK = \triangle PRK$ (c.g.c) *(1,0đ)*. b) $KQ = KR$ và $\widehat{PKQ} = \widehat{PKR} = 90^\circ \Rightarrow PK$ là trung trực của $QR$ *(1,0đ)*.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ (với giả thiết các tỉ số đều có nghĩa). Chứng minh rằng $\dfrac{5a + 2b}{5a - 2b} = \dfrac{5c + 2d}{5c - 2d}$.",
        "c14_sol": r"Đặt $\dfrac{a}{b} = \dfrac{c}{d} = k \Rightarrow a = bk, c = dk$. Hai vế đều bằng $\dfrac{5k+2}{5k-2}$ (đpcm).",
    },
]

# =============================================================================
# TOÁN 7 - BUỔI 02: BIỂU ĐỒ ĐOẠN THẲNG & TỔNG ÔN HK1
# =============================================================================
B2_DATA = [
    {
        "code": "101",
        "short": [
            (r"Giá trị của $\sqrt{64} - \sqrt{25}$ là:", "3"),
            (r"Giá trị của $|-3{,}5| + |1{,}5|$ là:", "5"),
            (r"Kết quả của $\left(-\dfrac{1}{2}\right)^3 \cdot 8$ là:", "-1"),
            (r"Tìm $x$ biết $\dfrac{x - 1}{3} = \dfrac{4}{3}$:", "5"),
            (r"Doanh thu tăng từ $40$ triệu lên $50$ triệu là tăng bao nhiêu $\%$?", r"25\%"),
            (r"Nhiệt độ 4 ngày là $22^\circ, 25^\circ, 21^\circ, 24^\circ\text{C}$. Cao nhất là:", r"25^\circ\text{C}"),
            (r"Nhiệt độ 4 ngày trên có hiệu cao nhất và thấp nhất là:", r"4^\circ\text{C}"),
            (r"$\triangle ABC$ vuông cân tại $A$. Số đo $\widehat{C}$ là:", r"45^\circ"),
            (r"Điểm $M$ thuộc trung trực của $AB$, biết $MA = 7\text{ cm}$. Độ dài $MB$ là:", r"7\text{ cm}"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{5}$ và $x + y = 21$. Giá trị của $y$ là:", "15"),
        ],
        "c11": [
            (r"$\dfrac{3}{5} + \dfrac{7}{4} + \dfrac{2}{5} - \dfrac{3}{4}$", r"$(\frac{3}{5}+\frac{2}{5})+(\frac{7}{4}-\frac{3}{4}) = 1 + 1 = \mathbf{2}$"),
            (r"$\dfrac{5}{7} \cdot \dfrac{11}{3} - \dfrac{5}{7} \cdot \dfrac{4}{3}$", r"$\frac{5}{7} \cdot (\frac{11}{3}-\frac{4}{3}) = \frac{5}{7} \cdot \frac{7}{3} = \mathbf{\dfrac{5}{3}}$"),
            (r"$\sqrt{49} + |-3| - 2^3$", r"$7 + 3 - 8 = \mathbf{2}$"),
            (r"$\left(\dfrac{1}{2}\right)^2 \cdot 12 - \sqrt{25} : 5$", r"$\frac{1}{4}\cdot 12 - 5:5 = 3 - 1 = \mathbf{2}$"),
            (r"$\dfrac{3}{4} \cdot 15{,}5 - \dfrac{3}{4} \cdot 3{,}5$", r"$\frac{3}{4}\cdot 12 = \mathbf{9}$"),
            (r"$|-2{,}4| + \sqrt{0{,}36} - (-3)^2$", r"$2{,}4 + 0{,}6 - 9 = \mathbf{-6}$"),
        ],
        "c12": [
            (r"$\dfrac{x - 3}{4} = \dfrac{5}{2}$", r"$x - 3 = 10 \Rightarrow \mathbf{x = 13}$"),
            (r"$|x - 1| = 4$", r"$x - 1 = \pm 4 \Rightarrow \mathbf{x \in \{5; -3\}}$"),
            (r"$(x + 2)^2 = 9$", r"$x + 2 = \pm 3 \Rightarrow \mathbf{x \in \{1; -5\}}$"),
            (r"$\dfrac{2x + 1}{3} = \dfrac{7}{3}$", r"$2x + 1 = 7 \Rightarrow \mathbf{x = 3}$"),
        ],
        "c13_stem": r"Lượng mưa trung bình (đơn vị: mm) tại một địa phương trong 4 tháng đầu năm lần lượt là: Tháng 1: $20\text{ mm}$; Tháng 2: $30\text{ mm}$; Tháng 3: $50\text{ mm}$; Tháng 4: $100\text{ mm}$.",
        "c13_a": r"Tính tổng lượng mưa và lượng mưa trung bình mỗi tháng trong 4 tháng đó.",
        "c13_b": r"Tính tỉ số phần trăm lượng mưa của Tháng 4 so với tổng lượng mưa cả 4 tháng và nhận xét xu thế lượng mưa từ Tháng 1 đến Tháng 4.",
        "c13_sol": r"a) Tổng: $20 + 30 + 50 + 100 = \mathbf{200\text{ mm}}$ *(0,5đ)*; Trung bình: $200 : 4 = \mathbf{50\text{ mm}}$ *(0,5đ)*. b) Tỉ lệ Tháng 4: $\frac{100}{200}\cdot 100\% = \mathbf{50\%}$ *(0,5đ)*; Xu thế: lượng mưa **tăng liên tục** từ Tháng 1 đến Tháng 4 *(0,5đ)*.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = |x - 2| + |x - 7| + 3$.",
        "c14_sol": r"$P = |x - 2| + |7 - x| + 3 \ge |(x - 2) + (7 - x)| + 3 = 5 + 3 = \mathbf{8}$. Dấu ``$=$'' xảy ra $\Leftrightarrow (x - 2)(7 - x) \ge 0 \Leftrightarrow \mathbf{2 \le x \le 7}$.",
    },
    {
        "code": "102",
        "short": [
            (r"Giá trị của $\sqrt{81} - \sqrt{36}$ là:", "3"),
            (r"Giá trị của $|-4{,}5| + |2{,}5|$ là:", "7"),
            (r"Kết quả của $\left(-\dfrac{1}{3}\right)^2 \cdot 18$ là:", "2"),
            (r"Tìm $x$ biết $\dfrac{x - 2}{5} = \dfrac{3}{5}$:", "5"),
            (r"Doanh thu tăng từ $50$ triệu lên $60$ triệu là tăng bao nhiêu $\%$?", r"20\%"),
            (r"Nhiệt độ 4 ngày là $19^\circ, 23^\circ, 20^\circ, 26^\circ\text{C}$. Cao nhất là:", r"26^\circ\text{C}"),
            (r"Nhiệt độ 4 ngày trên có hiệu cao nhất và thấp nhất là:", r"7^\circ\text{C}"),
            (r"$\triangle MNP$ vuông cân tại $M$. Số đo $\widehat{N}$ là:", r"45^\circ"),
            (r"Điểm $K$ thuộc trung trực của $CD$, biết $KC = 9\text{ cm}$. Độ dài $KD$ là:", r"9\text{ cm}"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{4}$ và $x + y = 35$. Giá trị của $y$ là:", "20"),
        ],
        "c11": [
            (r"$\dfrac{4}{7} + \dfrac{9}{5} + \dfrac{3}{7} - \dfrac{4}{5}$", r"$1 + 1 = \mathbf{2}$"),
            (r"$\dfrac{4}{9} \cdot \dfrac{13}{2} - \dfrac{4}{9} \cdot \dfrac{4}{2}$", r"$\frac{4}{9}\cdot \frac{9}{2} = \mathbf{2}$"),
            (r"$\sqrt{64} + |-5| - 3^2$", r"$8 + 5 - 9 = \mathbf{4}$"),
            (r"$\left(\dfrac{1}{3}\right)^2 \cdot 18 - \sqrt{36} : 3$", r"$2 - 2 = \mathbf{0}$"),
            (r"$\dfrac{2}{5} \cdot 17{,}5 - \dfrac{2}{5} \cdot 2{,}5$", r"$\frac{2}{5}\cdot 15 = \mathbf{6}$"),
            (r"$|-3{,}2| + \sqrt{0{,}64} - (-2)^3$", r"$3{,}2 + 0{,}8 + 8 = \mathbf{12}$"),
        ],
        "c12": [
            (r"$\dfrac{x - 4}{6} = \dfrac{3}{2}$", r"$x - 4 = 9 \Rightarrow \mathbf{x = 13}$"),
            (r"$|x - 2| = 5$", r"$x - 2 = \pm 5 \Rightarrow \mathbf{x \in \{7; -3\}}$"),
            (r"$(x + 1)^2 = 16$", r"$x + 1 = \pm 4 \Rightarrow \mathbf{x \in \{3; -5\}}$"),
            (r"$\dfrac{2x + 3}{5} = \dfrac{9}{5}$", r"$2x + 3 = 9 \Rightarrow \mathbf{x = 3}$"),
        ],
        "c13_stem": r"Lượng mưa trung bình (đơn vị: mm) tại một địa phương trong 4 tháng đầu năm lần lượt là: Tháng 1: $25\text{ mm}$; Tháng 2: $45\text{ mm}$; Tháng 3: $80\text{ mm}$; Tháng 4: $100\text{ mm}$.",
        "c13_a": r"Tính tổng lượng mưa và lượng mưa trung bình mỗi tháng trong 4 tháng đó.",
        "c13_b": r"Tính tỉ số phần trăm lượng mưa của Tháng 4 so với tổng lượng mưa cả 4 tháng và nhận xét xu thế lượng mưa từ Tháng 1 đến Tháng 4.",
        "c13_sol": r"a) Tổng: $25 + 45 + 80 + 100 = \mathbf{250\text{ mm}}$ *(0,5đ)*; Trung bình: $250 : 4 = \mathbf{62{,}5\text{ mm}}$ *(0,5đ)*. b) Tỉ lệ Tháng 4: $\frac{100}{250}\cdot 100\% = \mathbf{40\%}$ *(0,5đ)*; Xu thế tăng liên tục *(0,5đ)*.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = |x - 3| + |x - 9| + 4$.",
        "c14_sol": r"$P = |x - 3| + |9 - x| + 4 \ge |(x - 3) + (9 - x)| + 4 = 6 + 4 = \mathbf{10}$. Dấu ``$=$'' xảy ra $\Leftrightarrow \mathbf{3 \le x \le 9}$.",
    },
    {
        "code": "103",
        "short": [
            (r"Giá trị của $\sqrt{100} - \sqrt{49}$ là:", "3"),
            (r"Giá trị của $|-5{,}5| + |3{,}5|$ là:", "9"),
            (r"Kết quả của $\left(-\dfrac{1}{2}\right)^2 \cdot 12$ là:", "3"),
            (r"Tìm $x$ biết $\dfrac{x - 3}{4} = \dfrac{5}{4}$:", "8"),
            (r"Doanh thu tăng từ $80$ triệu lên $100$ triệu là tăng bao nhiêu $\%$?", r"25\%"),
            (r"Nhiệt độ 4 ngày là $18^\circ, 22^\circ, 27^\circ, 24^\circ\text{C}$. Cao nhất là:", r"27^\circ\text{C}"),
            (r"Nhiệt độ 4 ngày trên có hiệu cao nhất và thấp nhất là:", r"9^\circ\text{C}"),
            (r"$\triangle DEF$ vuông cân tại $D$. Số đo $\widehat{E}$ là:", r"45^\circ"),
            (r"Điểm $I$ thuộc trung trực của $EF$, biết $IE = 11\text{ cm}$. Độ dài $IF$ là:", r"11\text{ cm}"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{3}$ và $x + y = 40$. Giá trị của $y$ là:", "24"),
        ],
        "c11": [
            (r"$\dfrac{5}{8} + \dfrac{7}{3} + \dfrac{3}{8} - \dfrac{4}{3}$", r"$1 + 1 = \mathbf{2}$"),
            (r"$\dfrac{3}{5} \cdot \dfrac{14}{4} - \dfrac{3}{5} \cdot \dfrac{4}{4}$", r"$\frac{3}{5}\cdot \frac{10}{4} = \mathbf{\dfrac{3}{2}}$"),
            (r"$\sqrt{81} + |-4| - 2^3$", r"$9 + 4 - 8 = \mathbf{5}$"),
            (r"$\left(\dfrac{1}{2}\right)^3 \cdot 24 - \sqrt{49} : 7$", r"$3 - 1 = \mathbf{2}$"),
            (r"$\dfrac{4}{7} \cdot 18{,}5 - \dfrac{4}{7} \cdot 4{,}5$", r"$\frac{4}{7}\cdot 14 = \mathbf{8}$"),
            (r"$|-4{,}3| + \sqrt{0{,}49} - (-2)^2$", r"$4{,}3 + 0{,}7 - 4 = \mathbf{1}$"),
        ],
        "c12": [
            (r"$\dfrac{x - 5}{8} = \dfrac{3}{4}$", r"$x - 5 = 6 \Rightarrow \mathbf{x = 11}$"),
            (r"$|x - 3| = 6$", r"$x - 3 = \pm 6 \Rightarrow \mathbf{x \in \{9; -3\}}$"),
            (r"$(x + 3)^2 = 25$", r"$x + 3 = \pm 5 \Rightarrow \mathbf{x \in \{2; -8\}}$"),
            (r"$\dfrac{2x + 5}{7} = \dfrac{11}{7}$", r"$2x + 5 = 11 \Rightarrow \mathbf{x = 3}$"),
        ],
        "c13_stem": r"Lượng mưa trung bình (đơn vị: mm) tại một địa phương trong 4 tháng đầu năm lần lượt là: Tháng 1: $30\text{ mm}$; Tháng 2: $50\text{ mm}$; Tháng 3: $100\text{ mm}$; Tháng 4: $120\text{ mm}$.",
        "c13_a": r"Tính tổng lượng mưa và lượng mưa trung bình mỗi tháng trong 4 tháng đó.",
        "c13_b": r"Tính tỉ số phần trăm lượng mưa của Tháng 4 so với tổng lượng mưa cả 4 tháng và nhận xét xu thế lượng mưa từ Tháng 1 đến Tháng 4.",
        "c13_sol": r"a) Tổng: $30 + 50 + 100 + 120 = \mathbf{300\text{ mm}}$ *(0,5đ)*; Trung bình: $300 : 4 = \mathbf{75\text{ mm}}$ *(0,5đ)*. b) Tỉ lệ Tháng 4: $\frac{120}{300}\cdot 100\% = \mathbf{40\%}$ *(0,5đ)*; Xu thế tăng liên tục *(0,5đ)*.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = |x - 1| + |x - 8| + 5$.",
        "c14_sol": r"$P = |x - 1| + |8 - x| + 5 \ge 7 + 5 = \mathbf{12}$. Dấu ``$=$'' xảy ra $\Leftrightarrow \mathbf{1 \le x \le 8}$.",
    },
    {
        "code": "104",
        "short": [
            (r"Giá trị của $\sqrt{121} - \sqrt{64}$ là:", "3"),
            (r"Giá trị của $|-6{,}5| + |1{,}5|$ là:", "8"),
            (r"Kết quả của $\left(-\dfrac{1}{3}\right)^3 \cdot 27$ là:", "-1"),
            (r"Tìm $x$ biết $\dfrac{x - 4}{7} = \dfrac{2}{7}$:", "6"),
            (r"Doanh thu tăng từ $100$ triệu lên $130$ triệu là tăng bao nhiêu $\%$?", r"30\%"),
            (r"Nhiệt độ 4 ngày là $20^\circ, 24^\circ, 29^\circ, 25^\circ\text{C}$. Cao nhất là:", r"29^\circ\text{C}"),
            (r"Nhiệt độ 4 ngày trên có hiệu cao nhất và thấp nhất là:", r"9^\circ\text{C}"),
            (r"$\triangle PQR$ vuông cân tại $P$. Số đo $\widehat{Q}$ là:", r"45^\circ"),
            (r"Điểm $O$ thuộc trung trực của $MN$, biết $OM = 13\text{ cm}$. Độ dài $ON$ là:", r"13\text{ cm}"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{5}$ và $x + y = 45$. Giá trị của $y$ là:", "25"),
        ],
        "c11": [
            (r"$\dfrac{2}{9} + \dfrac{11}{5} + \dfrac{7}{9} - \dfrac{6}{5}$", r"$1 + 1 = \mathbf{2}$"),
            (r"$\dfrac{5}{8} \cdot \dfrac{17}{3} - \dfrac{5}{8} \cdot \dfrac{5}{3}$", r"$\frac{5}{8}\cdot 4 = \mathbf{\dfrac{5}{2}}$"),
            (r"$\sqrt{100} + |-6| - 4^2$", r"$10 + 6 - 16 = \mathbf{0}$"),
            (r"$\left(\dfrac{1}{4}\right)^2 \cdot 32 - \sqrt{64} : 4$", r"$2 - 2 = \mathbf{0}$"),
            (r"$\dfrac{3}{8} \cdot 21{,}5 - \dfrac{3}{8} \cdot 5{,}5$", r"$\frac{3}{8}\cdot 16 = \mathbf{6}$"),
            (r"$|-5{,}1| + \sqrt{0{,}81} - (-3)^2$", r"$5{,}1 + 0{,}9 - 9 = \mathbf{-3}$"),
        ],
        "c12": [
            (r"$\dfrac{x - 6}{10} = \dfrac{4}{5}$", r"$x - 6 = 8 \Rightarrow \mathbf{x = 14}$"),
            (r"$|x - 4| = 7$", r"$x - 4 = \pm 7 \Rightarrow \mathbf{x \in \{11; -3\}}$"),
            (r"$(x + 4)^2 = 36$", r"$x + 4 = \pm 6 \Rightarrow \mathbf{x \in \{2; -10\}}$"),
            (r"$\dfrac{2x + 7}{9} = \dfrac{13}{9}$", r"$2x + 7 = 13 \Rightarrow \mathbf{x = 3}$"),
        ],
        "c13_stem": r"Lượng mưa trung bình (đơn vị: mm) tại một địa phương trong 4 tháng đầu năm lần lượt là: Tháng 1: $40\text{ mm}$; Tháng 2: $60\text{ mm}$; Tháng 3: $100\text{ mm}$; Tháng 4: $200\text{ mm}$.",
        "c13_a": r"Tính tổng lượng mưa và lượng mưa trung bình mỗi tháng trong 4 tháng đó.",
        "c13_b": r"Tính tỉ số phần trăm lượng mưa của Tháng 4 so với tổng lượng mưa cả 4 tháng và nhận xét xu thế lượng mưa từ Tháng 1 đến Tháng 4.",
        "c13_sol": r"a) Tổng: $40 + 60 + 100 + 200 = \mathbf{400\text{ mm}}$ *(0,5đ)*; Trung bình: $400 : 4 = \mathbf{100\text{ mm}}$ *(0,5đ)*. b) Tỉ lệ Tháng 4: $\frac{200}{400}\cdot 100\% = \mathbf{50\%}$ *(0,5đ)*; Xu thế tăng liên tục *(0,5đ)*.",
        "c14_stem": r"Tìm giá trị nhỏ nhất của biểu thức $P = |x - 4| + |x - 10| + 6$.",
        "c14_sol": r"$P = |x - 4| + |10 - x| + 6 \ge 6 + 6 = \mathbf{12}$. Dấu ``$=$'' xảy ra $\Leftrightarrow \mathbf{4 \le x \le 10}$.",
    },
]

def run_session(buoi_num, c11_title, c12_title, topic, data, dk11=6):
    bdir = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    tex_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.tex"
    pdf_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.pdf"
    with open(os.path.join(bdir, tex_name), "w", encoding="utf-8") as f:
        f.write(build_session_tex(buoi_num, c11_title, c12_title, data, dk11=dk11))
    with open(os.path.join(bdir, "DAP_AN_VA_THANG_DIEM.md"), "w", encoding="utf-8") as f:
        f.write(build_dap_an_md(buoi_num, topic, data))
    for _ in (1, 2):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=bdir, capture_output=True, text=True, errors="replace")
    if res.returncode != 0:
        print(f"ERROR LOP7 B{buoi_num}:", res.stdout[-1000:])
    doc = pymupdf.open(os.path.join(bdir, pdf_name))
    print(f"LOP7 Buoi {buoi_num}: {len(doc)} pages (Target: 8)")
    for i in range(min(2, len(doc))):
        pix = doc[i].get_pixmap(dpi=140)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        ys = np.where(np.mean(arr, axis=2) < 250)[0]
        m = ((pix.h - ys[-1]) / 140.0) * 25.4 if len(ys) else 0
        print(f"  Page {i+1}: bottom = {m:.2f} mm")
    doc[0].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t14_lop7_b{buoi_num}_p1.png"))
    doc[1].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t14_lop7_b{buoi_num}_p2.png"))
    doc.close()
    for ext in (".aux", ".log", ".thm"):
        p = os.path.join(bdir, tex_name.replace(".tex", ext))
        if os.path.exists(p): os.remove(p)

if __name__ == "__main__":
    run_session(1, r"Tìm $x$ (dạng tỉ lệ thức):", r"Tìm $x$ (và $y$), biết:", "Chuyên sâu Tỉ lệ thức, Dãy tỉ số bằng nhau & Tam giác cân", B1_DATA, dk11=5)
    run_session(2, r"Thực hiện phép tính (hợp lý nếu có thể):", r"Tìm $x$, biết:", "Biểu đồ đoạn thẳng & Tổng ôn Cuối Học Kỳ I", B2_DATA)
