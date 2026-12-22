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

def build_session_tex(buoi_num, codes_data, dk11=6, dk12a=5, dk12b=6, dk13=10, dk14=7):
    parts = [PREAMBLE, rf"\fancyfoot[C]{{\small\textbf{{TOÁN 6 - TUẦN 14 - BUỔI {buoi_num}}}}}" + "\n"]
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
\noindent\textbf{{Câu 11 (3,0 điểm). Thực hiện phép tính (hợp lý nếu có thể):}}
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
        f"# ĐÁP ÁN & BAREM THANG ĐIỂM -- TOÁN 6 TUẦN 14 BUỔI {buoi_num:02d}",
        f"## Chủ đề: {topic}",
        "",
        "## A. BẢNG ĐÁP ÁN TRẢ LỜI NGẮN (2,5 điểm -- 0,25đ/câu)",
        "",
        "| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 | Mã đề 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ]
    for qi in range(10):
        row = [f"**Câu {qi+1}**"] + [f"${d['short'][qi][1]}$" if not any(ch in d['short'][qi][1] for ch in ['Hình','Tam']) else d['short'][qi][1] for d in codes_data]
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
# DỮ LIỆU TOÁN 6 - TUẦN 14 - BUỔI 01: ĐỐI XỨNG & DIỆN TÍCH HÌNH PHẲNG + SỐ NGUYÊN
# =============================================================================
B1_DATA = [
    {
        "code": "101",
        "short": [
            (r"Kết quả của $(-18) + 25 + 18$ là:", "25"),
            (r"Kết quả của $(-4) \cdot 5 \cdot (-3)$ là:", "60"),
            (r"Số đối của kết quả $12 - 20$ là:", "8"),
            (r"Số nguyên $x < 0$ thỏa mãn $x^2 = 16$ là:", "-4"),
            (r"Tập các ước nguyên dương của $12$ có bao nhiêu phần tử?", "6"),
            (r"Hình vuông có bao nhiêu trục đối xứng?", "4"),
            (r"Hình có tâm ĐX nhưng không có trục ĐX: Thoi, Bình hành, Vuông?", "Hình bình hành"),
            (r"Hình thoi có hai đường chéo $8\text{ cm}$ và $6\text{ cm}$. Diện tích là:", r"24\text{ cm}^2"),
            (r"Hình bình hành có đáy $9\text{ cm}$, chiều cao $5\text{ cm}$. Diện tích là:", r"45\text{ cm}^2"),
            (r"Hình thang cân hai đáy $6\text{ cm}, 10\text{ cm}$, cao $4\text{ cm}$. Diện tích là:", r"32\text{ cm}^2"),
        ],
        "c11": [
            (r"$128 - (28 - 45)$", r"$128 - 28 + 45 = 100 + 45 = \mathbf{145}$"),
            (r"$(-32) \cdot 64 + (-32) \cdot 36$", r"$(-32) \cdot (64 + 36) = (-32) \cdot 100 = \mathbf{-3200}$"),
            (r"$50 - (-2)^3 \cdot 4 + (-36) : (-9)$", r"$50 - (-8) \cdot 4 + 4 = 50 + 32 + 4 = \mathbf{86}$"),
            (r"$180 : [65 - (30 - 10)]$", r"$180 : [65 - 20] = 180 : 45 = \mathbf{4}$"),
            (r"$43 \cdot (18 - 57) - 57 \cdot (-43)$", r"$43 \cdot 18 - 43 \cdot 57 + 57 \cdot 43 = 43 \cdot 18 = \mathbf{774}$"),
            (r"$(-3)^2 \cdot 6 - [25 - (-6)^2] : (-1)$", r"$9 \cdot 6 - [25 - 36] : (-1) = 54 - 11 = \mathbf{43}$"),
        ],
        "c12": [
            (r"$x + (-14) = -30$", r"$x = -30 + 14 \Rightarrow \mathbf{x = -16}$"),
            (r"$3 \cdot (x - 5) = -27$", r"$x - 5 = -9 \Rightarrow \mathbf{x = -4}$"),
            (r"$(2x - 8)(x + 5) = 0$", r"$x = 4$ hoặc $x = -5$"),
            (r"$(x - 3)^2 = 16$", r"$x - 3 = 4$ hoặc $x - 3 = -4 \Rightarrow \mathbf{x \in \{7; -1\}}$"),
        ],
        "c13_stem": r"Một khu vườn hình chữ nhật có chiều dài $20\text{ m}$ và chiều rộng $12\text{ m}$. Ở chính giữa vườn, người ta trồng hoa trong một bồn hình thoi có độ dài hai đường chéo là $10\text{ m}$ và $6\text{ m}$, phần đất còn lại dùng để trồng cỏ.",
        "c13_a": r"Tính chu vi khu vườn hình chữ nhật và diện tích bồn hoa hình thoi.",
        "c13_b": r"Tính diện tích phần đất trồng cỏ và số tiền mua cỏ, biết mỗi mét vuông cỏ có giá $45\,000$ đồng.",
        "c13_sol": r"a) Chu vi khu vườn: $2 \cdot (20 + 12) = 64\text{ m}$ *(0,5đ)*; $S_{\text{hoa}} = \frac{10 \cdot 6}{2} = 30\text{ m}^2$ *(0,5đ)*. b) $S_{\text{vườn}} = 20 \cdot 12 = 240\text{ m}^2 \Rightarrow S_{\text{cỏ}} = 240 - 30 = 210\text{ m}^2$ *(0,5đ)*; Tiền mua cỏ: $210 \cdot 45\,000 = \mathbf{9\,450\,000}$ đồng *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(2n + 7)$ chia hết cho $(n + 1)$.",
        "c14_sol": r"Ta có $2n + 7 = 2(n + 1) + 5$. Để $(2n + 7) \ \vdots \ (n + 1)$ thì $5 \ \vdots \ (n + 1) \Rightarrow n + 1 \in \text{Ư}(5) = \{-5; -1; 1; 5\} \Rightarrow \mathbf{n \in \{-6; -2; 0; 4\}}$.",
    },
    {
        "code": "102",
        "short": [
            (r"Kết quả của $(-24) + 31 + 24$ là:", "31"),
            (r"Kết quả của $(-5) \cdot 4 \cdot (-2)$ là:", "40"),
            (r"Số đối của kết quả $15 - 26$ là:", "11"),
            (r"Số nguyên $x < 0$ thỏa mãn $x^2 = 25$ là:", "-5"),
            (r"Tập các ước nguyên dương của $18$ có bao nhiêu phần tử?", "6"),
            (r"Hình chữ nhật có bao nhiêu trục đối xứng?", "2"),
            (r"Hình có trục ĐX nhưng không có tâm ĐX: Vuông, Thang cân, Thoi?", "Hình thang cân"),
            (r"Hình thoi có hai đường chéo $10\text{ cm}$ và $8\text{ cm}$. Diện tích là:", r"40\text{ cm}^2"),
            (r"Hình bình hành có đáy $11\text{ cm}$, chiều cao $6\text{ cm}$. Diện tích là:", r"66\text{ cm}^2"),
            (r"Hình thang cân hai đáy $8\text{ cm}, 12\text{ cm}$, cao $5\text{ cm}$. Diện tích là:", r"50\text{ cm}^2"),
        ],
        "c11": [
            (r"$146 - (46 - 55)$", r"$146 - 46 + 55 = 100 + 55 = \mathbf{155}$"),
            (r"$(-45) \cdot 72 + (-45) \cdot 28$", r"$(-45) \cdot (72 + 28) = (-45) \cdot 100 = \mathbf{-4500}$"),
            (r"$60 - (-3)^2 \cdot 5 + (-42) : (-7)$", r"$60 - 9 \cdot 5 + 6 = 60 - 45 + 6 = \mathbf{21}$"),
            (r"$240 : [80 - (35 - 15)]$", r"$240 : [80 - 20] = 240 : 60 = \mathbf{4}$"),
            (r"$54 \cdot (22 - 63) - 63 \cdot (-54)$", r"$54 \cdot 22 - 54 \cdot 63 + 63 \cdot 54 = 54 \cdot 22 = \mathbf{1188}$"),
            (r"$(-2)^4 \cdot 5 - [30 - (-6)^2] : (-1)$", r"$16 \cdot 5 - [30 - 36] : (-1) = 80 - 6 = \mathbf{74}$"),
        ],
        "c12": [
            (r"$x + (-18) = -40$", r"$x = -40 + 18 \Rightarrow \mathbf{x = -22}$"),
            (r"$4 \cdot (x - 6) = -32$", r"$x - 6 = -8 \Rightarrow \mathbf{x = -2}$"),
            (r"$(2x - 10)(x + 6) = 0$", r"$x = 5$ hoặc $x = -6$"),
            (r"$(x - 2)^2 = 25$", r"$x - 2 = 5$ hoặc $x - 2 = -5 \Rightarrow \mathbf{x \in \{7; -3\}}$"),
        ],
        "c13_stem": r"Một khu vườn hình chữ nhật có chiều dài $24\text{ m}$ và chiều rộng $15\text{ m}$. Ở chính giữa vườn, người ta trồng hoa trong một bồn hình thoi có độ dài hai đường chéo là $12\text{ m}$ và $8\text{ m}$, phần đất còn lại dùng để trồng cỏ.",
        "c13_a": r"Tính chu vi khu vườn hình chữ nhật và diện tích bồn hoa hình thoi.",
        "c13_b": r"Tính diện tích phần đất trồng cỏ và số tiền mua cỏ, biết mỗi mét vuông cỏ có giá $40\,000$ đồng.",
        "c13_sol": r"a) Chu vi: $2 \cdot (24 + 15) = 78\text{ m}$ *(0,5đ)*; $S_{\text{hoa}} = \frac{12 \cdot 8}{2} = 48\text{ m}^2$ *(0,5đ)*. b) $S_{\text{vườn}} = 24 \cdot 15 = 360\text{ m}^2 \Rightarrow S_{\text{cỏ}} = 360 - 48 = 312\text{ m}^2$ *(0,5đ)*; Tiền mua cỏ: $312 \cdot 40\,000 = \mathbf{12\,480\,000}$ đồng *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(2n + 9)$ chia hết cho $(n + 2)$.",
        "c14_sol": r"Ta có $2n + 9 = 2(n + 2) + 5$. Để $(2n + 9) \ \vdots \ (n + 2)$ thì $5 \ \vdots \ (n + 2) \Rightarrow n + 2 \in \{-5; -1; 1; 5\} \Rightarrow \mathbf{n \in \{-7; -3; -1; 3\}}$.",
    },
    {
        "code": "103",
        "short": [
            (r"Kết quả của $(-35) + 19 + 35$ là:", "19"),
            (r"Kết quả của $(-6) \cdot 3 \cdot (-5)$ là:", "90"),
            (r"Số đối của kết quả $14 - 29$ là:", "15"),
            (r"Số nguyên $x < 0$ thỏa mãn $x^2 = 36$ là:", "-6"),
            (r"Tập các ước nguyên dương của $20$ có bao nhiêu phần tử?", "6"),
            (r"Hình lục giác đều có bao nhiêu trục đối xứng?", "6"),
            (r"Hình có cả trục và tâm ĐX: Thoi, Thang cân, Tam giác đều?", "Hình thoi"),
            (r"Hình thoi có hai đường chéo $12\text{ cm}$ và $7\text{ cm}$. Diện tích là:", r"42\text{ cm}^2"),
            (r"Hình bình hành có đáy $13\text{ cm}$, chiều cao $4\text{ cm}$. Diện tích là:", r"52\text{ cm}^2"),
            (r"Hình thang cân hai đáy $7\text{ cm}, 13\text{ cm}$, cao $6\text{ cm}$. Diện tích là:", r"60\text{ cm}^2"),
        ],
        "c11": [
            (r"$162 - (62 - 39)$", r"$162 - 62 + 39 = 100 + 39 = \mathbf{139}$"),
            (r"$(-28) \cdot 53 + (-28) \cdot 47$", r"$(-28) \cdot (53 + 47) = (-28) \cdot 100 = \mathbf{-2800}$"),
            (r"$75 - (-4)^2 \cdot 4 + (-54) : (-6)$", r"$75 - 16 \cdot 4 + 9 = 75 - 64 + 9 = \mathbf{20}$"),
            (r"$210 : [70 - (40 - 12)]$", r"$210 : [70 - 28] = 210 : 42 = \mathbf{5}$"),
            (r"$36 \cdot (25 - 48) - 48 \cdot (-36)$", r"$36 \cdot 25 - 36 \cdot 48 + 48 \cdot 36 = 36 \cdot 25 = \mathbf{900}$"),
            (r"$(-3)^3 \cdot 2 - [40 - (-7)^2] : (-1)$", r"$(-27) \cdot 2 - [40 - 49] : (-1) = -54 - 9 = \mathbf{-63}$"),
        ],
        "c12": [
            (r"$x + (-21) = -35$", r"$x = -35 + 21 \Rightarrow \mathbf{x = -14}$"),
            (r"$5 \cdot (x - 4) = -40$", r"$x - 4 = -8 \Rightarrow \mathbf{x = -4}$"),
            (r"$(3x - 9)(x + 7) = 0$", r"$x = 3$ hoặc $x = -7$"),
            (r"$(x - 4)^2 = 36$", r"$x - 4 = 6$ hoặc $x - 4 = -6 \Rightarrow \mathbf{x \in \{10; -2\}}$"),
        ],
        "c13_stem": r"Một khu vườn hình chữ nhật có chiều dài $25\text{ m}$ và chiều rộng $14\text{ m}$. Ở chính giữa vườn, người ta trồng hoa trong một bồn hình thoi có độ dài hai đường chéo là $14\text{ m}$ và $8\text{ m}$, phần đất còn lại dùng để trồng cỏ.",
        "c13_a": r"Tính chu vi khu vườn hình chữ nhật và diện tích bồn hoa hình thoi.",
        "c13_b": r"Tính diện tích phần đất trồng cỏ và số tiền mua cỏ, biết mỗi mét vuông cỏ có giá $50\,000$ đồng.",
        "c13_sol": r"a) Chu vi: $2 \cdot (25 + 14) = 78\text{ m}$ *(0,5đ)*; $S_{\text{hoa}} = \frac{14 \cdot 8}{2} = 56\text{ m}^2$ *(0,5đ)*. b) $S_{\text{vườn}} = 25 \cdot 14 = 350\text{ m}^2 \Rightarrow S_{\text{cỏ}} = 350 - 56 = 294\text{ m}^2$ *(0,5đ)*; Tiền mua cỏ: $294 \cdot 50\,000 = \mathbf{14\,700\,000}$ đồng *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(2n + 11)$ chia hết cho $(n + 3)$.",
        "c14_sol": r"Ta có $2n + 11 = 2(n + 3) + 5$. Để $(2n + 11) \ \vdots \ (n + 3)$ thì $5 \ \vdots \ (n + 3) \Rightarrow n + 3 \in \{-5; -1; 1; 5\} \Rightarrow \mathbf{n \in \{-8; -4; -2; 2\}}$.",
    },
    {
        "code": "104",
        "short": [
            (r"Kết quả của $(-42) + 27 + 42$ là:", "27"),
            (r"Kết quả của $(-3) \cdot 5 \cdot (-8)$ là:", "120"),
            (r"Số đối của kết quả $18 - 35$ là:", "17"),
            (r"Số nguyên $x < 0$ thỏa mãn $x^2 = 49$ là:", "-7"),
            (r"Tập các ước nguyên dương của $16$ có bao nhiêu phần tử?", "5"),
            (r"Tam giác đều có bao nhiêu trục đối xứng?", "3"),
            (r"Hình có cả trục và tâm ĐX: Hình vuông, Hình thang cân, Tam giác đều?", "Hình vuông"),
            (r"Hình thoi có hai đường chéo $14\text{ cm}$ và $6\text{ cm}$. Diện tích là:", r"42\text{ cm}^2"),
            (r"Hình bình hành có đáy $12\text{ cm}$, chiều cao $7\text{ cm}$. Diện tích là:", r"84\text{ cm}^2"),
            (r"Hình thang cân hai đáy $9\text{ cm}, 15\text{ cm}$, cao $5\text{ cm}$. Diện tích là:", r"60\text{ cm}^2"),
        ],
        "c11": [
            (r"$185 - (85 - 64)$", r"$185 - 85 + 64 = 100 + 64 = \mathbf{164}$"),
            (r"$(-64) \cdot 39 + (-64) \cdot 61$", r"$(-64) \cdot (39 + 61) = (-64) \cdot 100 = \mathbf{-6400}$"),
            (r"$80 - (-5)^2 \cdot 3 + (-63) : (-7)$", r"$80 - 25 \cdot 3 + 9 = 80 - 75 + 9 = \mathbf{14}$"),
            (r"$270 : [90 - (50 - 14)]$", r"$270 : [90 - 36] = 270 : 54 = \mathbf{5}$"),
            (r"$45 \cdot (24 - 71) - 71 \cdot (-45)$", r"$45 \cdot 24 - 45 \cdot 71 + 71 \cdot 45 = 45 \cdot 24 = \mathbf{1080}$"),
            (r"$(-2)^5 \cdot 2 - [18 - (-5)^2] : (-1)$", r"$(-32) \cdot 2 - [18 - 25] : (-1) = -64 - 7 = \mathbf{-71}$"),
        ],
        "c12": [
            (r"$x + (-25) = -42$", r"$x = -42 + 25 \Rightarrow \mathbf{x = -17}$"),
            (r"$6 \cdot (x - 3) = -42$", r"$x - 3 = -7 \Rightarrow \mathbf{x = -4}$"),
            (r"$(3x - 12)(x + 8) = 0$", r"$x = 4$ hoặc $x = -8$"),
            (r"$(x - 1)^2 = 49$", r"$x - 1 = 7$ hoặc $x - 1 = -7 \Rightarrow \mathbf{x \in \{8; -6\}}$"),
        ],
        "c13_stem": r"Một khu vườn hình chữ nhật có chiều dài $22\text{ m}$ và chiều rộng $16\text{ m}$. Ở chính giữa vườn, người ta trồng hoa trong một bồn hình thoi có độ dài hai đường chéo là $12\text{ m}$ và $10\text{ m}$, phần đất còn lại dùng để trồng cỏ.",
        "c13_a": r"Tính chu vi khu vườn hình chữ nhật và diện tích bồn hoa hình thoi.",
        "c13_b": r"Tính diện tích phần đất trồng cỏ và số tiền mua cỏ, biết mỗi mét vuông cỏ có giá $45\,000$ đồng.",
        "c13_sol": r"a) Chu vi: $2 \cdot (22 + 16) = 76\text{ m}$ *(0,5đ)*; $S_{\text{hoa}} = \frac{12 \cdot 10}{2} = 60\text{ m}^2$ *(0,5đ)*. b) $S_{\text{vườn}} = 22 \cdot 16 = 352\text{ m}^2 \Rightarrow S_{\text{cỏ}} = 352 - 60 = 292\text{ m}^2$ *(0,5đ)*; Tiền mua cỏ: $292 \cdot 45\,000 = \mathbf{13\,140\,000}$ đồng *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(2n + 13)$ chia hết cho $(n + 4)$.",
        "c14_sol": r"Ta có $2n + 13 = 2(n + 4) + 5$. Để $(2n + 13) \ \vdots \ (n + 4)$ thì $5 \ \vdots \ (n + 4) \Rightarrow n + 4 \in \{-5; -1; 1; 5\} \Rightarrow \mathbf{n \in \{-9; -5; -3; 1\}}$.",
    },
]

