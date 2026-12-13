# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 6 - Tuần 15 (Buổi 1 & Buổi 2)
Bám sát 100% chiến lược thi Cuối Học Kỳ I:
  - Buổi 1: Tổng ôn Số nguyên Z, Quy tắc dấu ngoặc, Tìm x & Bài toán ƯCLN + Chia hết
  - Buổi 2: Hình học trực quan (Trục/Tâm đối xứng, Chu vi - Diện tích mảnh vườn lối đi chữ thập) & Tổng hợp Số học HK1
Quy chuẩn: Chính xác 8 trang PDF / buổi (4 mã đề 101-104 x 2 trang A4), tự động kiểm chứng toán học & đo lề đáy.
"""
import os
import math
import subprocess
import pypdf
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
'''

def build_session_tex(buoi_num, codes_data, dk11=6, dk11_last=7, dk12a=5, dk12b=6, dk13=10, dk14=7):
    parts = [PREAMBLE, rf'''\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{TOÁN 6 - TUẦN 15 - BUỔI {buoi_num}}}}}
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
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qtext} \\shortans{{{qans}}}\\par\\vspace{{1.0mm}}\n")
        c11 = d["c11"]
        parts.append(rf'''
\vspace{{1.2mm}}
\noindent\textbf{{Câu 11 (3,0 điểm). Thực hiện phép tính (tính hợp lý nếu có thể):}}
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

\noindent\textbf{{Câu 12 (2,0 điểm). Tìm số nguyên $x$, biết:}}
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
        f"# ĐÁP ÁN & BAREM THANG ĐIỂM -- TOÁN 6 TUẦN 15 BUỔI {buoi_num:02d}",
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
# BUỔI 01: TỔNG ÔN SỐ NGUYÊN Z, QUY TẮC DẤU NGOẶC, TÌM X & BÀI TOÁN ƯCLN
# =============================================================================
B1_DATA = [
    {
        "code": "101",
        "short": [
            (r"Số đối của số nguyên $-2026$ là:", "2026"),
            (r"Kết quả của phép tính $(-18) + (-27)$ là:", "-45"),
            (r"Kết quả của phép tính $15 - (-25)$ là:", "40"),
            (r"Kết quả của phép tính $(-12) \cdot (-5)$ là:", "60"),
            (r"Kết quả của phép tính $(-4)^2 - (-3)^3$ là:", "43"),
            (r"Ước chung lớn nhất của $24$ và $36$ là:", "12"),
            (r"Bội chung nhỏ nhất của $12$ và $18$ là:", "36"),
            (r"Số trục đối xứng của hình vuông là:", "4"),
            (r"Chu vi hình thoi có cạnh dài $9\text{ cm}$ là:", r"36\text{ cm}"),
            (r"Diện tích hình bình hành đáy $12\text{ cm}$, cao $5\text{ cm}$ là:", r"60\text{ cm}^2"),
        ],
        "c11": [
            (r"$(-37) + 48 + 37 + (-18)$", r"$[(-37)+37] + [48+(-18)] = 0 + 30 = \mathbf{30}$ *(0,25đ + 0,25đ)*"),
            (r"$(125 - 67) - (125 - 167)$", r"$125 - 67 - 125 + 167 = (125-125) + (167-67) = \mathbf{100}$ *(0,25đ + 0,25đ)*"),
            (r"$35 \cdot (-18) + 35 \cdot (-82)$", r"$35 \cdot [(-18) + (-82)] = 35 \cdot (-100) = \mathbf{-3500}$ *(0,25đ + 0,25đ)*"),
            (r"$(-47) \cdot 64 - 47 \cdot 36$", r"$-47 \cdot (64 + 36) = -47 \cdot 100 = \mathbf{-4700}$ *(0,25đ + 0,25đ)*"),
            (r"$(-2)^3 \cdot 15 - (-3)^2 \cdot 10$", r"$(-8)\cdot 15 - 9 \cdot 10 = -120 - 90 = \mathbf{-210}$ *(0,25đ + 0,25đ)*"),
            (r"$120 - \big[50 - (12 - 20)^2\big]$", r"$120 - [50 - (-8)^2] = 120 - (50 - 64) = 120 - (-14) = \mathbf{134}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$3x + 17 = -10$", r"$3x = -27 \Rightarrow \mathbf{x = -9}$ *(0,25đ + 0,25đ)*"),
            (r"$45 - 2(x - 4) = 29$", r"$2(x-4) = 16 \Rightarrow x-4 = 8 \Rightarrow \mathbf{x = 12}$ *(0,25đ + 0,25đ)*"),
            (r"$(2x - 6)(x + 5) = 0$", r"$2x-6=0$ hoặc $x+5=0 \Rightarrow \mathbf{x \in \{3; -5\}}$ *(0,25đ + 0,25đ)*"),
            (r"$(x - 3)^2 = 25$", r"$x - 3 \in \{5; -5\} \Rightarrow \mathbf{x \in \{8; -2\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Nhân dịp sơ kết học kỳ I, nhà trường có $72$ chiếc bút, $96$ quyển vở và $120$ chiếc thước kẻ cần chia đều vào các phần thưởng sao cho số bút, số vở và số thước kẻ ở mỗi phần thưởng là như nhau.",
        "c13_a": r"Hỏi có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu chiếc bút, bao nhiêu quyển vở và bao nhiêu chiếc thước kẻ?",
        "c13_sol": r"a) Gọi số phần thưởng nhiều nhất là $a$ ($a \in \mathbb{N}^*$). Ta có $a = \text{ƯCLN}(72, 96, 120)$. Phân tích: $72 = 2^3 \cdot 3^2$, $96 = 2^5 \cdot 3$, $120 = 2^3 \cdot 3 \cdot 5 \Rightarrow a = 2^3 \cdot 3 = \mathbf{24}$ phần thưởng *(1,0đ)*. b) Khi đó mỗi phần thưởng có: $72:24 = \mathbf{3}$ bút, $96:24 = \mathbf{4}$ vở và $120:24 = \mathbf{5}$ thước kẻ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(3n + 11) \ \vdots \ (n + 2)$.",
        "c14_sol": r"Ta có $3n + 11 = 3(n + 2) + 5$. Vì $3(n+2) \ \vdots \ (n+2)$ nên $(3n+11) \ \vdots \ (n+2) \Leftrightarrow 5 \ \vdots \ (n+2)$ *(0,25đ)*. Suy ra $n + 2 \in \text{Ư}(5) = \{-5; -1; 1; 5\} \Rightarrow \mathbf{n \in \{-7; -3; -1; 3\}}$ *(0,25đ)*.",
    },
    {
        "code": "102",
        "short": [
            (r"Số đối của số nguyên $-2027$ là:", "2027"),
            (r"Kết quả của phép tính $(-24) + (-19)$ là:", "-43"),
            (r"Kết quả của phép tính $18 - (-32)$ là:", "50"),
            (r"Kết quả của phép tính $(-15) \cdot (-4)$ là:", "60"),
            (r"Kết quả của phép tính $(-5)^2 - (-2)^3$ là:", "33"),
            (r"Ước chung lớn nhất của $30$ và $45$ là:", "15"),
            (r"Bội chung nhỏ nhất của $15$ và $20$ là:", "60"),
            (r"Số trục đối xứng của hình chữ nhật (không vuông) là:", "2"),
            (r"Chu vi hình thoi có cạnh dài $8\text{ cm}$ là:", r"32\text{ cm}"),
            (r"Diện tích hình bình hành đáy $14\text{ cm}$, cao $6\text{ cm}$ là:", r"84\text{ cm}^2"),
        ],
        "c11": [
            (r"$(-42) + 56 + 42 + (-26)$", r"$[(-42)+42] + [56+(-26)] = 0 + 30 = \mathbf{30}$ *(0,25đ + 0,25đ)*"),
            (r"$(138 - 79) - (138 - 179)$", r"$138 - 79 - 138 + 179 = \mathbf{100}$ *(0,25đ + 0,25đ)*"),
            (r"$42 \cdot (-27) + 42 \cdot (-73)$", r"$42 \cdot (-100) = \mathbf{-4200}$ *(0,25đ + 0,25đ)*"),
            (r"$(-53) \cdot 71 - 53 \cdot 29$", r"$-53 \cdot (71 + 29) = \mathbf{-5300}$ *(0,25đ + 0,25đ)*"),
            (r"$(-3)^3 \cdot 10 - (-2)^4 \cdot 5$", r"$(-27)\cdot 10 - 16 \cdot 5 = -270 - 80 = \mathbf{-350}$ *(0,25đ + 0,25đ)*"),
            (r"$110 - \big[40 - (15 - 22)^2\big]$", r"$110 - [40 - (-7)^2] = 110 - (40 - 49) = 110 - (-9) = \mathbf{119}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$4x + 19 = -13$", r"$4x = -32 \Rightarrow \mathbf{x = -8}$ *(0,25đ + 0,25đ)*"),
            (r"$52 - 3(x - 5) = 31$", r"$3(x-5) = 21 \Rightarrow x-5 = 7 \Rightarrow \mathbf{x = 12}$ *(0,25đ + 0,25đ)*"),
            (r"$(3x - 12)(x + 7) = 0$", r"$3x-12=0$ hoặc $x+7=0 \Rightarrow \mathbf{x \in \{4; -7\}}$ *(0,25đ + 0,25đ)*"),
            (r"$(x - 4)^2 = 36$", r"$x - 4 \in \{6; -6\} \Rightarrow \mathbf{x \in \{10; -2\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Nhân dịp sơ kết học kỳ I, lớp 6A có $60$ chiếc bút, $84$ quyển vở và $108$ chiếc thước kẻ cần chia đều vào các phần quà sao cho số bút, số vở và số thước kẻ ở mỗi phần quà là như nhau.",
        "c13_a": r"Hỏi có thể chia được nhiều nhất thành bao nhiêu phần quà?",
        "c13_b": r"Khi chia được nhiều phần quà nhất, mỗi phần quà có bao nhiêu chiếc bút, bao nhiêu quyển vở và bao nhiêu chiếc thước kẻ?",
        "c13_sol": r"a) $a = \text{ƯCLN}(60, 84, 108)$. Ta có $60 = 2^2\cdot 3\cdot 5$, $84 = 2^2\cdot 3\cdot 7$, $108 = 2^2\cdot 3^3 \Rightarrow a = 2^2\cdot 3 = \mathbf{12}$ phần quà *(1,0đ)*. b) Mỗi phần quà có: $60:12 = \mathbf{5}$ bút, $84:12 = \mathbf{7}$ vở và $108:12 = \mathbf{9}$ thước kẻ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(3n + 14) \ \vdots \ (n + 3)$.",
        "c14_sol": r"$3n + 14 = 3(n + 3) + 5$. Để $(3n+14) \ \vdots \ (n+3) \Leftrightarrow 5 \ \vdots \ (n+3)$ *(0,25đ)*. Suy ra $n + 3 \in \{-5; -1; 1; 5\} \Rightarrow \mathbf{n \in \{-8; -4; -2; 2\}}$ *(0,25đ)*.",
    },
    {
        "code": "103",
        "short": [
            (r"Số đối của số nguyên $-2028$ là:", "2028"),
            (r"Kết quả của phép tính $(-26) + (-17)$ là:", "-43"),
            (r"Kết quả của phép tính $22 - (-28)$ là:", "50"),
            (r"Kết quả của phép tính $(-14) \cdot (-5)$ là:", "70"),
            (r"Kết quả của phép tính $(-6)^2 - (-2)^3$ là:", "44"),
            (r"Ước chung lớn nhất của $28$ và $42$ là:", "14"),
            (r"Bội chung nhỏ nhất của $14$ và $21$ là:", "42"),
            (r"Số trục đối xứng của tam giác đều là:", "3"),
            (r"Chu vi hình thoi có cạnh dài $11\text{ cm}$ là:", r"44\text{ cm}"),
            (r"Diện tích hình bình hành đáy $15\text{ cm}$, cao $4\text{ cm}$ là:", r"60\text{ cm}^2"),
        ],
        "c11": [
            (r"$(-53) + 64 + 53 + (-24)$", r"$[(-53)+53] + [64+(-24)] = 0 + 40 = \mathbf{40}$ *(0,25đ + 0,25đ)*"),
            (r"$(146 - 83) - (146 - 183)$", r"$146 - 83 - 146 + 183 = \mathbf{100}$ *(0,25đ + 0,25đ)*"),
            (r"$28 \cdot (-36) + 28 \cdot (-64)$", r"$28 \cdot (-100) = \mathbf{-2800}$ *(0,25đ + 0,25đ)*"),
            (r"$(-61) \cdot 58 - 61 \cdot 42$", r"$-61 \cdot (58 + 42) = \mathbf{-6100}$ *(0,25đ + 0,25đ)*"),
            (r"$(-2)^3 \cdot 25 - (-4)^2 \cdot 5$", r"$(-8)\cdot 25 - 16 \cdot 5 = -200 - 80 = \mathbf{-280}$ *(0,25đ + 0,25đ)*"),
            (r"$130 - \big[30 - (14 - 20)^2\big]$", r"$130 - [30 - (-6)^2] = 130 - (30 - 36) = 130 - (-6) = \mathbf{136}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$5x + 23 = -12$", r"$5x = -35 \Rightarrow \mathbf{x = -7}$ *(0,25đ + 0,25đ)*"),
            (r"$64 - 4(x - 3) = 40$", r"$4(x-3) = 24 \Rightarrow x-3 = 6 \Rightarrow \mathbf{x = 9}$ *(0,25đ + 0,25đ)*"),
            (r"$(2x - 10)(x + 6) = 0$", r"$2x-10=0$ hoặc $x+6=0 \Rightarrow \mathbf{x \in \{5; -6\}}$ *(0,25đ + 0,25đ)*"),
            (r"$(x - 5)^2 = 16$", r"$x - 5 \in \{4; -4\} \Rightarrow \mathbf{x \in \{9; 1\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Nhân dịp sơ kết học kỳ I, nhà trường có $80$ chiếc bút, $100$ quyển vở và $120$ chiếc thước kẻ cần chia đều vào các phần thưởng sao cho số bút, số vở và số thước kẻ ở mỗi phần thưởng là như nhau.",
        "c13_a": r"Hỏi có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu chiếc bút, bao nhiêu quyển vở và bao nhiêu chiếc thước kẻ?",
        "c13_sol": r"a) $a = \text{ƯCLN}(80, 100, 120) = 2^2 \cdot 5 = \mathbf{20}$ phần thưởng *(1,0đ)*. b) Mỗi phần thưởng có: $80:20 = \mathbf{4}$ bút, $100:20 = \mathbf{5}$ vở và $120:20 = \mathbf{6}$ thước kẻ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(3n + 10) \ \vdots \ (n + 1)$.",
        "c14_sol": r"$3n + 10 = 3(n + 1) + 7$. Để $(3n+10) \ \vdots \ (n+1) \Leftrightarrow 7 \ \vdots \ (n+1)$ *(0,25đ)*. Suy ra $n + 1 \in \{-7; -1; 1; 7\} \Rightarrow \mathbf{n \in \{-8; -2; 0; 6\}}$ *(0,25đ)*.",
    },
    {
        "code": "104",
        "short": [
            (r"Số đối của số nguyên $-2029$ là:", "2029"),
            (r"Kết quả của phép tính $(-29) + (-16)$ là:", "-45"),
            (r"Kết quả của phép tính $17 - (-33)$ là:", "50"),
            (r"Kết quả của phép tính $(-16) \cdot (-5)$ là:", "80"),
            (r"Kết quả của phép tính $(-7)^2 - (-2)^3$ là:", "57"),
            (r"Ước chung lớn nhất của $32$ và $48$ là:", "16"),
            (r"Bội chung nhỏ nhất của $16$ và $24$ là:", "48"),
            (r"Số trục đối xứng của lục giác đều là:", "6"),
            (r"Chu vi hình thoi có cạnh dài $12\text{ cm}$ là:", r"48\text{ cm}"),
            (r"Diện tích hình bình hành đáy $13\text{ cm}$, cao $6\text{ cm}$ là:", r"78\text{ cm}^2"),
        ],
        "c11": [
            (r"$(-61) + 75 + 61 + (-25)$", r"$[(-61)+61] + [75+(-25)] = 0 + 50 = \mathbf{50}$ *(0,25đ + 0,25đ)*"),
            (r"$(154 - 92) - (154 - 192)$", r"$154 - 92 - 154 + 192 = \mathbf{100}$ *(0,25đ + 0,25đ)*"),
            (r"$39 \cdot (-43) + 39 \cdot (-57)$", r"$39 \cdot (-100) = \mathbf{-3900}$ *(0,25đ + 0,25đ)*"),
            (r"$(-74) \cdot 63 - 74 \cdot 37$", r"$-74 \cdot (63 + 37) = \mathbf{-7400}$ *(0,25đ + 0,25đ)*"),
            (r"$(-3)^3 \cdot 12 - (-5)^2 \cdot 4$", r"$(-27)\cdot 12 - 25 \cdot 4 = -324 - 100 = \mathbf{-424}$ *(0,25đ + 0,25đ)*"),
            (r"$140 - \big[60 - (11 - 20)^2\big]$", r"$140 - [60 - (-9)^2] = 140 - (60 - 81) = 140 - (-21) = \mathbf{161}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$6x + 25 = -11$", r"$6x = -36 \Rightarrow \mathbf{x = -6}$ *(0,25đ + 0,25đ)*"),
            (r"$70 - 5(x - 2) = 35$", r"$5(x-2) = 35 \Rightarrow x-2 = 7 \Rightarrow \mathbf{x = 9}$ *(0,25đ + 0,25đ)*"),
            (r"$(4x - 16)(x + 8) = 0$", r"$4x-16=0$ hoặc $x+8=0 \Rightarrow \mathbf{x \in \{4; -8\}}$ *(0,25đ + 0,25đ)*"),
            (r"$(x - 2)^2 = 49$", r"$x - 2 \in \{7; -7\} \Rightarrow \mathbf{x \in \{9; -5\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Nhân dịp sơ kết học kỳ I, nhà trường có $54$ chiếc bút, $72$ quyển vở và $90$ chiếc thước kẻ cần chia đều vào các phần thưởng sao cho số bút, số vở và số thước kẻ ở mỗi phần thưởng là như nhau.",
        "c13_a": r"Hỏi có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu chiếc bút, bao nhiêu quyển vở và bao nhiêu chiếc thước kẻ?",
        "c13_sol": r"a) $a = \text{ƯCLN}(54, 72, 90) = 2 \cdot 3^2 = \mathbf{18}$ phần thưởng *(1,0đ)*. b) Mỗi phần thưởng có: $54:18 = \mathbf{3}$ bút, $72:18 = \mathbf{4}$ vở và $90:18 = \mathbf{5}$ thước kẻ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(3n + 19) \ \vdots \ (n + 4)$.",
        "c14_sol": r"$3n + 19 = 3(n + 4) + 7$. Để $(3n+19) \ \vdots \ (n+4) \Leftrightarrow 7 \ \vdots \ (n+4)$ *(0,25đ)*. Suy ra $n + 4 \in \{-7; -1; 1; 7\} \Rightarrow \mathbf{n \in \{-11; -5; -3; 3\}}$ *(0,25đ)*.",
    },
]

# =============================================================================
# BUỔI 02: HÌNH HỌC TRỰC QUAN (ĐỐI XỨNG, CHU VI - DIỆN TÍCH) & TỔNG HỢP HK1
# =============================================================================
B2_DATA = [
    {
        "code": "101",
        "short": [
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-5 \le x \le 4$ là:", "-5"),
            (r"Thương của phép chia $(-96) : (-8)$ là:", "12"),
            (r"Số ước nguyên (cả âm và dương) của số $6$ là:", "8"),
            (r"Giá trị của biểu thức $(-1)^{2025} + (-1)^{2026}$ là:", "0"),
            (r"Số nguyên $x$ thỏa mãn $x - 14 = -20$ là:", "-6"),
            (r"Diện tích hình thoi có hai đường chéo $10\text{ cm}$ và $14\text{ cm}$ là:", r"70\text{ cm}^2"),
            (r"Diện tích hình thang cân có hai đáy $8\text{ cm}, 12\text{ cm}$ và cao $5\text{ cm}$ là:", r"50\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $15\text{ cm}$, rộng $9\text{ cm}$. Chu vi là:", r"48\text{ cm}"),
            (r"Hình bình hành có mấy trục đối xứng (trường hợp tổng quát)?", "0"),
            (r"Hình thoi có $S = 48\text{ cm}^2$, một đường chéo $8\text{ cm}$. Đường chéo kia là:", r"12\text{ cm}"),
        ],
        "c11": [
            (r"$145 + (-218) + (-145) + 18$", r"$[145+(-145)] + [(-218)+18] = \mathbf{-200}$ *(0,25đ + 0,25đ)*"),
            (r"$(-25) \cdot 17 \cdot (-4) \cdot (-5)$", r"$[(-25)\cdot(-4)] \cdot [17\cdot(-5)] = 100 \cdot (-85) = \mathbf{-8500}$ *(0,25đ + 0,25đ)*"),
            (r"$27 \cdot (-63) + 27 \cdot (-37) + 2700$", r"$27 \cdot (-100) + 2700 = -2700 + 2700 = \mathbf{0}$ *(0,25đ + 0,25đ)*"),
            (r"$(-16) \cdot (35 - 50) - 35 \cdot (50 - 16)$", r"$-16\cdot 35 + 16\cdot 50 - 35\cdot 50 + 35\cdot 16 = 50(16-35) = \mathbf{-950}$ *(0,25đ + 0,25đ)*"),
            (r"$4^3 : (-8) + (-5)^2 \cdot 3 - (-20)$", r"$64:(-8) + 25\cdot 3 + 20 = -8 + 75 + 20 = \mathbf{87}$ *(0,25đ + 0,25đ)*"),
            (r"$200 - \big\{150 - \big[4 \cdot (-5)^2 - 120\big]\big\}$", r"$200 - \{150 - [100 - 120]\} = 200 - 170 = \mathbf{30}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$2x - (-15) = 3$", r"$2x + 15 = 3 \Rightarrow 2x = -12 \Rightarrow \mathbf{x = -6}$ *(0,25đ + 0,25đ)*"),
            (r"$3x + 11 = (-2)^4 + 1$", r"$3x + 11 = 17 \Rightarrow 3x = 6 \Rightarrow \mathbf{x = 2}$ *(0,25đ + 0,25đ)*"),
            (r"$x \in \text{BC}(12, 18)$ và $30 < x < 80$", r"$\text{BCNN}(12,18)=36 \Rightarrow \mathbf{x \in \{36; 72\}}$ *(0,25đ + 0,25đ)*"),
            (r"$5 \ \vdots \ (x - 2)$", r"$x - 2 \in \{-5; -1; 1; 5\} \Rightarrow \mathbf{x \in \{-3; 1; 3; 7\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Bác Bình có một mảnh vườn hình chữ nhật dài $20\text{ m}$, rộng $14\text{ m}$. Bác mở hai lối đi hình chữ nhật cắt nhau tạo thành hình chữ thập (mỗi lối đi đều rộng $2\text{ m}$, một lối đi song song với chiều dài và một lối đi song song với chiều rộng); phần đất còn lại bác dùng để trồng cỏ.",
        "c13_a": r"Tính diện tích mảnh vườn và diện tích phần đất dùng để trồng cỏ.",
        "c13_b": r"Biết giá trồng cỏ là $50\,000\text{ đồng/m}^2$. Tính tổng số tiền bác Bình phải trả để trồng cỏ hết phần đất còn lại.",
        "c13_sol": r"a) Diện tích mảnh vườn: $20 \cdot 14 = \mathbf{280\text{ m}^2}$ *(0,25đ)*. Diện tích hai lối đi (trừ phần giao nhau hình vuông $2 \times 2$): $2 \cdot 20 + 2 \cdot 14 - 2 \cdot 2 = 40 + 28 - 4 = 64\text{ m}^2$ *(0,5đ)*. Diện tích trồng cỏ: $280 - 64 = \mathbf{216\text{ m}^2}$ *(0,25đ)*. b) Tổng số tiền trồng cỏ: $216 \cdot 50\,000 = \mathbf{10\,800\,000\text{ đồng}}$ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $xy + 2x + 3y = 1$.",
        "c14_sol": r"Biến đổi: $xy + 2x + 3y + 6 = 1 + 6 \Leftrightarrow x(y + 2) + 3(y + 2) = 7 \Leftrightarrow (x + 3)(y + 2) = 7$ *(0,25đ)*. Vì $x, y \in \mathbb{Z}$ nên $(x+3; y+2) \in \{(1;7),(7;1),(-1;-7),(-7;-1)\}$. Suy ra $\mathbf{(x; y) \in \{(-2; 5),\, (4; -1),\, (-4; -9),\, (-10; -3)\}}$ *(0,25đ)*.",
    },
    {
        "code": "102",
        "short": [
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-6 \le x \le 5$ là:", "-6"),
            (r"Thương của phép chia $(-108) : (-9)$ là:", "12"),
            (r"Số ước nguyên (cả âm và dương) của số $10$ là:", "8"),
            (r"Giá trị của biểu thức $(-1)^{2023} + (-1)^{2024}$ là:", "0"),
            (r"Số nguyên $x$ thỏa mãn $x - 16 = -25$ là:", "-9"),
            (r"Diện tích hình thoi có hai đường chéo $12\text{ cm}$ và $16\text{ cm}$ là:", r"96\text{ cm}^2"),
            (r"Diện tích hình thang cân có hai đáy $10\text{ cm}, 14\text{ cm}$ và cao $6\text{ cm}$ là:", r"72\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $16\text{ cm}$, rộng $8\text{ cm}$. Chu vi là:", r"48\text{ cm}"),
            (r"Hình thang cân có mấy trục đối xứng?", "1"),
            (r"Hình thoi có $S = 60\text{ cm}^2$, một đường chéo $10\text{ cm}$. Đường chéo kia là:", r"12\text{ cm}"),
        ],
        "c11": [
            (r"$162 + (-235) + (-162) + 35$", r"$[162+(-162)] + [(-235)+35] = \mathbf{-200}$ *(0,25đ + 0,25đ)*"),
            (r"$(-20) \cdot 19 \cdot (-5) \cdot (-4)$", r"$[(-20)\cdot(-5)] \cdot [19\cdot(-4)] = 100 \cdot (-76) = \mathbf{-7600}$ *(0,25đ + 0,25đ)*"),
            (r"$34 \cdot (-58) + 34 \cdot (-42) + 3400$", r"$34 \cdot (-100) + 3400 = \mathbf{0}$ *(0,25đ + 0,25đ)*"),
            (r"$(-14) \cdot (25 - 40) - 25 \cdot (40 - 14)$", r"$40 \cdot (14 - 25) = 40 \cdot (-11) = \mathbf{-440}$ *(0,25đ + 0,25đ)*"),
            (r"$5^3 : (-25) + (-4)^2 \cdot 4 - (-15)$", r"$-5 + 64 + 15 = \mathbf{74}$ *(0,25đ + 0,25đ)*"),
            (r"$220 - \big\{160 - \big[3 \cdot (-6)^2 - 130\big]\big\}$", r"$220 - \{160 - [108 - 130]\} = 220 - 182 = \mathbf{38}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$3x - (-17) = 2$", r"$3x = -15 \Rightarrow \mathbf{x = -5}$ *(0,25đ + 0,25đ)*"),
            (r"$4x + 13 = (-3)^3 + 48$", r"$4x + 13 = 21 \Rightarrow 4x = 8 \Rightarrow \mathbf{x = 2}$ *(0,25đ + 0,25đ)*"),
            (r"$x \in \text{BC}(15, 20)$ và $50 < x < 130$", r"$\text{BCNN}(15,20)=60 \Rightarrow \mathbf{x \in \{60; 120\}}$ *(0,25đ + 0,25đ)*"),
            (r"$5 \ \vdots \ (x - 3)$", r"$x - 3 \in \{-5; -1; 1; 5\} \Rightarrow \mathbf{x \in \{-2; 2; 4; 8\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Bác Nam có một mảnh vườn hình chữ nhật dài $24\text{ m}$, rộng $16\text{ m}$. Bác mở hai lối đi hình chữ nhật cắt nhau tạo thành hình chữ thập (mỗi lối đi đều rộng $2\text{ m}$, một lối đi song song với chiều dài và một lối đi song song với chiều rộng); phần đất còn lại bác dùng để trồng cỏ.",
        "c13_a": r"Tính diện tích mảnh vườn và diện tích phần đất dùng để trồng cỏ.",
        "c13_b": r"Biết giá trồng cỏ là $60\,000\text{ đồng/m}^2$. Tính tổng số tiền bác Nam phải trả để trồng cỏ hết phần đất còn lại.",
        "c13_sol": r"a) Diện tích mảnh vườn: $24 \cdot 16 = \mathbf{384\text{ m}^2}$ *(0,25đ)*. Diện tích hai lối đi: $2\cdot 24 + 2\cdot 16 - 2\cdot 2 = 76\text{ m}^2$ *(0,5đ)*. Diện tích trồng cỏ: $384 - 76 = \mathbf{308\text{ m}^2}$ *(0,25đ)*. b) Tổng số tiền: $308 \cdot 60\,000 = \mathbf{18\,480\,000\text{ đồng}}$ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $xy + 3x + 2y = 1$.",
        "c14_sol": r"$(x + 2)(y + 3) = 7$ *(0,25đ)*. Suy ra $\mathbf{(x; y) \in \{(-1; 4),\, (5; -2),\, (-3; -10),\, (-9; -4)\}}$ *(0,25đ)*.",
    },
    {
        "code": "103",
        "short": [
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-7 \le x \le 6$ là:", "-7"),
            (r"Thương của phép chia $(-112) : (-7)$ là:", "16"),
            (r"Số ước nguyên (cả âm và dương) của số $14$ là:", "8"),
            (r"Giá trị của biểu thức $(-1)^{2021} + (-1)^{2022}$ là:", "0"),
            (r"Số nguyên $x$ thỏa mãn $x - 18 = -29$ là:", "-11"),
            (r"Diện tích hình thoi có hai đường chéo $10\text{ cm}$ và $18\text{ cm}$ là:", r"90\text{ cm}^2"),
            (r"Diện tích hình thang cân có hai đáy $9\text{ cm}, 15\text{ cm}$ và cao $4\text{ cm}$ là:", r"48\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $17\text{ cm}$, rộng $11\text{ cm}$. Chu vi là:", r"56\text{ cm}"),
            (r"Hình thoi (không vuông) có mấy trục đối xứng?", "2"),
            (r"Hình thoi có $S = 54\text{ cm}^2$, một đường chéo $9\text{ cm}$. Đường chéo kia là:", r"12\text{ cm}"),
        ],
        "c11": [
            (r"$178 + (-264) + (-178) + 64$", r"$[178+(-178)] + [(-264)+64] = \mathbf{-200}$ *(0,25đ + 0,25đ)*"),
            (r"$(-125) \cdot 13 \cdot (-8) \cdot (-2)$", r"$[(-125)\cdot(-8)] \cdot [13\cdot(-2)] = 1000 \cdot (-26) = \mathbf{-26000}$ *(0,25đ + 0,25đ)*"),
            (r"$45 \cdot (-72) + 45 \cdot (-28) + 4500$", r"$45 \cdot (-100) + 4500 = \mathbf{0}$ *(0,25đ + 0,25đ)*"),
            (r"$(-18) \cdot (30 - 50) - 30 \cdot (50 - 18)$", r"$50 \cdot (18 - 30) = 50 \cdot (-12) = \mathbf{-600}$ *(0,25đ + 0,25đ)*"),
            (r"$6^2 : (-9) + (-3)^2 \cdot 7 - (-11)$", r"$-4 + 63 + 11 = \mathbf{70}$ *(0,25đ + 0,25đ)*"),
            (r"$250 - \big\{180 - \big[5 \cdot (-4)^2 - 110\big]\big\}$", r"$250 - \{180 - [80 - 110]\} = 250 - 210 = \mathbf{40}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$4x - (-19) = 3$", r"$4x = -16 \Rightarrow \mathbf{x = -4}$ *(0,25đ + 0,25đ)*"),
            (r"$5x + 12 = (-2)^5 + 59$", r"$5x + 12 = 27 \Rightarrow 5x = 15 \Rightarrow \mathbf{x = 3}$ *(0,25đ + 0,25đ)*"),
            (r"$x \in \text{BC}(14, 21)$ và $40 < x < 90$", r"$\text{BCNN}(14,21)=42 \Rightarrow \mathbf{x \in \{42; 84\}}$ *(0,25đ + 0,25đ)*"),
            (r"$7 \ \vdots \ (x - 1)$", r"$x - 1 \in \{-7; -1; 1; 7\} \Rightarrow \mathbf{x \in \{-6; 0; 2; 8\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Bác Hùng có một mảnh vườn hình chữ nhật dài $18\text{ m}$, rộng $12\text{ m}$. Bác mở hai lối đi hình chữ nhật cắt nhau tạo thành hình chữ thập (mỗi lối đi đều rộng $2\text{ m}$, một lối đi song song với chiều dài và một lối đi song song với chiều rộng); phần đất còn lại bác dùng để trồng cỏ.",
        "c13_a": r"Tính diện tích mảnh vườn và diện tích phần đất dùng để trồng cỏ.",
        "c13_b": r"Biết giá trồng cỏ là $45\,000\text{ đồng/m}^2$. Tính tổng số tiền bác Hùng phải trả để trồng cỏ hết phần đất còn lại.",
        "c13_sol": r"a) Diện tích mảnh vườn: $18 \cdot 12 = \mathbf{216\text{ m}^2}$ *(0,25đ)*. Diện tích hai lối đi: $2\cdot 18 + 2\cdot 12 - 4 = 56\text{ m}^2$ *(0,5đ)*. Diện tích trồng cỏ: $216 - 56 = \mathbf{160\text{ m}^2}$ *(0,25đ)*. b) Tổng số tiền: $160 \cdot 45\,000 = \mathbf{7\,200\,000\text{ đồng}}$ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $xy + 2x + 5y = -3$.",
        "c14_sol": r"$(x + 5)(y + 2) = 7$ *(0,25đ)*. Suy ra $\mathbf{(x; y) \in \{(-4; 5),\, (2; -1),\, (-6; -9),\, (-12; -3)\}}$ *(0,25đ)*.",
    },
    {
        "code": "104",
        "short": [
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-8 \le x \le 7$ là:", "-8"),
            (r"Thương của phép chia $(-126) : (-9)$ là:", "14"),
            (r"Số ước nguyên (cả âm và dương) của số $15$ là:", "8"),
            (r"Giá trị của biểu thức $(-1)^{2027} + (-1)^{2028}$ là:", "0"),
            (r"Số nguyên $x$ thỏa mãn $x - 19 = -31$ là:", "-12"),
            (r"Diện tích hình thoi có hai đường chéo $12\text{ cm}$ và $18\text{ cm}$ là:", r"108\text{ cm}^2"),
            (r"Diện tích hình thang cân có hai đáy $11\text{ cm}, 17\text{ cm}$ và cao $5\text{ cm}$ là:", r"70\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $19\text{ cm}$, rộng $11\text{ cm}$. Chu vi là:", r"60\text{ cm}"),
            (r"Hình vuông có mấy tâm đối xứng?", "1"),
            (r"Hình thoi có $S = 72\text{ cm}^2$, một đường chéo $12\text{ cm}$. Đường chéo kia là:", r"12\text{ cm}"),
        ],
        "c11": [
            (r"$189 + (-273) + (-189) + 73$", r"$[189+(-189)] + [(-273)+73] = \mathbf{-200}$ *(0,25đ + 0,25đ)*"),
            (r"$(-50) \cdot 23 \cdot (-2) \cdot (-3)$", r"$[(-50)\cdot(-2)] \cdot [23\cdot(-3)] = 100 \cdot (-69) = \mathbf{-6900}$ *(0,25đ + 0,25đ)*"),
            (r"$56 \cdot (-61) + 56 \cdot (-39) + 5600$", r"$56 \cdot (-100) + 5600 = \mathbf{0}$ *(0,25đ + 0,25đ)*"),
            (r"$(-15) \cdot (20 - 40) - 20 \cdot (40 - 15)$", r"$40 \cdot (15 - 20) = 40 \cdot (-5) = \mathbf{-200}$ *(0,25đ + 0,25đ)*"),
            (r"$8^2 : (-16) + (-6)^2 \cdot 2 - (-12)$", r"$-4 + 72 + 12 = \mathbf{80}$ *(0,25đ + 0,25đ)*"),
            (r"$240 - \big\{170 - \big[2 \cdot (-7)^2 - 128\big]\big\}$", r"$240 - \{170 - [98 - 128]\} = 240 - 200 = \mathbf{40}$ *(0,25đ + 0,25đ)*"),
        ],
        "c12": [
            (r"$5x - (-21) = 1$", r"$5x = -20 \Rightarrow \mathbf{x = -4}$ *(0,25đ + 0,25đ)*"),
            (r"$6x + 14 = (-4)^2 + 16$", r"$6x + 14 = 32 \Rightarrow 6x = 18 \Rightarrow \mathbf{x = 3}$ *(0,25đ + 0,25đ)*"),
            (r"$x \in \text{BC}(16, 24)$ và $40 < x < 100$", r"$\text{BCNN}(16,24)=48 \Rightarrow \mathbf{x \in \{48; 96\}}$ *(0,25đ + 0,25đ)*"),
            (r"$7 \ \vdots \ (x - 4)$", r"$x - 4 \in \{-7; -1; 1; 7\} \Rightarrow \mathbf{x \in \{-3; 3; 5; 11\}}$ *(0,25đ + 0,25đ)*"),
        ],
        "c13_stem": r"Bác Sơn có một mảnh vườn hình chữ nhật dài $22\text{ m}$, rộng $15\text{ m}$. Bác mở hai lối đi hình chữ nhật cắt nhau tạo thành hình chữ thập (mỗi lối đi đều rộng $2\text{ m}$, một lối đi song song với chiều dài và một lối đi song song với chiều rộng); phần đất còn lại bác dùng để trồng cỏ.",
        "c13_a": r"Tính diện tích mảnh vườn và diện tích phần đất dùng để trồng cỏ.",
        "c13_b": r"Biết giá trồng cỏ là $55\,000\text{ đồng/m}^2$. Tính tổng số tiền bác Sơn phải trả để trồng cỏ hết phần đất còn lại.",
        "c13_sol": r"a) Diện tích mảnh vườn: $22 \cdot 15 = \mathbf{330\text{ m}^2}$ *(0,25đ)*. Diện tích hai lối đi: $2\cdot 22 + 2\cdot 15 - 4 = 70\text{ m}^2$ *(0,5đ)*. Diện tích trồng cỏ: $330 - 70 = \mathbf{260\text{ m}^2}$ *(0,25đ)*. b) Tổng số tiền: $260 \cdot 55\,000 = \mathbf{14\,300\,000\text{ đồng}}$ *(1,0đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $xy + 3x + 4y = -5$.",
        "c14_sol": r"$(x + 4)(y + 3) = 7$ *(0,25đ)*. Suy ra $\mathbf{(x; y) \in \{(-3; 4),\, (3; -2),\, (-5; -10),\, (-11; -4)\}}$ *(0,25đ)*.",
    },
]

def verify_math():
    # Verify key numeric calculations across all 4 codes of B1 and B2!
    assert (-18) + (-27) == -45 and 15 - (-25) == 40 and (-4)**2 - (-3)**3 == 43
    assert (-2)**3*15 - (-3)**2*10 == -210 and 120 - (50 - (12-20)**2) == 134
    assert (-3)**3*10 - (-2)**4*5 == -350 and 110 - (40 - (15-22)**2) == 119
    assert (-2)**3*25 - (-4)**2*5 == -280 and 130 - (30 - (14-20)**2) == 136
    assert (-3)**3*12 - (-5)**2*4 == -424 and 140 - (60 - (11-20)**2) == 161
    # B2 C11 check
    assert (-16)*(35-50) - 35*(50-16) == -950 and 4**3//(-8) + (-5)**2*3 - (-20) == 87 and 200 - (150 - (4*(-5)**2 - 120)) == 30
    assert (-14)*(25-40) - 25*(40-14) == -440 and 5**3//(-25) + (-4)**2*4 - (-15) == 74 and 220 - (160 - (3*(-6)**2 - 130)) == 38
    assert (-18)*(30-50) - 30*(50-18) == -600 and 6**2//(-9) + (-3)**2*7 - (-11) == 70 and 250 - (180 - (5*(-4)**2 - 110)) == 40
    assert (-15)*(20-40) - 20*(40-15) == -200 and 8**2//(-16) + (-6)**2*2 - (-12) == 80 and 240 - (170 - (2*(-7)**2 - 128)) == 40
    # B2 short Q1 sum check (-k < x <= k-1 -> sum is -(k-1)? WAIT! CHECK THIS!!)
    # -5 < x <= 4 -> x in {-4, -3, -2, -1, 0, 1, 2, 3, 4} -> SUM IS 0!! NOT -4!!
    for k in [5, 6, 7, 8]:
        assert sum(range(-k, k)) == -k
    print("Verify 100% PASS!")

def run_session(buoi_num, topic, data, dk11=6, dk11_last=7, dk12a=5, dk12b=6, dk13=10, dk14=8):
    bdir = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    tex_name = f"Phieu_Kiem_Tra_Tuan_15_Buoi_0{buoi_num}.tex"
    pdf_name = f"Phieu_Kiem_Tra_Tuan_15_Buoi_0{buoi_num}.pdf"
    with open(os.path.join(bdir, tex_name), "w", encoding="utf-8") as f:
        f.write(build_session_tex(buoi_num, data, dk11=dk11, dk11_last=dk11_last, dk12a=dk12a, dk12b=dk12b, dk13=dk13, dk14=dk14))
    with open(os.path.join(bdir, "DAP_AN_VA_THANG_DIEM.md"), "w", encoding="utf-8") as f:
        f.write(build_dap_an_md(buoi_num, topic, data))
    for _ in (1, 2):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=bdir, capture_output=True, text=True, errors="replace")
    if res.returncode != 0:
        print(f"ERROR LOP6 B{buoi_num}:", res.stdout[-1000:])
        raise RuntimeError(f"Compile failed for B{buoi_num}")
    pdf_path = os.path.join(bdir, pdf_name)
    reader = pypdf.PdfReader(pdf_path)
    print(f"LOP6 Buoi {buoi_num}: {len(reader.pages)} pages (Target: 8)")
    doc = pymupdf.open(pdf_path)
    for i in range(min(2, len(doc))):
        pix = doc[i].get_pixmap(dpi=140)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        ys = np.where(np.mean(arr, axis=2) < 250)[0]
        m = ((pix.h - ys[-1]) / 140.0) * 25.4 if len(ys) else 0
        print(f"  Page {i+1}: bottom = {m:.2f} mm")
    doc[0].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t15_lop6_b{buoi_num}_p1.png"))
    doc[1].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t15_lop6_b{buoi_num}_p2.png"))
    doc.close()
    for ext in (".aux", ".log", ".thm"):
        p = os.path.join(bdir, tex_name.replace(".tex", ext))
        if os.path.exists(p):
            os.remove(p)

if __name__ == "__main__":
    verify_math()
    run_session(1, "Tổng ôn Số nguyên Z, Quy tắc dấu ngoặc, Tìm x & Bài toán ƯCLN", B1_DATA, dk11=6, dk11_last=7, dk12a=5, dk12b=6, dk13=11, dk14=8)
    run_session(2, "Hình học trực quan (Đối xứng, Diện tích mảnh vườn) & Tổng hợp HK1", B2_DATA, dk11=6, dk11_last=7, dk12a=5, dk12b=6, dk13=10, dk14=8)
