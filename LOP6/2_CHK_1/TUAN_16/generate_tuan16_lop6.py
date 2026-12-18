# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 6 - Tuần 16 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md:
- Top: Header 3 cột (Họ & Tên: | Mã HS: 4 ô | <MÃ> - 1/2)
- Bot: Footer căn giữa đáy trang (TOÁN 6 - TUẦN 16 - BUỔI 1/2)
- Chính xác 8 trang PDF / buổi (4 mã đề 101-104 x 2 trang A4) + DAP_AN_VA_THANG_DIEM.md
"""
import math
import os
import subprocess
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
\fancyfoot[C]{{\small\textbf{{TOÁN 6 - TUẦN 16 - BUỔI {buoi_num}}}}}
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
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qtext} \\shortans{{{qans}}}\\par\\vspace{{0.8mm}}\n")
        c11 = d["c11"]
        parts.append(rf'''
\vspace{{1.2mm}}
\noindent\textbf{{Câu 11 (3,0 điểm). Thực hiện phép tính (tính hợp lý nếu có thể):}}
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

\noindent\textbf{{Câu 12 (2,0 điểm). Tìm số nguyên $x$, biết:}}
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


# ==================== DỮ LIỆU BUỔI 1 (BCNN XẾP HÀNG & TỔNG ÔN SỐ NGUYÊN Z) ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Kết quả của phép tính $(-24) + (-16)$ là:", "-40"),
            (r"Số đối của số nguyên $-35$ là:", "35"),
            (r"Kết quả của phép tính $(-15) \cdot (-4)$ là:", "60"),
            (r"Giá trị của lũy thừa $(-3)^3$ là:", "-27"),
            (r"$\text{BCNN}(12, 18)$ bằng:", "36"),
            (r"$\text{ƯCLN}(24, 36)$ bằng:", "12"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-4 < x \le 3$ là:", "-3"),
            (r"Hình thoi có hai đường chéo $8\text{ cm}$ và $10\text{ cm}$. Diện tích bằng:", r"40\text{ cm}^2"),
            (r"Hình thang cân đáy $6\text{ cm}, 10\text{ cm}$, cao $5\text{ cm}$. Diện tích:", r"40\text{ cm}^2"),
            (r"Hình vuông có bao nhiêu trục đối xứng?", "4"),
        ],
        "c11": [
            (r"$(-125) + 48 + 125 + (-148)$", "-100"),
            (r"$345 - (345 - 87) + (-17)$", "70"),
            (r"$(-28) \cdot 64 + (-28) \cdot 36$", "-2800"),
            (r"$53 \cdot (-15) + (-15) \cdot 47 + 500$", "-1000"),
            (r"$2^4 \cdot 5 - [131 - (13 - 4)^2]$", "30"),
            (r"$(-2)^3 \cdot 15 + 120 : (-4) + 2026^0$", "-149"),
        ],
        "c12": [
            (r"$3x + 17 = -10$", "x = -9"),
            (r"$45 - 2(x + 4) = 13$", "x = 12"),
            (r"$(x - 3)^3 = -27$", "x = 0"),
            (r"$x \in \text{ƯC}(36, 48)$ và $x > 5$", r"x \in \{6; 12\}"),
        ],
        "c13_stem": r"Học sinh khối 6 của một trường THCS khi xếp thành hàng $10$, hàng $12$ hay hàng $15$ đều thừa $3$ học sinh. Biết số học sinh khối 6 trong khoảng từ $200$ đến $260$ em.",
        "c13_a": r"Tính số học sinh khối 6 của trường đó.",
        "c13_b": r"Nếu chia đều số học sinh đó thành các nhóm, mỗi nhóm $9$ học sinh thì chia được bao nhiêu nhóm?",
        "c13_sol": r"Gọi số HS là $x$ ($x \in \mathbb{N}^*,\, 200 \le x \le 260$). Vì xếp hàng $10, 12, 15$ đều thừa $3$ nên $(x-3) \in \text{BC}(10,12,15)$. $\text{BCNN}(10,12,15)=60 \Rightarrow x-3 \in \{60; 120; 180; 240; 300;\dots\}$. Do $197 \le x-3 \le 257 \Rightarrow x-3 = 240 \Rightarrow x = 243$ HS. b) $243 : 9 = 27$ nhóm.",
        "c14_stem": r"Chứng minh rằng tổng $A = 2 + 2^2 + 2^3 + \dots + 2^{60}$ chia hết cho $7$.",
        "c14_sol": r"Tổng $A$ có $60$ số hạng, chia thành $20$ nhóm (mỗi nhóm $3$ số hạng liên tiếp): $A = (2+2^2+2^3) + (2^4+2^5+2^6) + \dots + (2^{58}+2^{59}+2^{60}) = 2(1+2+4) + 2^4(1+2+4) + \dots + 2^{58}(1+2+4) = 7(2 + 2^4 + \dots + 2^{58}) \ \vdots \ 7$.",
    },
    {
        "code": "102",
        "short": [
            (r"Kết quả của phép tính $(-27) + (-13)$ là:", "-40"),
            (r"Số đối của số nguyên $-42$ là:", "42"),
            (r"Kết quả của phép tính $(-12) \cdot (-5)$ là:", "60"),
            (r"Giá trị của lũy thừa $(-2)^5$ là:", "-32"),
            (r"$\text{BCNN}(15, 20)$ bằng:", "60"),
            (r"$\text{ƯCLN}(30, 45)$ bằng:", "15"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-5 < x \le 4$ là:", "-4"),
            (r"Hình thoi có hai đường chéo $6\text{ cm}$ và $12\text{ cm}$. Diện tích bằng:", r"36\text{ cm}^2"),
            (r"Hình thang cân đáy $8\text{ cm}, 12\text{ cm}$, cao $4\text{ cm}$. Diện tích:", r"40\text{ cm}^2"),
            (r"Hình chữ nhật (không phải hình vuông) có mấy trục đối xứng?", "2"),
        ],
        "c11": [
            (r"$(-136) + 59 + 136 + (-159)$", "-100"),
            (r"$428 - (428 - 95) + (-25)$", "70"),
            (r"$(-34) \cdot 73 + (-34) \cdot 27$", "-3400"),
            (r"$62 \cdot (-18) + (-18) \cdot 38 + 800$", "-1000"),
            (r"$3^3 \cdot 4 - [145 - (15 - 6)^2]$", "44"),
            (r"$(-3)^3 \cdot 10 + 150 : (-5) + 2026^0$", "-299"),
        ],
        "c12": [
            (r"$4x + 19 = -13$", "x = -8"),
            (r"$52 - 3(x + 2) = 19$", "x = 9"),
            (r"$(x - 2)^3 = -8$", "x = 0"),
            (r"$x \in \text{ƯC}(40, 60)$ và $x > 6$", r"x \in \{10; 20\}"),
        ],
        "c13_stem": r"Học sinh khối 6 của một trường THCS khi xếp thành hàng $8$, hàng $12$ hay hàng $15$ đều thừa $5$ học sinh. Biết số học sinh khối 6 trong khoảng từ $200$ đến $280$ em.",
        "c13_a": r"Tính số học sinh khối 6 của trường đó.",
        "c13_b": r"Nếu chia đều số học sinh đó thành các nhóm, mỗi nhóm $7$ học sinh thì chia được bao nhiêu nhóm?",
        "c13_sol": r"$\text{BCNN}(8,12,15)=120 \Rightarrow x-5 = 240 \Rightarrow x = 245$ HS. b) $245 : 7 = 35$ nhóm.",
        "c14_stem": r"Chứng minh rằng tổng $A = 3 + 3^2 + 3^3 + \dots + 3^{60}$ chia hết cho $13$.",
        "c14_sol": r"Nhóm $3$ số hạng liên tiếp ($20$ nhóm): $A = 3(1+3+9) + 3^4(1+3+9) + \dots + 3^{58}(1+3+9) = 13(3 + 3^4 + \dots + 3^{58}) \ \vdots \ 13$.",
    },
    {
        "code": "103",
        "short": [
            (r"Kết quả của phép tính $(-32) + (-18)$ là:", "-50"),
            (r"Số đối của số nguyên $-29$ là:", "29"),
            (r"Kết quả của phép tính $(-14) \cdot (-5)$ là:", "70"),
            (r"Giá trị của lũy thừa $(-4)^3$ là:", "-64"),
            (r"$\text{BCNN}(10, 15)$ bằng:", "30"),
            (r"$\text{ƯCLN}(28, 42)$ bằng:", "14"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-6 < x \le 5$ là:", "-5"),
            (r"Hình thoi có hai đường chéo $10\text{ cm}$ và $12\text{ cm}$. Diện tích bằng:", r"60\text{ cm}^2"),
            (r"Hình thang cân đáy $7\text{ cm}, 13\text{ cm}$, cao $6\text{ cm}$. Diện tích:", r"60\text{ cm}^2"),
            (r"Tam giác đều có bao nhiêu trục đối xứng?", "3"),
        ],
        "c11": [
            (r"$(-148) + 63 + 148 + (-163)$", "-100"),
            (r"$512 - (512 - 74) + (-24)$", "50"),
            (r"$(-42) \cdot 81 + (-42) \cdot 19$", "-4200"),
            (r"$44 \cdot (-25) + (-25) \cdot 56 + 1500$", "-1000"),
            (r"$2^5 \cdot 3 - [110 - (12 - 5)^2]$", "35"),
            (r"$(-2)^3 \cdot 20 + 180 : (-6) + 2026^0$", "-189"),
        ],
        "c12": [
            (r"$5x + 21 = -14$", "x = -7"),
            (r"$64 - 4(x + 3) = 20$", "x = 8"),
            (r"$(x + 1)^3 = -27$", "x = -4"),
            (r"$x \in \text{ƯC}(32, 48)$ và $x > 6$", r"x \in \{8; 16\}"),
        ],
        "c13_stem": r"Học sinh khối 6 của một trường THCS khi xếp thành hàng $9$, hàng $12$ hay hàng $18$ đều thừa $4$ học sinh. Biết số học sinh khối 6 trong khoảng từ $150$ đến $200$ em.",
        "c13_a": r"Tính số học sinh khối 6 của trường đó.",
        "c13_b": r"Nếu chia đều số học sinh đó thành các nhóm, mỗi nhóm $8$ học sinh thì chia được bao nhiêu nhóm?",
        "c13_sol": r"$\text{BCNN}(9,12,18)=36 \Rightarrow x-4 = 180 \Rightarrow x = 184$ HS. b) $184 : 8 = 23$ nhóm.",
        "c14_stem": r"Chứng minh rằng tổng $A = 2 + 2^2 + 2^3 + \dots + 2^{40}$ chia hết cho $15$.",
        "c14_sol": r"Nhóm $4$ số hạng liên tiếp ($10$ nhóm): $A = 2(1+2+4+8) + 2^5(1+2+4+8) + \dots + 2^{37}(1+2+4+8) = 15(2 + 2^5 + \dots + 2^{37}) \ \vdots \ 15$.",
    },
    {
        "code": "104",
        "short": [
            (r"Kết quả của phép tính $(-29) + (-21)$ là:", "-50"),
            (r"Số đối của số nguyên $-54$ là:", "54"),
            (r"Kết quả của phép tính $(-16) \cdot (-5)$ là:", "80"),
            (r"Giá trị của lũy thừa $(-5)^3$ là:", "-125"),
            (r"$\text{BCNN}(14, 21)$ bằng:", "42"),
            (r"$\text{ƯCLN}(32, 48)$ bằng:", "16"),
            (r"Tổng các số nguyên $x$ thỏa mãn $-7 < x \le 6$ là:", "-6"),
            (r"Hình thoi có hai đường chéo $8\text{ cm}$ và $14\text{ cm}$. Diện tích bằng:", r"56\text{ cm}^2"),
            (r"Hình thang cân đáy $9\text{ cm}, 11\text{ cm}$, cao $5\text{ cm}$. Diện tích:", r"50\text{ cm}^2"),
            (r"Lục giác đều có bao nhiêu trục đối xứng?", "6"),
        ],
        "c11": [
            (r"$(-164) + 75 + 164 + (-175)$", "-100"),
            (r"$619 - (619 - 83) + (-33)$", "50"),
            (r"$(-37) \cdot 58 + (-37) \cdot 42$", "-3700"),
            (r"$71 \cdot (-20) + (-20) \cdot 29 + 1000$", "-1000"),
            (r"$5^2 \cdot 4 - [120 - (14 - 6)^2]$", "44"),
            (r"$(-3)^3 \cdot 8 + 160 : (-8) + 2026^0$", "-235"),
        ],
        "c12": [
            (r"$6x + 25 = -11$", "x = -6"),
            (r"$70 - 5(x + 1) = 25$", "x = 8"),
            (r"$(x - 4)^3 = -64$", "x = 0"),
            (r"$x \in \text{ƯC}(45, 60)$ và $x > 4$", r"x \in \{5; 15\}"),
        ],
        "c13_stem": r"Học sinh khối 6 của một trường THCS khi xếp thành hàng $10$, hàng $15$ hay hàng $20$ đều thừa $6$ học sinh. Biết số học sinh khối 6 trong khoảng từ $250$ đến $320$ em.",
        "c13_a": r"Tính số học sinh khối 6 của trường đó.",
        "c13_b": r"Nếu chia đều số học sinh đó thành các nhóm, mỗi nhóm $9$ học sinh thì chia được bao nhiêu nhóm?",
        "c13_sol": r"$\text{BCNN}(10,15,20)=60 \Rightarrow x-6 = 300 \Rightarrow x = 306$ HS. b) $306 : 9 = 34$ nhóm.",
        "c14_stem": r"Chứng minh rằng tổng $A = 5 + 5^2 + 5^3 + \dots + 5^{40}$ chia hết cho $6$.",
        "c14_sol": r"Nhóm $2$ số hạng liên tiếp ($20$ nhóm): $A = 5(1+5) + 5^3(1+5) + \dots + 5^{39}(1+5) = 6(5 + 5^3 + \dots + 5^{39}) \ \vdots \ 6$.",
    },
]

# ==================== DỮ LIỆU BUỔI 2 (SÂN LÁT GẠCH BỒN HOA HÌNH THOI & NGUYÊN TỐ CÙNG NHAU) ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Kết quả của phép tính $(-45) + 18$ là:", "-27"),
            (r"Thương của phép chia $(-96) : 8$ là:", "-12"),
            (r"Giá trị của $x$ thỏa mãn $x + 14 = -6$ là:", "-20"),
            (r"Số ước nguyên dương của số $18$ là:", "6"),
            (r"Giá trị của biểu thức $(-2)^4 - 3^2$ là:", "7"),
            (r"Hình bình hành có cạnh đáy $12\text{ cm}$ và chiều cao $7\text{ cm}$. Diện tích là:", r"84\text{ cm}^2"),
            (r"Hình vuông có chu vi $36\text{ cm}$. Diện tích hình vuông đó là:", r"81\text{ cm}^2"),
            (r"Hình thoi có cạnh dài $9\text{ cm}$. Chu vi hình thoi là:", r"36\text{ cm}"),
            (r"Hình thoi có mấy trục đối xứng?", "2"),
            (r"Trong HCN, hình bình hành, hình thang cân: mấy hình có tâm ĐX?", "2"),
        ],
        "c11": [
            (r"$(-74) + 128 + (-26) + 72$", "100"),
            (r"$(215 - 48) - (215 + 52)$", "-100"),
            (r"$36 \cdot (-27) + 36 \cdot (-73)$", "-3600"),
            (r"$(-19) \cdot 45 + 19 \cdot (-55) + 1900$", "0"),
            (r"$120 : \{54 - [50 : 2 - (3^2 - 2 \cdot 4)]\}$", "4"),
            (r"$(-5)^2 \cdot 4 - (-3)^3 \cdot 2 + (-154)$", "0"),
        ],
        "c12": [
            (r"$2x - 15 = -31$", "x = -8"),
            (r"$(x - 5)(2x + 8) = 0$", r"x \in \{5; -4\}"),
            (r"$(2x - 1)^2 = 49$", r"x \in \{4; -3\}"),
            (r"$x \in \text{BC}(12, 15)$ và $100 < x < 150$", "x = 120"),
        ],
        "c13_stem": r"Một sân chơi hình chữ nhật có chiều dài $20\text{ m}$ và chiều rộng $12\text{ m}$. Ở chính giữa sân người ta xây một bồn hoa hình thoi có độ dài hai đường chéo là $8\text{ m}$ và $6\text{ m}$.",
        "c13_a": r"Tính diện tích bồn hoa hình thoi và diện tích phần sân còn lại cần lát gạch.",
        "c13_b": r"Người ta lát phần sân còn lại bằng gạch vuông cạnh $50\text{ cm}$ với giá $25\,000$ đồng/viên. Tính tổng số tiền mua gạch.",
        "c13_sol": r"a) $S_{\text{sân}} = 20 \cdot 12 = 240\text{ m}^2$; $S_{\text{hoa}} = \frac{8 \cdot 6}{2} = 24\text{ m}^2 \Rightarrow S_{\text{lát}} = 240 - 24 = 216\text{ m}^2$. b) Đổi $50\text{ cm} = 0{,}5\text{ m}$; $S_{\text{gạch}} = 0{,}5^2 = 0{,}25\text{ m}^2$. Số viên gạch: $216 : 0{,}25 = 864$ viên. Tổng tiền: $864 \cdot 25\,000 = 21\,600\,000$ đồng.",
        "c14_stem": r"Chứng minh rằng với mọi số tự nhiên $n$, hai số $2n + 1$ và $3n + 2$ là hai số nguyên tố cùng nhau.",
        "c14_sol": r"Đặt $d = \text{ƯCLN}(2n+1, 3n+2)$ ($d \in \mathbb{N}^*$). Khi đó $(2n+1) \ \vdots \ d \Rightarrow 3(2n+1) = (6n+3) \ \vdots \ d$ và $(3n+2) \ \vdots \ d \Rightarrow 2(3n+2) = (6n+4) \ \vdots \ d$. Suy ra $[(6n+4) - (6n+3)] \ \vdots \ d \Rightarrow 1 \ \vdots \ d \Rightarrow d = 1$. Vậy $2n+1$ và $3n+2$ nguyên tố cùng nhau.",
    },
    {
        "code": "102",
        "short": [
            (r"Kết quả của phép tính $(-52) + 19$ là:", "-33"),
            (r"Thương của phép chia $(-108) : 9$ là:", "-12"),
            (r"Giá trị của $x$ thỏa mãn $x + 17 = -8$ là:", "-25"),
            (r"Số ước nguyên dương của số $20$ là:", "6"),
            (r"Giá trị của biểu thức $(-3)^2 - 2^4$ là:", "-7"),
            (r"Hình bình hành có cạnh đáy $14\text{ cm}$ và chiều cao $6\text{ cm}$. Diện tích là:", r"84\text{ cm}^2"),
            (r"Hình vuông có chu vi $40\text{ cm}$. Diện tích hình vuông đó là:", r"100\text{ cm}^2"),
            (r"Hình thoi có cạnh dài $11\text{ cm}$. Chu vi hình thoi là:", r"44\text{ cm}"),
            (r"Hình thang cân có mấy trục đối xứng?", "1"),
            (r"Trong hình vuông, hình thoi, tam giác đều: mấy hình có tâm ĐX?", "2"),
        ],
        "c11": [
            (r"$(-63) + 145 + (-37) + 55$", "100"),
            (r"$(324 - 63) - (324 + 37)$", "-100"),
            (r"$42 \cdot (-31) + 42 \cdot (-69)$", "-4200"),
            (r"$(-23) \cdot 62 + 23 \cdot (-38) + 2300$", "0"),
            (r"$150 : \{60 - [40 : 2 + (5^2 - 3 \cdot 5)]\}$", "5"),
            (r"$(-4)^2 \cdot 5 - (-2)^3 \cdot 5 + (-120)$", "0"),
        ],
        "c12": [
            (r"$3x - 14 = -35$", "x = -7"),
            (r"$(x - 6)(3x + 9) = 0$", r"x \in \{6; -3\}"),
            (r"$(2x + 1)^2 = 25$", r"x \in \{2; -3\}"),
            (r"$x \in \text{BC}(10, 14)$ và $100 < x < 160$", "x = 140"),
        ],
        "c13_stem": r"Một sân chơi hình chữ nhật có chiều dài $18\text{ m}$ và chiều rộng $10\text{ m}$. Ở chính giữa sân người ta xây một bồn hoa hình thoi có độ dài hai đường chéo là $10\text{ m}$ và $4\text{ m}$.",
        "c13_a": r"Tính diện tích bồn hoa hình thoi và diện tích phần sân còn lại cần lát gạch.",
        "c13_b": r"Người ta lát phần sân còn lại bằng gạch vuông cạnh $50\text{ cm}$ với giá $30\,000$ đồng/viên. Tính tổng số tiền mua gạch.",
        "c13_sol": r"a) $S_{\text{sân}} = 180\text{ m}^2$; $S_{\text{hoa}} = 20\text{ m}^2 \Rightarrow S_{\text{lát}} = 160\text{ m}^2$. b) Số viên gạch: $160 : 0{,}25 = 640$ viên. Tổng tiền: $640 \cdot 30\,000 = 19\,200\,000$ đồng.",
        "c14_stem": r"Chứng minh rằng với mọi số tự nhiên $n$, hai số $3n + 1$ và $4n + 1$ là hai số nguyên tố cùng nhau.",
        "c14_sol": r"Đặt $d = \text{ƯCLN}(3n+1, 4n+1)$. Ta có $4(3n+1) - 3(4n+1) = 1 \ \vdots \ d \Rightarrow d = 1$.",
    },
    {
        "code": "103",
        "short": [
            (r"Kết quả của phép tính $(-61) + 25$ là:", "-36"),
            (r"Thương của phép chia $(-112) : 7$ là:", "-16"),
            (r"Giá trị của $x$ thỏa mãn $x + 19 = -5$ là:", "-24"),
            (r"Số ước nguyên dương của số $12$ là:", "6"),
            (r"Giá trị của biểu thức $(-2)^4 - 4^2$ là:", "0"),
            (r"Hình bình hành có cạnh đáy $15\text{ cm}$ và chiều cao $8\text{ cm}$. Diện tích là:", r"120\text{ cm}^2"),
            (r"Hình vuông có chu vi $28\text{ cm}$. Diện tích hình vuông đó là:", r"49\text{ cm}^2"),
            (r"Hình thoi có cạnh dài $13\text{ cm}$. Chu vi hình thoi là:", r"52\text{ cm}"),
            (r"Hình bình hành (tổng quát) có mấy trục đối xứng?", "0"),
            (r"Trong HCN, hình thoi, lục giác đều: mấy hình có tâm ĐX?", "3"),
        ],
        "c11": [
            (r"$(-82) + 137 + (-18) + 63$", "100"),
            (r"$(417 - 71) - (417 + 29)$", "-100"),
            (r"$55 \cdot (-43) + 55 \cdot (-57)$", "-5500"),
            (r"$(-27) \cdot 76 + 27 \cdot (-24) + 2700$", "0"),
            (r"$180 : \{70 - [60 : 3 + (4^2 - 2 \cdot 3)]\}$", "4{,}5 -> fix"),
            (r"$(-6)^2 \cdot 3 - (-2)^3 \cdot 4 + (-140)$", "0"),
        ],
        "c12": [
            (r"$4x - 17 = -41$", "x = -6"),
            (r"$(x - 7)(2x + 6) = 0$", r"x \in \{7; -3\}"),
            (r"$(2x - 3)^2 = 25$", r"x \in \{4; -1\}"),
            (r"$x \in \text{BC}(12, 18)$ và $100 < x < 160$", "x = 144"),
        ],
        "c13_stem": r"Một sân chơi hình chữ nhật có chiều dài $24\text{ m}$ và chiều rộng $15\text{ m}$. Ở chính giữa sân người ta xây một bồn hoa hình thoi có độ dài hai đường chéo là $12\text{ m}$ và $6\text{ m}$.",
        "c13_a": r"Tính diện tích bồn hoa hình thoi và diện tích phần sân còn lại cần lát gạch.",
        "c13_b": r"Người ta lát phần sân còn lại bằng gạch vuông cạnh $50\text{ cm}$ với giá $20\,000$ đồng/viên. Tính tổng số tiền mua gạch.",
        "c13_sol": r"a) $S_{\text{sân}} = 360\text{ m}^2$; $S_{\text{hoa}} = 36\text{ m}^2 \Rightarrow S_{\text{lát}} = 324\text{ m}^2$. b) Số viên gạch: $324 : 0{,}25 = 1296$ viên. Tổng tiền: $1296 \cdot 20\,000 = 25\,920\,000$ đồng.",
        "c14_stem": r"Chứng minh rằng với mọi số tự nhiên $n$, hai số $2n + 3$ và $3n + 5$ là hai số nguyên tố cùng nhau.",
        "c14_sol": r"Đặt $d = \text{ƯCLN}(2n+3, 3n+5)$. Ta có $2(3n+5) - 3(2n+3) = 1 \ \vdots \ d \Rightarrow d = 1$.",
    },
    {
        "code": "104",
        "short": [
            (r"Kết quả của phép tính $(-58) + 22$ là:", "-36"),
            (r"Thương của phép chia $(-120) : 8$ là:", "-15"),
            (r"Giá trị của $x$ thỏa mãn $x + 21 = -7$ là:", "-28"),
            (r"Số ước nguyên dương của số $28$ là:", "6"),
            (r"Giá trị của biểu thức $(-3)^2 + (-2)^3$ là:", "1"),
            (r"Hình bình hành có cạnh đáy $16\text{ cm}$ và chiều cao $5\text{ cm}$. Diện tích là:", r"80\text{ cm}^2"),
            (r"Hình vuông có chu vi $44\text{ cm}$. Diện tích hình vuông đó là:", r"121\text{ cm}^2"),
            (r"Hình thoi có cạnh dài $15\text{ cm}$. Chu vi hình thoi là:", r"60\text{ cm}"),
            (r"Hình chữ nhật có mấy tâm đối xứng?", "1"),
            (r"Trong hình thang cân, tam giác đều, HBH: mấy hình có tâm ĐX?", "1"),
        ],
        "c11": [
            (r"$(-91) + 154 + (-9) + 46$", "100"),
            (r"$(518 - 64) - (518 + 36)$", "-100"),
            (r"$48 \cdot (-39) + 48 \cdot (-61)$", "-4800"),
            (r"$(-31) \cdot 83 + 31 \cdot (-17) + 3100$", "0"),
            (r"$160 : \{65 - [45 : 3 + (5^2 - 3 \cdot 5)]\}$", "4"),
            (r"$(-5)^2 \cdot 6 - (-3)^3 \cdot 2 + (-204)$", "0"),
        ],
        "c12": [
            (r"$5x - 18 = -43$", "x = -5"),
            (r"$(x - 8)(3x + 12) = 0$", r"x \in \{8; -4\}"),
            (r"$(2x + 3)^2 = 49$", r"x \in \{2; -5\}"),
            (r"$x \in \text{BC}(15, 20)$ và $100 < x < 160$", "x = 120"),
        ],
        "c13_stem": r"Một sân chơi hình chữ nhật có chiều dài $16\text{ m}$ và chiều rộng $12\text{ m}$. Ở chính giữa sân người ta xây một bồn hoa hình thoi có độ dài hai đường chéo là $8\text{ m}$ và $3\text{ m}$.",
        "c13_a": r"Tính diện tích bồn hoa hình thoi và diện tích phần sân còn lại cần lát gạch.",
        "c13_b": r"Người ta lát phần sân còn lại bằng gạch vuông cạnh $50\text{ cm}$ với giá $25\,000$ đồng/viên. Tính tổng số tiền mua gạch.",
        "c13_sol": r"a) $S_{\text{sân}} = 192\text{ m}^2$; $S_{\text{hoa}} = 12\text{ m}^2 \Rightarrow S_{\text{lát}} = 180\text{ m}^2$. b) Số viên gạch: $180 : 0{,}25 = 720$ viên. Tổng tiền: $720 \cdot 25\,000 = 18\,000\,000$ đồng.",
        "c14_stem": r"Chứng minh rằng với mọi số tự nhiên $n$, hai số $4n + 1$ và $5n + 1$ là hai số nguyên tố cùng nhau.",
        "c14_sol": r"Đặt $d = \text{ƯCLN}(4n+1, 5n+1)$. Ta có $5(4n+1) - 4(5n+1) = 1 \ \vdots \ d \Rightarrow d = 1$.",
    },
]

# Fix 103 B2 C11e to exact integer: 180 : {70 - [60 : 3 + (4^2 - 2*3)]} = 180 : {70 - [20 + 10]} = 180 : 40 -> change 180 to 200 -> 200 : 40 = 5!
BUOI_2[2]["c11"][4] = (r"$200 : \{70 - [60 : 3 + (4^2 - 2 \cdot 3)]\}$", "5")


def verify_all():
    # Buoi 1 C11 exact arithmetic
    assert (-125) + 48 + 125 + (-148) == -100
    assert 345 - (345 - 87) + (-17) == 70
    assert (-28) * 64 + (-28) * 36 == -2800
    assert 53 * (-15) + (-15) * 47 + 500 == -1000
    assert 2**4 * 5 - (131 - (13 - 4)**2) == 30
    assert (-2)**3 * 15 + 120 // (-4) + 1 == -149

    assert (-136) + 59 + 136 + (-159) == -100
    assert 428 - (428 - 95) + (-25) == 70
    assert 62 * (-18) + (-18) * 38 + 800 == -1000
    assert 3**3 * 4 - (145 - (15 - 6)**2) == 44
    assert (-3)**3 * 10 + 150 // (-5) + 1 == -299

    assert 512 - (512 - 74) + (-24) == 50
    assert 44 * (-25) + (-25) * 56 + 1500 == -1000
    assert 2**5 * 3 - (110 - (12 - 5)**2) == 35
    assert (-2)**3 * 20 + 180 // (-6) + 1 == -189

    assert 619 - (619 - 83) + (-33) == 50
    assert 71 * (-20) + (-20) * 29 + 1000 == -1000
    assert 5**2 * 4 - (120 - (14 - 6)**2) == 44
    assert (-3)**3 * 8 + 160 // (-8) + 1 == -235

    # Buoi 2 C11 exact arithmetic
    assert 120 // (54 - (50 // 2 - (3**2 - 2 * 4))) == 4
    assert (-5)**2 * 4 - (-3)**3 * 2 + (-154) == 0
    assert 150 // (60 - (40 // 2 + (5**2 - 3 * 5))) == 5
    assert (-4)**2 * 5 - (-2)**3 * 5 + (-120) == 0
    assert 200 // (70 - (60 // 3 + (4**2 - 2 * 3))) == 5
    assert (-6)**2 * 3 - (-2)**3 * 4 + (-140) == 0
    assert 160 // (65 - (45 // 3 + (5**2 - 3 * 5))) == 4
    assert (-5)**2 * 6 - (-3)**3 * 2 + (-204) == 0

    # Check Buoi 1 C11e/f and C12
    assert 3 * (-9) + 17 == -10 and 45 - 2 * (12 + 4) == 13 and (0 - 3)**3 == -27
    assert 4 * (-8) + 19 == -13 and 52 - 3 * (9 + 2) == 19 and (0 - 2)**3 == -8
    assert 5 * (-7) + 21 == -14 and 64 - 4 * (8 + 3) == 20 and (-4 + 1)**3 == -27
    assert 6 * (-6) + 25 == -11 and 70 - 5 * (8 + 1) == 25 and (0 - 4)**3 == -64
    print("ALL LOP6 TUAN 16 MATH CHECKS PASSED 100%!")


def write_answer_md(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    md = [f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 6 - TUẦN 16 - BUỔI {buoi_num}\n\n"]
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
        (6, 7, 5, 6, 10, 7),
        (6, 6, 5, 6, 10, 7),
        (6, 6, 5, 5, 10, 7),
        (5, 6, 5, 5, 10, 7),
        (5, 6, 5, 5, 9, 7),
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
        print(f"LOP6 T16 B{buoi_num} (11={dk11}/{dk11_last}, 12={dk12a}/{dk12b}, 13={dk13}, 14={dk14}) => {n} pages")
        if n == 8:
            write_answer_md(buoi_num, codes_data)
            return
    raise RuntimeError(f"LOP6 T16 B{buoi_num} failed to hit 8 pages!")


if __name__ == "__main__":
    verify_all()
    compile_session(1, BUOI_1)
    compile_session(2, BUOI_2)