# =============================================================================
# DỮ LIỆU TOÁN 6 - TUẦN 14 - BUỔI 02: TỔNG ÔN SỐ NGUYÊN & ƯCLN/BCNN HK1
# =============================================================================
B2_DATA = [
    {
        "code": "101",
        "short": [
            (r"Giá trị của $\text{ƯCLN}(24, 36)$ là:", "12"),
            (r"Giá trị của $\text{BCNN}(12, 18)$ là:", "36"),
            (r"Kết quả của $(-15) + (-27) + 15$ là:", "-27"),
            (r"Kết quả của $2^3 \cdot 5 - 3^2 \cdot 4$ là:", "4"),
            (r"Số nguyên tố nhỏ nhất lớn hơn $20$ là:", "23"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-4 < x \le 4$ là:", "4"),
            (r"Hình thoi có bao nhiêu trục đối xứng?", "2"),
            (r"Hình chữ nhật dài $9\text{ cm}$, rộng $4\text{ cm}$. Diện tích là:", r"36\text{ cm}^2"),
            (r"Hình vuông có chu vi $28\text{ cm}$. Diện tích là:", r"49\text{ cm}^2"),
            (r"Nhiệt độ từ $-3^\circ\text{C}$ tăng thêm $11^\circ\text{C}$ thì thành:", r"8^\circ\text{C}"),
        ],
        "c11": [
            (r"$215 + (-38) - 215 + 58$", r"$(215 - 215) + (58 - 38) = \mathbf{20}$"),
            (r"$(-18) \cdot 45 + (-18) \cdot 55$", r"$(-18) \cdot (45 + 55) = (-18) \cdot 100 = \mathbf{-1800}$"),
            (r"$36 - (-2)^2 \cdot 7 + (-45) : 9$", r"$36 - 4 \cdot 7 - 5 = 36 - 28 - 5 = \mathbf{3}$"),
            (r"$120 : \{30 - [15 - (8 - 3)]\}$", r"$120 : \{30 - [15 - 5]\} = 120 : 20 = \mathbf{6}$"),
            (r"$35 \cdot (14 - 46) - 46 \cdot (-35)$", r"$35 \cdot 14 = \mathbf{490}$"),
            (r"$(-3)^3 + 2^4 \cdot 5 - (-12) : (-4)$", r"$-27 + 80 - 3 = \mathbf{50}$"),
        ],
        "c12": [
            (r"$x - 19 = -45$", r"$x = -45 + 19 \Rightarrow \mathbf{x = -26}$"),
            (r"$3x + 12 = (-3)^2 \cdot 3$", r"$3x + 12 = 27 \Rightarrow 3x = 15 \Rightarrow \mathbf{x = 5}$"),
            (r"$x \ \vdots \ 6 \text{ và } -18 < x \le 12$", r"$x \in \{-12; -6; 0; 6; 12\}$"),
            (r"$8 \ \vdots \ (x - 1)$", r"$x - 1 \in \{\pm 1; \pm 2; \pm 4; \pm 8\} \Rightarrow \mathbf{x \in \{-7; -3; -1; 0; 2; 3; 5; 9\}}$"),
        ],
        "c13_stem": r"Nhân dịp tổng kết học kì I, cô phụ trách muốn chia đều $72$ quyển vở và $48$ chiếc bút bi thành các phần thưởng như nhau để tặng học sinh tiến bộ.",
        "c13_a": r"Hỏi cô có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu quyển vở và bao nhiêu chiếc bút bi?",
        "c13_sol": r"a) Số phần thưởng nhiều nhất là $\text{ƯCLN}(72, 48)$. Ta có $72 = 2^3 \cdot 3^2$, $48 = 2^4 \cdot 3 \Rightarrow \text{ƯCLN}(72, 48) = 2^3 \cdot 3 = \mathbf{24}$ (phần thưởng) *(1,0đ)*. b) Mỗi phần thưởng có: $72 : 24 = \mathbf{3}$ quyển vở *(0,5đ)* và $48 : 24 = \mathbf{2}$ chiếc bút bi *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn: $xy + 2x + 3y = 1$.",
        "c14_sol": r"$xy + 2x + 3y + 6 = 7 \Leftrightarrow x(y + 2) + 3(y + 2) = 7 \Leftrightarrow (x + 3)(y + 2) = 7$. Lập bảng với $7 = 1\cdot 7 = 7\cdot 1 = (-1)(-7) = (-7)(-1)$ thu được $\mathbf{(x, y) \in \{(-2; 5), (4; -1), (-4; -9), (-10; -3)\}}$.",
    },
    {
        "code": "102",
        "short": [
            (r"Giá trị của $\text{ƯCLN}(30, 45)$ là:", "15"),
            (r"Giá trị của $\text{BCNN}(15, 20)$ là:", "60"),
            (r"Kết quả của $(-22) + (-34) + 22$ là:", "-34"),
            (r"Kết quả của $2^4 \cdot 3 - 4^2 \cdot 2$ là:", "16"),
            (r"Số nguyên tố nhỏ nhất lớn hơn $30$ là:", "31"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-5 < x \le 5$ là:", "5"),
            (r"Hình vuông có bao nhiêu trục đối xứng?", "4"),
            (r"Hình chữ nhật dài $11\text{ cm}$, rộng $5\text{ cm}$. Diện tích là:", r"55\text{ cm}^2"),
            (r"Hình vuông có chu vi $32\text{ cm}$. Diện tích là:", r"64\text{ cm}^2"),
            (r"Nhiệt độ từ $-5^\circ\text{C}$ tăng thêm $14^\circ\text{C}$ thì thành:", r"9^\circ\text{C}"),
        ],
        "c11": [
            (r"$324 + (-47) - 324 + 77$", r"$(324 - 324) + (77 - 47) = \mathbf{30}$"),
            (r"$(-24) \cdot 63 + (-24) \cdot 37$", r"$(-24) \cdot (63 + 37) = (-24) \cdot 100 = \mathbf{-2400}$"),
            (r"$42 - (-3)^2 \cdot 4 + (-56) : 8$", r"$42 - 9 \cdot 4 - 7 = 42 - 36 - 7 = \mathbf{-1}$"),
            (r"$160 : \{40 - [25 - (12 - 7)]\}$", r"$160 : \{40 - [25 - 5]\} = 160 : 20 = \mathbf{8}$"),
            (r"$42 \cdot (16 - 58) - 58 \cdot (-42)$", r"$42 \cdot 16 = \mathbf{672}$"),
            (r"$(-2)^5 + 3^2 \cdot 6 - (-15) : (-5)$", r"$-32 + 54 - 3 = \mathbf{19}$"),
        ],
        "c12": [
            (r"$x - 24 = -51$", r"$x = -51 + 24 \Rightarrow \mathbf{x = -27}$"),
            (r"$4x + 8 = (-2)^2 \cdot 7$", r"$4x + 8 = 28 \Rightarrow 4x = 20 \Rightarrow \mathbf{x = 5}$"),
            (r"$x \ \vdots \ 8 \text{ và } -24 < x \le 16$", r"$x \in \{-16; -8; 0; 8; 16\}$"),
            (r"$6 \ \vdots \ (x - 2)$", r"$x - 2 \in \{\pm 1; \pm 2; \pm 3; \pm 6\} \Rightarrow \mathbf{x \in \{-4; -1; 0; 1; 3; 4; 5; 8\}}$"),
        ],
        "c13_stem": r"Nhân dịp tổng kết học kì I, cô phụ trách muốn chia đều $84$ quyển vở và $60$ chiếc bút bi thành các phần thưởng như nhau để tặng học sinh tiến bộ.",
        "c13_a": r"Hỏi cô có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu quyển vở và bao nhiêu chiếc bút bi?",
        "c13_sol": r"a) $84 = 2^2 \cdot 3 \cdot 7$, $60 = 2^2 \cdot 3 \cdot 5 \Rightarrow \text{ƯCLN}(84, 60) = 2^2 \cdot 3 = \mathbf{12}$ (phần thưởng) *(1,0đ)*. b) Mỗi phần thưởng có: $84 : 12 = \mathbf{7}$ quyển vở *(0,5đ)* và $60 : 12 = \mathbf{5}$ chiếc bút bi *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn: $xy + 3x + 2y = -1$.",
        "c14_sol": r"$xy + 3x + 2y + 6 = 5 \Leftrightarrow (x + 2)(y + 3) = 5$. Với $5 = 1\cdot 5 = 5\cdot 1 = (-1)(-5) = (-5)(-1)$ thu được $\mathbf{(x, y) \in \{(-1; 2), (3; -2), (-3; -8), (-7; -4)\}}$.",
    },
    {
        "code": "103",
        "short": [
            (r"Giá trị của $\text{ƯCLN}(36, 54)$ là:", "18"),
            (r"Giá trị của $\text{BCNN}(14, 21)$ là:", "42"),
            (r"Kết quả của $(-19) + (-41) + 19$ là:", "-41"),
            (r"Kết quả của $3^3 \cdot 2 - 5^2 \cdot 2$ là:", "4"),
            (r"Số nguyên tố nhỏ nhất lớn hơn $40$ là:", "41"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-6 < x \le 6$ là:", "6"),
            (r"Hình lục giác đều có bao nhiêu trục đối xứng?", "6"),
            (r"Hình chữ nhật dài $12\text{ cm}$, rộng $6\text{ cm}$. Diện tích là:", r"72\text{ cm}^2"),
            (r"Hình vuông có chu vi $36\text{ cm}$. Diện tích là:", r"81\text{ cm}^2"),
            (r"Nhiệt độ từ $-4^\circ\text{C}$ tăng thêm $15^\circ\text{C}$ thì thành:", r"11^\circ\text{C}"),
        ],
        "c11": [
            (r"$418 + (-56) - 418 + 96$", r"$(418 - 418) + (96 - 56) = \mathbf{40}$"),
            (r"$(-36) \cdot 27 + (-36) \cdot 73$", r"$(-36) \cdot (27 + 73) = (-36) \cdot 100 = \mathbf{-3600}$"),
            (r"$54 - (-4)^2 \cdot 3 + (-63) : 9$", r"$54 - 16 \cdot 3 - 7 = 54 - 48 - 7 = \mathbf{-1}$"),
            (r"$200 : \{50 - [30 - (15 - 10)]\}$", r"$200 : \{50 - [30 - 5]\} = 200 : 25 = \mathbf{8}$"),
            (r"$28 \cdot (15 - 64) - 64 \cdot (-28)$", r"$28 \cdot 15 = \mathbf{420}$"),
            (r"$(-4)^3 + 2^3 \cdot 9 - (-18) : (-6)$", r"$-64 + 72 - 3 = \mathbf{5}$"),
        ],
        "c12": [
            (r"$x - 28 = -60$", r"$x = -60 + 28 \Rightarrow \mathbf{x = -32}$"),
            (r"$5x + 10 = (-5)^2 \cdot 2$", r"$5x + 10 = 50 \Rightarrow 5x = 40 \Rightarrow \mathbf{x = 8}$"),
            (r"$x \ \vdots \ 7 \text{ và } -21 < x \le 14$", r"$x \in \{-14; -7; 0; 7; 14\}$"),
            (r"$10 \ \vdots \ (x + 1)$", r"$x + 1 \in \{\pm 1; \pm 2; \pm 5; \pm 10\} \Rightarrow \mathbf{x \in \{-11; -6; -3; -2; 0; 1; 4; 9\}}$"),
        ],
        "c13_stem": r"Nhân dịp tổng kết học kì I, cô phụ trách muốn chia đều $96$ quyển vở và $72$ chiếc bút bi thành các phần thưởng như nhau để tặng học sinh tiến bộ.",
        "c13_a": r"Hỏi cô có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu quyển vở và bao nhiêu chiếc bút bi?",
        "c13_sol": r"a) $96 = 2^5 \cdot 3$, $72 = 2^3 \cdot 3^2 \Rightarrow \text{ƯCLN}(96, 72) = 2^3 \cdot 3 = \mathbf{24}$ (phần thưởng) *(1,0đ)*. b) Mỗi phần thưởng có: $96 : 24 = \mathbf{4}$ quyển vở *(0,5đ)* và $72 : 24 = \mathbf{3}$ chiếc bút bi *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn: $xy + 2x + 4y = -3$.",
        "c14_sol": r"$xy + 2x + 4y + 8 = 5 \Leftrightarrow (x + 4)(y + 2) = 5$. Thu được $\mathbf{(x, y) \in \{(-3; 3), (1; -1), (-5; -7), (-9; -3)\}}$.",
    },
    {
        "code": "104",
        "short": [
            (r"Giá trị của $\text{ƯCLN}(40, 60)$ là:", "20"),
            (r"Giá trị của $\text{BCNN}(16, 24)$ là:", "48"),
            (r"Kết quả của $(-27) + (-35) + 27$ là:", "-35"),
            (r"Kết quả của $2^5 \cdot 2 - 6^2 \cdot 1$ là:", "28"),
            (r"Số nguyên tố nhỏ nhất lớn hơn $50$ là:", "53"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-7 < x \le 7$ là:", "7"),
            (r"Tam giác đều có bao nhiêu trục đối xứng?", "3"),
            (r"Hình chữ nhật dài $14\text{ cm}$, rộng $5\text{ cm}$. Diện tích là:", r"70\text{ cm}^2"),
            (r"Hình vuông có chu vi $40\text{ cm}$. Diện tích là:", r"100\text{ cm}^2"),
            (r"Nhiệt độ từ $-6^\circ\text{C}$ tăng thêm $18^\circ\text{C}$ thì thành:", r"12^\circ\text{C}"),
        ],
        "c11": [
            (r"$532 + (-64) - 532 + 114$", r"$(532 - 532) + (114 - 64) = \mathbf{50}$"),
            (r"$(-42) \cdot 81 + (-42) \cdot 19$", r"$(-42) \cdot (81 + 19) = (-42) \cdot 100 = \mathbf{-4200}$"),
            (r"$70 - (-5)^2 \cdot 2 + (-72) : 8$", r"$70 - 25 \cdot 2 - 9 = 70 - 50 - 9 = \mathbf{11}$"),
            (r"$240 : \{60 - [35 - (20 - 15)]\}$", r"$240 : \{60 - [35 - 5]\} = 240 : 30 = \mathbf{8}$"),
            (r"$32 \cdot (18 - 75) - 75 \cdot (-32)$", r"$32 \cdot 18 = \mathbf{576}$"),
            (r"$(-3)^3 \cdot 2 + 4^2 \cdot 4 - (-21) : (-7)$", r"$-54 + 64 - 3 = \mathbf{7}$"),
        ],
        "c12": [
            (r"$x - 32 = -70$", r"$x = -70 + 32 \Rightarrow \mathbf{x = -38}$"),
            (r"$6x + 6 = (-3)^2 \cdot 6$", r"$6x + 6 = 54 \Rightarrow 6x = 48 \Rightarrow \mathbf{x = 8}$"),
            (r"$x \ \vdots \ 9 \text{ và } -27 < x \le 18$", r"$x \in \{-18; -9; 0; 9; 18\}$"),
            (r"$9 \ \vdots \ (x + 2)$", r"$x + 2 \in \{\pm 1; \pm 3; \pm 9\} \Rightarrow \mathbf{x \in \{-11; -5; -3; -1; 1; 7\}}$"),
        ],
        "c13_stem": r"Nhân dịp tổng kết học kì I, cô phụ trách muốn chia đều $108$ quyển vở và $72$ chiếc bút bi thành các phần thưởng như nhau để tặng học sinh tiến bộ.",
        "c13_a": r"Hỏi cô có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu quyển vở và bao nhiêu chiếc bút bi?",
        "c13_sol": r"a) $108 = 2^2 \cdot 3^3$, $72 = 2^3 \cdot 3^2 \Rightarrow \text{ƯCLN}(108, 72) = 2^2 \cdot 3^2 = \mathbf{36}$ (phần thưởng) *(1,0đ)*. b) Mỗi phần thưởng có: $108 : 36 = \mathbf{3}$ quyển vở *(0,5đ)* và $72 : 36 = \mathbf{2}$ chiếc bút bi *(0,5đ)*.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn: $xy + 3x + 4y = -5$.",
        "c14_sol": r"$xy + 3x + 4y + 12 = 7 \Leftrightarrow (x + 4)(y + 3) = 7$. Thu được $\mathbf{(x, y) \in \{(-3; 4), (3; -2), (-5; -10), (-11; -4)\}}$.",
    },
]

def run_session(buoi_num, topic, data):
    bdir = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    tex_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.tex"
    pdf_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.pdf"
    tex_path = os.path.join(bdir, tex_name)
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(build_session_tex(buoi_num, data))
    with open(os.path.join(bdir, "DAP_AN_VA_THANG_DIEM.md"), "w", encoding="utf-8") as f:
        f.write(build_dap_an_md(buoi_num, topic, data))
    for _ in (1, 2):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=bdir, capture_output=True, text=True, errors="replace")
    if res.returncode != 0:
        print(f"ERROR LOP6 B{buoi_num}:", res.stdout[-1000:])
    doc = pymupdf.open(os.path.join(bdir, pdf_name))
    print(f"LOP6 Buoi {buoi_num}: {len(doc)} pages (Target: 8)")
    for i, p in enumerate(doc):
        pix = p.get_pixmap(dpi=140)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        ys = np.where(np.mean(arr, axis=2) < 250)[0]
        m = ((pix.h - ys[-1]) / 140.0) * 25.4 if len(ys) else 0
        if i < 2:
            print(f"  Page {i+1}: bottom = {m:.2f} mm")
    doc[0].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t14_lop6_b{buoi_num}_p1.png"))
    doc[1].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t14_lop6_b{buoi_num}_p2.png"))
    doc.close()
    for ext in (".aux", ".log", ".thm"):
        p = os.path.join(bdir, tex_name.replace(".tex", ext))
        if os.path.exists(p): os.remove(p)

if __name__ == "__main__":
    run_session(1, "Đối xứng hình phẳng, Chu vi - Diện tích & Số nguyên", B1_DATA)
    run_session(2, "Tổng ôn Số nguyên & ƯCLN/BCNN chuẩn bị HK1", B2_DATA)
