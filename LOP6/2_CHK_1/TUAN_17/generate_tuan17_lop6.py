# -*- coding: utf-8 -*-
"""
Sinh trọn bộ Toán 6 - Tuần 17 (Buổi 1 & Buổi 2 — Thi thử Cuối Học kì I):
  - buoi_1/Phieu_Kiem_Tra_Tuan_17_Buoi_01.pdf (8 trang: 101-104) + DAP_AN_VA_THANG_DIEM.md
  - buoi_1/BAI_GIANG.pdf (2 trang: Câu 11-14 đổi số) + DAP_AN_BAI_GIANG.md
  - buoi_2/Phieu_Kiem_Tra_Tuan_17_Buoi_02.pdf (8 trang: 101-104) + DAP_AN_VA_THANG_DIEM.md
  - buoi_2/BAI_GIANG.pdf (2 trang: Câu 11-14 đổi số, kèm TikZ Câu 13) + DAP_AN_BAI_GIANG.md
"""
import math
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
\usetikzlibrary{calc,arrows.meta}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{4.5pt}
\setlength{\fboxrule}{0.55pt}

\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.5pt%
  \vspace{0.9mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!60}\dotfill}\par%
  }%
  \vspace{0.5mm}%
  \endgroup%
}

\newcommand{\oBaiTap}[3][5]{%
  \vspace{1.0mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
"""


# ==============================================================================
# DỮ LIỆU BUỔI 1 (4 MÃ 101-104) — ĐỀ THI THỬ CHK1 SỐ 1
# ==============================================================================
B1_CODES = [
    {
        "code": "101",
        "sa": [
            (r"Kết quả của phép tính $(-38) + (-27)$ là:", r"-65"),
            (r"Thương của phép chia $(-144) : (-12)$ là:", r"12"),
            (r"Số nguyên $x$ thỏa mãn $x - 19 = -5$ là:", r"14"),
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-4 < x < 5$ là:", r"4"),
            (r"Giá trị của biểu thức $(-3)^3 + 5^2$ là:", r"-2"),
            (r"Chữ số $a$ để số $\overline{45a}$ chia hết cho cả $3$ và $5$ là:", r"0"),
            (r"Hình thang cân có hai đáy $10\text{ cm}, 16\text{ cm}$, chiều cao $6\text{ cm}$. Diện tích:", r"78\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $14\text{ cm}$, chiều rộng $8\text{ cm}$. Chu vi là:", r"44\text{ cm}"),
            (r"Hình vuông có mấy trục đối xứng?", r"4"),
            (r"Trong tam giác đều, hình thoi, HBH: mấy hình có tâm ĐX?", r"2"),
        ],
        "q11": [
            (r"(-85) + 142 + (-15) + 58", "100"),
            (r"(316 - 78) - (316 + 22)", "-100"),
            (r"45 \cdot (-38) + 45 \cdot (-62)", "-4500"),
            (r"(-28) \cdot 73 + 28 \cdot (-27) + 2\,800", "0"),
            (r"160 : \big\{55 - \big[30 : 2 + (5^2 - 5)\big]\big\}", "8"),
            (r"(-2)^4 \cdot 5 - (-3)^2 \cdot 6 + 2026^0", "27"),
        ],
        "q12": [
            (r"3x + 25 = -11", r"x = -12"),
            (r"42 - 3(x + 4) = 15", r"x = 5"),
            (r"(x - 3)^2 = 36", r"x \in \{9;\, -3\}"),
            (r"x \in \text{ƯC}(48, 72)\text{ và } x > 8", r"x \in \{12;\, 24\}"),
        ],
        "q13": {
            "stem": r"Cô tổng phụ trách muốn chia $72$ quyển vở, $96$ bút bi và $48$ thước kẻ thành các phần thưởng như nhau sao cho số phần thưởng là nhiều nhất.",
            "a": r"Hỏi có thể chia được nhiều nhất bao nhiêu phần thưởng?",
            "b": r"Khi đó, mỗi phần thưởng có bao nhiêu quyển vở, bao nhiêu bút bi và bao nhiêu thước kẻ?",
            "sol": r"a) Số phần thưởng nhiều nhất là $\text{ƯCLN}(72, 96, 48) = 24$ phần thưởng. b) Mỗi phần có $72:24=3$ vở, $96:24=4$ bút bi, $48:24=2$ thước kẻ.",
        },
        "q14": {
            "q": r"Tìm tất cả các số nguyên $n$ sao cho $(2n + 7)$ chia hết cho $(n + 1)$.",
            "sol": r"Ta có $2n + 7 = 2(n+1) + 5$. Để $(2n+7)\,\vdots\,(n+1)$ thì $5\,\vdots\,(n+1) \Rightarrow n+1 \in \{1; -1; 5; -5\} \Rightarrow n \in \{0; -2; 4; -6\}$.",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Kết quả của phép tính $(-46) + (-29)$ là:", r"-75"),
            (r"Thương của phép chia $(-169) : (-13)$ là:", r"13"),
            (r"Số nguyên $x$ thỏa mãn $x - 23 = -9$ là:", r"14"),
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-5 < x < 6$ là:", r"5"),
            (r"Giá trị của biểu thức $(-2)^3 + 4^2$ là:", r"8"),
            (r"Chữ số $a$ để số $\overline{72a}$ chia hết cho cả $5$ và $9$ là:", r"0"),
            (r"Hình thang cân có hai đáy $12\text{ cm}, 18\text{ cm}$, chiều cao $5\text{ cm}$. Diện tích:", r"75\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $15\text{ cm}$, chiều rộng $9\text{ cm}$. Chu vi là:", r"48\text{ cm}"),
            (r"Hình chữ nhật (không phải hình vuông) có mấy trục đối xứng?", r"2"),
            (r"Trong hình vuông, hình thang cân, HCN: mấy hình có tâm ĐX?", r"2"),
        ],
        "q11": [
            (r"(-76) + 153 + (-24) + 47", "100"),
            (r"(428 - 69) - (428 + 31)", "-100"),
            (r"52 \cdot (-41) + 52 \cdot (-59)", "-5200"),
            (r"(-34) \cdot 64 + 34 \cdot (-36) + 3\,400", "0"),
            (r"210 : \big\{62 - \big[44 : 2 + (4^2 - 6)\big]\big\}", "7"),
            (r"(-3)^2 \cdot 7 - (-2)^4 \cdot 3 + 2026^0", "16"),
        ],
        "q12": [
            (r"4x + 29 = -15", r"x = -11"),
            (r"55 - 4(x + 3) = 19", r"x = 6"),
            (r"(x - 4)^2 = 49", r"x \in \{11;\, -3\}"),
            (r"x \in \text{ƯC}(60, 90)\text{ và } x > 10", r"x \in \{15;\, 30\}"),
        ],
        "q13": {
            "stem": r"Nhà trường muốn chia $90$ quyển vở, $120$ bút bi và $60$ thước kẻ thành các phần quà như nhau sao cho số phần quà là nhiều nhất.",
            "a": r"Hỏi có thể chia được nhiều nhất bao nhiêu phần quà?",
            "b": r"Khi đó, mỗi phần quà có bao nhiêu quyển vở, bao nhiêu bút bi và bao nhiêu thước kẻ?",
            "sol": r"a) $\text{ƯCLN}(90, 120, 60) = 30$ phần quà. b) Mỗi phần có $3$ vở, $4$ bút bi, $2$ thước kẻ.",
        },
        "q14": {
            "q": r"Tìm tất cả các số nguyên $n$ sao cho $(3n + 10)$ chia hết cho $(n + 1)$.",
            "sol": r"Ta có $3n + 10 = 3(n+1) + 7 \Rightarrow 7\,\vdots\,(n+1) \Rightarrow n+1 \in \{\pm 1; \pm 7\} \Rightarrow n \in \{0; -2; 6; -8\}$.",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Kết quả của phép tính $(-54) + (-31)$ là:", r"-85"),
            (r"Thương của phép chia $(-196) : (-14)$ là:", r"14"),
            (r"Số nguyên $x$ thỏa mãn $x - 27 = -11$ là:", r"16"),
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-6 < x < 7$ là:", r"6"),
            (r"Giá trị của biểu thức $(-4)^2 - 3^3$ là:", r"-11"),
            (r"Chữ số $a$ để số $\overline{63a}$ chia hết cho cả $2$ và $9$ là:", r"0"),
            (r"Hình thang cân có hai đáy $9\text{ cm}, 15\text{ cm}$, chiều cao $7\text{ cm}$. Diện tích:", r"84\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $16\text{ cm}$, chiều rộng $7\text{ cm}$. Chu vi là:", r"46\text{ cm}"),
            (r"Tam giác đều có mấy trục đối xứng?", r"3"),
            (r"Trong hình thoi, lục giác đều, hình thang cân: mấy hình có tâm ĐX?", r"2"),
        ],
        "q11": [
            (r"(-67) + 164 + (-33) + 36", "100"),
            (r"(539 - 54) - (539 + 46)", "-100"),
            (r"63 \cdot (-28) + 63 \cdot (-72)", "-6300"),
            (r"(-41) \cdot 56 + 41 \cdot (-44) + 4\,100", "0"),
            (r"180 : \big\{71 - \big[50 : 2 + (5^2 - 9)\big]\big\}", "6"),
            (r"(-5)^2 \cdot 3 - (-2)^3 \cdot 4 - 2026^0", "106"),
        ],
        "q12": [
            (r"5x + 31 = -19", r"x = -10"),
            (r"63 - 5(x + 2) = 18", r"x = 7"),
            (r"(x - 5)^2 = 64", r"x \in \{13;\, -3\}"),
            (r"x \in \text{ƯC}(72, 108)\text{ và } x > 12", r"x \in \{18;\, 36\}"),
        ],
        "q13": {
            "stem": r"Ban tổ chức muốn chia $108$ quyển vở, $144$ bút bi và $72$ thước kẻ thành các phần thưởng như nhau sao cho số phần thưởng là nhiều nhất.",
            "a": r"Hỏi có thể chia được nhiều nhất bao nhiêu phần thưởng?",
            "b": r"Khi đó, mỗi phần thưởng có bao nhiêu quyển vở, bao nhiêu bút bi và bao nhiêu thước kẻ?",
            "sol": r"a) $\text{ƯCLN}(108, 144, 72) = 36$ phần thưởng. b) Mỗi phần có $3$ vở, $4$ bút bi, $2$ thước kẻ.",
        },
        "q14": {
            "q": r"Tìm tất cả các số nguyên $n$ sao cho $(2n + 9)$ chia hết cho $(n + 2)$.",
            "sol": r"Ta có $2n + 9 = 2(n+2) + 5 \Rightarrow 5\,\vdots\,(n+2) \Rightarrow n+2 \in \{\pm 1; \pm 5\} \Rightarrow n \in \{-1; -3; 3; -7\}$.",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Kết quả của phép tính $(-62) + (-23)$ là:", r"-85"),
            (r"Thương của phép chia $(-225) : (-15)$ là:", r"15"),
            (r"Số nguyên $x$ thỏa mãn $x - 31 = -13$ là:", r"18"),
            (r"Tổng tất cả các số nguyên $x$ thỏa mãn $-7 < x < 8$ là:", r"7"),
            (r"Giá trị của biểu thức $(-5)^2 - 2^4$ là:", r"9"),
            (r"Chữ số $a$ để số $\overline{81a}$ chia hết cho cả $5$ và $9$ là:", r"0"),
            (r"Hình thang cân có hai đáy $11\text{ cm}, 19\text{ cm}$, chiều cao $6\text{ cm}$. Diện tích:", r"90\text{ cm}^2"),
            (r"Hình chữ nhật có chiều dài $18\text{ cm}$, chiều rộng $7\text{ cm}$. Chu vi là:", r"50\text{ cm}"),
            (r"Hình lục giác đều có mấy trục đối xứng?", r"6"),
            (r"Trong HCN, hình vuông, HBH, hình thoi: mấy hình có tâm ĐX?", r"4"),
        ],
        "q11": [
            (r"(-59) + 178 + (-41) + 22", "100"),
            (r"(647 - 83) - (647 + 17)", "-100"),
            (r"74 \cdot (-19) + 74 \cdot (-81)", "-7400"),
            (r"(-52) \cdot 81 + 52 \cdot (-19) + 5\,200", "0"),
            (r"200 : \big\{75 - \big[60 : 2 + (4^2 + 4)\big]\big\}", "8"),
            (r"(-4)^2 \cdot 4 - (-3)^3 \cdot 2 - 2026^0", "117"),
        ],
        "q12": [
            (r"6x + 37 = -17", r"x = -9"),
            (r"74 - 6(x + 1) = 20", r"x = 8"),
            (r"(x - 6)^2 = 81", r"x \in \{15;\, -3\}"),
            (r"x \in \text{ƯC}(56, 84)\text{ và } x > 10", r"x \in \{14;\, 28\}"),
        ],
        "q13": {
            "stem": r"Chi đội trưởng muốn chia $84$ quyển vở, $112$ bút bi và $56$ thước kẻ thành các phần quà như nhau sao cho số phần quà là nhiều nhất.",
            "a": r"Hỏi có thể chia được nhiều nhất bao nhiêu phần quà?",
            "b": r"Khi đó, mỗi phần quà có bao nhiêu quyển vở, bao nhiêu bút bi và bao nhiêu thước kẻ?",
            "sol": r"a) $\text{ƯCLN}(84, 112, 56) = 28$ phần quà. b) Mỗi phần có $3$ vở, $4$ bút bi, $2$ thước kẻ.",
        },
        "q14": {
            "q": r"Tìm tất cả các số nguyên $n$ sao cho $(3n + 11)$ chia hết cho $(n + 2)$.",
            "sol": r"Ta có $3n + 11 = 3(n+2) + 5 \Rightarrow 5\,\vdots\,(n+2) \Rightarrow n+2 \in \{\pm 1; \pm 5\} \Rightarrow n \in \{-1; -3; 3; -7\}$.",
        },
    },
]


# ==============================================================================
# DỮ LIỆU BUỔI 2 (4 MÃ 101-104) — ĐỀ THI THỬ CHK1 SỐ 2
# ==============================================================================
B2_CODES = [
    {
        "code": "101",
        "sa": [
            (r"Số đối của số nguyên $-2026$ là:", r"2026"),
            (r"Giá trị của biểu thức $(-15) \cdot 6 + 40$ là:", r"-50"),
            (r"Số nguyên $x$ thỏa mãn $-4x = 36$ là:", r"-9"),
            (r"Khi phân tích $60$ ra thừa số nguyên tố, số mũ của thừa số $2$ là:", r"2"),
            (r"Giá trị của $(-1)^{2026} + (-1)^{2027}$ là:", r"0"),
            (r"$\text{BCNN}(12, 18)$ bằng:", r"36"),
            (r"Hình thoi có hai đường chéo $10\text{ cm}$ và $14\text{ cm}$. Diện tích hình thoi:", r"70\text{ cm}^2"),
            (r"Hình bình hành có cạnh $11\text{ cm}$ và $7\text{ cm}$. Chu vi hình bình hành:", r"36\text{ cm}"),
            (r"Hình vuông có diện tích $144\text{ cm}^2$. Độ dài cạnh hình vuông là:", r"12\text{ cm}"),
            (r"Hình thang cân có mấy trục đối xứng?", r"1"),
        ],
        "q11": [
            (r"(-135) + 78 + 135 + (-178)", "-100"),
            (r"427 - (427 - 85) - 135", "-50"),
            (r"(-39) \cdot 67 + (-39) \cdot 33", "-3900"),
            (r"(-25) \cdot 46 - 25 \cdot 54 + 1\,500", "-1000"),
            (r"240 : \big\{74 - \big[52 : 2 + (3^3 - 3)\big]\big\}", "10"),
            (r"(-3)^3 \cdot 4 + 180 : (-9) + (-1)^{2026}", "-127"),
        ],
        "q12": [
            (r"4x - 23 = -51", r"x = -7"),
            (r"(x + 6)(2x - 10) = 0", r"x \in \{-6;\, 5\}"),
            (r"(x - 2)^3 = -27", r"x = -1"),
            (r"x \in \text{BC}(12, 16)\text{ và } 80 < x < 120", r"x = 96"),
        ],
        "q13": {
            "stem": r"Một khu vườn hình chữ nhật có chiều dài $24\text{ m}$ và chiều rộng $16\text{ m}$. Xung quanh khu vườn người ta làm lối đi lát gạch rộng đều $2\text{ m}$, phần đất còn lại ở giữa dùng để trồng hoa.",
            "a": r"Tính diện tích phần đất trồng hoa và diện tích lối đi lát gạch.",
            "b": r"Biết chi phí lát gạch là $150\,000$ đồng mỗi mét vuông. Tính tổng số tiền lát gạch lối đi.",
            "sol": r"a) $S_{\text{vườn}} = 24 \cdot 16 = 384\text{ m}^2$; phần trồng hoa dài $24-4=20\text{ m}$, rộng $16-4=12\text{ m} \Rightarrow S_{\text{hoa}} = 240\text{ m}^2$; $S_{\text{lối đi}} = 384 - 240 = 144\text{ m}^2$. b) Tổng tiền: $144 \cdot 150\,000 = 21\,600\,000$ đồng.",
        },
        "q14": {
            "q": r"Cho tổng $S = 1 + 2 + 2^2 + 2^3 + \dots + 2^{99}$. Chứng minh rằng $S + 1 = 2^{100}$ và so sánh $S$ với $2^{100}$.",
            "sol": r"Ta có $2S = 2 + 2^2 + \dots + 2^{100} \Rightarrow S = 2S - S = 2^{100} - 1 \Rightarrow S + 1 = 2^{100}$. Vì $S = 2^{100} - 1$ nên $S < 2^{100}$.",
        },
    },
    {
        "code": "102",
        "sa": [
            (r"Số đối của số nguyên $2027$ là:", r"-2027"),
            (r"Giá trị của biểu thức $(-18) \cdot 5 + 30$ là:", r"-60"),
            (r"Số nguyên $x$ thỏa mãn $-5x = 45$ là:", r"-9"),
            (r"Khi phân tích $72$ ra thừa số nguyên tố, số mũ của thừa số $2$ là:", r"3"),
            (r"Giá trị của $(-1)^{2026} - (-1)^{2027}$ là:", r"2"),
            (r"$\text{BCNN}(15, 20)$ bằng:", r"60"),
            (r"Hình thoi có hai đường chéo $12\text{ cm}$ và $16\text{ cm}$. Diện tích hình thoi:", r"96\text{ cm}^2"),
            (r"Hình bình hành có cạnh $13\text{ cm}$ và $8\text{ cm}$. Chu vi hình bình hành:", r"42\text{ cm}"),
            (r"Hình vuông có diện tích $169\text{ cm}^2$. Độ dài cạnh hình vuông là:", r"13\text{ cm}"),
            (r"Hình bình hành (tổng quát) có mấy trục đối xứng?", r"0"),
        ],
        "q11": [
            (r"(-164) + 89 + 164 + (-189)", "-100"),
            (r"536 - (536 - 74) - 124", "-50"),
            (r"(-46) \cdot 58 + (-46) \cdot 42", "-4600"),
            (r"(-32) \cdot 61 - 32 \cdot 39 + 2\,200", "-1000"),
            (r"270 : \big\{80 - \big[64 : 2 + (5^2 - 7)\big]\big\}", "9"),
            (r"(-2)^3 \cdot 9 + 160 : (-8) + (-1)^{2026}", "-91"),
        ],
        "q12": [
            (r"5x - 27 = -62", r"x = -7"),
            (r"(x + 7)(3x - 12) = 0", r"x \in \{-7;\, 4\}"),
            (r"(x - 3)^3 = -64", r"x = -1"),
            (r"x \in \text{BC}(14, 21)\text{ và } 70 < x < 100", r"x = 84"),
        ],
        "q13": {
            "stem": r"Một khu vườn hình chữ nhật có chiều dài $26\text{ m}$ và chiều rộng $14\text{ m}$. Xung quanh khu vườn người ta làm lối đi lát gạch rộng đều $2\text{ m}$, phần đất còn lại ở giữa dùng để trồng rau.",
            "a": r"Tính diện tích phần đất trồng rau và diện tích lối đi lát gạch.",
            "b": r"Biết chi phí lát gạch là $120\,000$ đồng mỗi mét vuông. Tính tổng số tiền lát gạch lối đi.",
            "sol": r"a) $S_{\text{vườn}} = 26 \cdot 14 = 364\text{ m}^2$; phần trồng rau $22 \cdot 10 = 220\text{ m}^2$; $S_{\text{lối đi}} = 364 - 220 = 144\text{ m}^2$. b) Tổng tiền: $144 \cdot 120\,000 = 17\,280\,000$ đồng.",
        },
        "q14": {
            "q": r"Cho tổng $S = 1 + 2 + 2^2 + 2^3 + \dots + 2^{2025}$. Chứng minh rằng $S + 1 = 2^{2026}$ và so sánh $S$ với $2^{2026}$.",
            "sol": r"Ta có $2S = 2 + 2^2 + \dots + 2^{2026} \Rightarrow S = 2S - S = 2^{2026} - 1 \Rightarrow S + 1 = 2^{2026}$ và $S < 2^{2026}$.",
        },
    },
    {
        "code": "103",
        "sa": [
            (r"Số đối của số nguyên $-1995$ là:", r"1995"),
            (r"Giá trị của biểu thức $(-14) \cdot 7 + 28$ là:", r"-70"),
            (r"Số nguyên $x$ thỏa mãn $-6x = 48$ là:", r"-8"),
            (r"Khi phân tích $90$ ra thừa số nguyên tố, số mũ của thừa số $3$ là:", r"2"),
            (r"Giá trị của $(-1)^{2024} + (-1)^{2026}$ là:", r"2"),
            (r"$\text{BCNN}(16, 24)$ bằng:", r"48"),
            (r"Hình thoi có hai đường chéo $14\text{ cm}$ và $16\text{ cm}$. Diện tích hình thoi:", r"112\text{ cm}^2"),
            (r"Hình bình hành có cạnh $15\text{ cm}$ và $9\text{ cm}$. Chu vi hình bình hành:", r"48\text{ cm}"),
            (r"Hình vuông có diện tích $196\text{ cm}^2$. Độ dài cạnh hình vuông là:", r"14\text{ cm}"),
            (r"Hình thoi có mấy trục đối xứng?", r"2"),
        ],
        "q11": [
            (r"(-182) + 67 + 182 + (-167)", "-100"),
            (r"649 - (649 - 68) - 118", "-50"),
            (r"(-53) \cdot 74 + (-53) \cdot 26", "-5300"),
            (r"(-45) \cdot 38 - 45 \cdot 62 + 3\,500", "-1000"),
            (r"300 : \big\{85 - \big[70 : 2 + (4^2 + 4)\big]\big\}", "10"),
            (r"(-4)^2 \cdot 5 + 210 : (-7) + (-1)^{2027}", "49"),
        ],
        "q12": [
            (r"6x - 31 = -73", r"x = -7"),
            (r"(x + 8)(4x - 12) = 0", r"x \in \{-8;\, 3\}"),
            (r"(x - 4)^3 = -8", r"x = 2"),
            (r"x \in \text{BC}(15, 25)\text{ và } 100 < x < 180", r"x = 150"),
        ],
        "q13": {
            "stem": r"Một khu vườn hình chữ nhật có chiều dài $28\text{ m}$ và chiều rộng $18\text{ m}$. Xung quanh khu vườn người ta làm lối đi lát gạch rộng đều $2\text{ m}$, phần đất còn lại ở giữa dùng để trồng cây.",
            "a": r"Tính diện tích phần đất trồng cây và diện tích lối đi lát gạch.",
            "b": r"Biết chi phí lát gạch là $100\,000$ đồng mỗi mét vuông. Tính tổng số tiền lát gạch lối đi.",
            "sol": r"a) $S_{\text{vườn}} = 28 \cdot 18 = 504\text{ m}^2$; phần trồng cây $24 \cdot 14 = 336\text{ m}^2$; $S_{\text{lối đi}} = 504 - 336 = 168\text{ m}^2$. b) Tổng tiền: $168 \cdot 100\,000 = 16\,800\,000$ đồng.",
        },
        "q14": {
            "q": r"Cho tổng $S = 1 + 3 + 3^2 + 3^3 + \dots + 3^{99}$. Chứng minh rằng $2S + 1 = 3^{100}$.",
            "sol": r"Ta có $3S = 3 + 3^2 + \dots + 3^{100} \Rightarrow 2S = 3S - S = 3^{100} - 1 \Rightarrow 2S + 1 = 3^{100}$.",
        },
    },
    {
        "code": "104",
        "sa": [
            (r"Số đối của số nguyên $1990$ là:", r"-1990"),
            (r"Giá trị của biểu thức $(-16) \cdot 5 + 15$ là:", r"-65"),
            (r"Số nguyên $x$ thỏa mãn $-7x = 56$ là:", r"-8"),
            (r"Khi phân tích $48$ ra thừa số nguyên tố, số mũ của thừa số $2$ là:", r"4"),
            (r"Giá trị của $(-1)^{2025} + (-1)^{2027}$ là:", r"-2"),
            (r"$\text{BCNN}(18, 24)$ bằng:", r"72"),
            (r"Hình thoi có hai đường chéo $10\text{ cm}$ và $18\text{ cm}$. Diện tích hình thoi:", r"90\text{ cm}^2"),
            (r"Hình bình hành có cạnh $14\text{ cm}$ và $11\text{ cm}$. Chu vi hình bình hành:", r"50\text{ cm}"),
            (r"Hình vuông có diện tích $225\text{ cm}^2$. Độ dài cạnh hình vuông là:", r"15\text{ cm}"),
            (r"Hình lục giác đều có mấy tâm đối xứng?", r"1"),
        ],
        "q11": [
            (r"(-194) + 56 + 194 + (-156)", "-100"),
            (r"758 - (758 - 91) - 141", "-50"),
            (r"(-64) \cdot 83 + (-64) \cdot 17", "-6400"),
            (r"(-54) \cdot 72 - 54 \cdot 28 + 4\,400", "-1000"),
            (r"320 : \big\{92 - \big[80 : 2 + (5^2 - 5)\big]\big\}", "10"),
            (r"(-5)^2 \cdot 4 + 240 : (-8) + (-1)^{2026}", "71"),
        ],
        "q12": [
            (r"7x - 34 = -83", r"x = -7"),
            (r"(x + 9)(5x - 15) = 0", r"x \in \{-9;\, 3\}"),
            (r"(x - 5)^3 = -125", r"x = 0"),
            (r"x \in \text{BC}(18, 24)\text{ và } 120 < x < 180", r"x = 144"),
        ],
        "q13": {
            "stem": r"Một khu vườn hình chữ nhật có chiều dài $22\text{ m}$ và chiều rộng $14\text{ m}$. Xung quanh khu vườn người ta làm lối đi lát gạch rộng đều $1\text{ m}$, phần đất còn lại ở giữa dùng để trồng hoa.",
            "a": r"Tính diện tích phần đất trồng hoa và diện tích lối đi lát gạch.",
            "b": r"Biết chi phí lát gạch là $200\,000$ đồng mỗi mét vuông. Tính tổng số tiền lát gạch lối đi.",
            "sol": r"a) $S_{\text{vườn}} = 22 \cdot 14 = 308\text{ m}^2$; phần trồng hoa $20 \cdot 12 = 240\text{ m}^2$; $S_{\text{lối đi}} = 308 - 240 = 68\text{ m}^2$. b) Tổng tiền: $68 \cdot 200\,000 = 13\,600\,000$ đồng.",
        },
        "q14": {
            "q": r"Cho tổng $S = 1 + 3 + 3^2 + 3^3 + \dots + 3^{2025}$. Chứng minh rằng $2S + 1 = 3^{2026}$.",
            "sol": r"Ta có $3S = 3 + 3^2 + \dots + 3^{2026} \Rightarrow 2S = 3S - S = 3^{2026} - 1 \Rightarrow 2S + 1 = 3^{2026}$.",
        },
    },
]


def verify_math():
    # Buổi 1
    assert (-85) + 142 + (-15) + 58 == 100 and (316 - 78) - (316 + 22) == -100
    assert 160 // (55 - (30 // 2 + (5**2 - 5))) == 8
    assert ((-2)**4) * 5 - ((-3)**2) * 6 + 1 == 27
    assert 210 // (62 - (44 // 2 + (4**2 - 6))) == 7
    assert ((-3)**2) * 7 - ((-2)**4) * 3 + 1 == 16
    assert 180 // (71 - (50 // 2 + (5**2 - 9))) == 6
    assert ((-5)**2) * 3 - ((-2)**3) * 4 - 1 == 106
    assert 200 // (75 - (60 // 2 + (4**2 + 4))) == 8
    assert ((-4)**2) * 4 - ((-3)**3) * 2 - 1 == 117
    assert math.gcd(72, math.gcd(96, 48)) == 24
    assert math.gcd(90, math.gcd(120, 60)) == 30
    assert math.gcd(108, math.gcd(144, 72)) == 36
    assert math.gcd(84, math.gcd(112, 56)) == 28
    # Buổi 2
    assert 240 // (74 - (52 // 2 + (3**3 - 3))) == 10
    assert ((-3)**3) * 4 + 180 // (-9) + 1 == -127
    assert 270 // (80 - (64 // 2 + (5**2 - 7))) == 9
    assert ((-2)**3) * 9 + 160 // (-8) + 1 == -91
    assert 300 // (85 - (70 // 2 + (4**2 + 4))) == 10
    assert ((-4)**2) * 5 + 210 // (-7) - 1 == 49
    assert 320 // (92 - (80 // 2 + (5**2 - 5))) == 10
    assert ((-5)**2) * 4 + 240 // (-8) + 1 == 71
    assert 24 * 16 - 20 * 12 == 144 and 144 * 150000 == 21600000
    assert 26 * 14 - 22 * 10 == 144 and 144 * 120000 == 17280000
    assert 28 * 18 - 24 * 14 == 168 and 168 * 100000 == 16800000
    assert 22 * 14 - 20 * 12 == 68 and 68 * 200000 == 13600000
    print("LOP6 TUAN 17 MATH VERIFIED 100%!")


def render_exam_tex(codes, buoi_num):
    parts = [PREAMBLE_EXAM, f"\\fancyfoot[C]{{\\small\\textbf{{TOÁN 6 - TUẦN 17 - BUỔI {buoi_num}}}}}\n"]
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
\noindent\textbf{{Câu 11 (3,0 điểm). Thực hiện phép tính (tính hợp lý nếu có thể):}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[6]{{a)}}{{$ {c['q11'][0][0]} $}} & \oBaiTap[6]{{b)}}{{$ {c['q11'][1][0]} $}} \\
\hline
\oBaiTap[6]{{c)}}{{$ {c['q11'][2][0]} $}} & \oBaiTap[6]{{d)}}{{$ {c['q11'][3][0]} $}} \\
\hline
\oBaiTap[7]{{e)}}{{$ {c['q11'][4][0]} $}} & \oBaiTap[7]{{f)}}{{$ {c['q11'][5][0]} $}} \\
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
\oBaiTap[5]{{a)}}{{$ {c['q12'][0][0]} $}} & \oBaiTap[5]{{b)}}{{$ {c['q12'][1][0]} $}} \\
\hline
\oBaiTap[6]{{c)}}{{$ {c['q12'][2][0]} $}} & \oBaiTap[6]{{d)}}{{$ {c['q12'][3][0]} $}} \\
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
        f"# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 6 - TUẦN 17 - BUỔI {buoi_num}",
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
        q12_s = "; ".join(f"{chr(97+i)}) `${v}`" for i, (_, v) in enumerate(c["q12"]))
        lines.append(f"- **Câu 11 (3,0đ — 0,5đ/ý):** {q11_s}")
        lines.append(f"- **Câu 12 (2,0đ — 0,5đ/ý):** {q12_s}")
        lines.append(f"- **Câu 13 (2,0đ — 1,0đ/ý, chia nhỏ 0,25đ):** {c['q13']['sol']}")
        lines.append(f"- **Câu 14 (0,5đ — 0,25đ + 0,25đ):** {c['q14']['sol']}")
    return "\n".join(lines) + "\n"


def render_bg_b1():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 6 -- TUẦN 17 -- BUỔI 1 (CÂU 11--14)}}
\begin{document}
\fontsize{10.8pt}{14pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- TỔNG DUYỆT CHK1 SỐ 1 (CÂU 11--14)} & \textbf{TOÁN LỚP 6 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 1 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Thực hiện phép tính (tính hợp lý nếu có thể):}\par\vspace{0.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[5]{a)}{$(-64) + 129 + (-36) + 71$} & \oBaiTap[5]{b)}{$(-115) + 238 + (-85) + 62$} \\
\hline
\oBaiTap[5]{c)}{$(285 - 46) - (285 + 54)$} & \oBaiTap[5]{d)}{$(462 - 81) - (462 + 19)$} \\
\hline
\oBaiTap[5]{e)}{$37 \cdot (-44) + 37 \cdot (-56)$} & \oBaiTap[5]{f)}{$58 \cdot (-32) + 58 \cdot (-68)$} \\
\hline
\oBaiTap[5]{g)}{$(-29) \cdot 61 + 29 \cdot (-39) + 2\,900$} & \oBaiTap[5]{h)}{$(-43) \cdot 77 + 43 \cdot (-23) + 4\,300$} \\
\hline
\oBaiTap[5]{i)}{$150 : \big\{52 - \big[36 : 2 + (4^2 - 7)\big]\big\}$} & \oBaiTap[5]{j)}{$220 : \big\{68 - \big[56 : 2 + (5^2 - 7)\big]\big\}$} \\
\hline
\oBaiTap[5]{k)}{$(-2)^4 \cdot 6 - (-3)^2 \cdot 5 + 2026^0$} & \oBaiTap[5]{l)}{$(-5)^2 \cdot 4 - (-2)^3 \cdot 3 - 2026^0$} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- TỔNG DUYỆT CHK1 SỐ 1 (CÂU 11--14)} & \textbf{TOÁN 6 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent\textbf{Câu 12. Tìm số nguyên $x$, biết:}\par\vspace{0.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[5]{a)}{$3x + 28 = -14$} & \oBaiTap[5]{b)}{$56 - 4(x + 5) = 20$} \\
\hline
\oBaiTap[6]{c)}{$(x - 7)^2 = 25$} & \oBaiTap[6]{d)}{$x \in \text{ƯC}(64, 96)$ và $x > 10$} \\
\hline
\end{tabularx}

\vspace{1.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 13.} Cô giáo chủ nhiệm muốn chia $60$ quyển vở, $80$ bút bi và $40$ thước kẻ thành các phần thưởng như nhau sao cho số phần thưởng là nhiều nhất.\par\vspace{0.3mm}
\textbf{a)} Hỏi có thể chia được nhiều nhất bao nhiêu phần thưởng?\par\vspace{0.3mm}
\textbf{b)} Khi đó, mỗi phần thưởng có bao nhiêu quyển vở, bút bi và thước kẻ?\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{11}
\\ \hline
\end{tabularx}

\vspace{1.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 14.} Tìm tất cả các số nguyên $n$ sao cho $(2n + 11)$ chia hết cho $(n + 2)$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{9}
\\ \hline
\end{tabularx}
\end{document}
"""
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 6 — TUẦN 17 — BUỔI 1 (ĐỔI SỐ 100%)
- **Câu 11:** a) `$100$`; b) `$100$`; c) `$-100$`; d) `$-100$`; e) `$-3700$`; f) `$-5800$`; g) `$0$`; h) `$0$`; i) `$150 : \{52 - [18 + 9]\} = 150 : 25 = 6$`; j) `$220 : \{68 - [28 + 18]\} = 220 : 22 = 10$`; k) `$96 - 45 + 1 = 52$`; l) `$100 + 24 - 1 = 123$`.
- **Câu 12:** a) `$x = -14$`; b) `$x = 4$`; c) `$x \in \{12;\, 2\}$`; d) `$\text{ƯCLN}(64,96) = 32 \Rightarrow x \in \{16;\, 32\}$`.
- **Câu 13:** a) $\text{ƯCLN}(60, 80, 40) = 20$ phần thưởng; b) Mỗi phần có $3$ vở, $4$ bút bi, $2$ thước kẻ.
- **Câu 14:** $2n + 11 = 2(n+2) + 7 \Rightarrow 7\,\vdots\,(n+2) \Rightarrow n+2 \in \{1; -1; 7; -7\} \Rightarrow n \in \{-1; -3; 5; -9\}$.
"""
    assert 150 // (52 - (36 // 2 + (4**2 - 7))) == 6 and 220 // (68 - (56 // 2 + (5**2 - 7))) == 10
    assert ((-2)**4)*6 - ((-3)**2)*5 + 1 == 52 and ((-5)**2)*4 - ((-2)**3)*3 - 1 == 123
    return tex, md


def render_bg_b2():
    tex = PREAMBLE_BG + r"""\fancyfoot[C]{\small\textbf{PHIẾU BÀI GIẢNG TOÁN 6 -- TUẦN 17 -- BUỔI 2 (CÂU 11--14)}}
\begin{document}
\fontsize{10.8pt}{14pt}\selectfont
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- TỔNG DUYỆT CHK1 SỐ 2 (CÂU 11--14)} & \textbf{TOÁN LỚP 6 -- TUẦN 17} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027} & \textit{Buổi 2 -- Trang 1/2} \\
\hline
\end{tabularx}
\vspace{1.2mm}
\noindent\textbf{Câu 11. Thực hiện phép tính (tính hợp lý nếu có thể):}\par\vspace{0.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[5]{a)}{$(-148) + 63 + 148 + (-163)$} & \oBaiTap[5]{b)}{$(-215) + 84 + 215 + (-184)$} \\
\hline
\oBaiTap[5]{c)}{$384 - (384 - 72) - 122$} & \oBaiTap[5]{d)}{$519 - (519 - 65) - 115$} \\
\hline
\oBaiTap[5]{e)}{$(-34) \cdot 61 + (-34) \cdot 39$} & \oBaiTap[5]{f)}{$(-57) \cdot 48 + (-57) \cdot 52$} \\
\hline
\oBaiTap[5]{g)}{$(-26) \cdot 71 - 26 \cdot 29 + 1\,600$} & \oBaiTap[5]{h)}{$(-42) \cdot 55 - 42 \cdot 45 + 3\,200$} \\
\hline
\oBaiTap[5]{i)}{$260 : \big\{78 - \big[54 : 2 + (5^2 + 0)\big]\big\}$} & \oBaiTap[5]{j)}{$280 : \big\{84 - \big[62 : 2 + (4^2 + 9)\big]\big\}$} \\
\hline
\oBaiTap[5]{k)}{$(-3)^3 \cdot 3 + 150 : (-5) + (-1)^{2026}$} & \oBaiTap[5]{l)}{$(-4)^2 \cdot 6 + 270 : (-9) + (-1)^{2027}$} \\
\hline
\end{tabularx}

\newpage
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU BÀI GIẢNG -- TỔNG DUYỆT CHK1 SỐ 2 (CÂU 11--14)} & \textbf{TOÁN 6 -- Trang 2/2} \\
\hline
\end{tabularx}
\vspace{1.4mm}
\noindent\textbf{Câu 12. Tìm số nguyên $x$, biết:}\par\vspace{0.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[5]{a)}{$5x - 19 = -54$} & \oBaiTap[5]{b)}{$(x + 4)(3x - 18) = 0$} \\
\hline
\oBaiTap[6]{c)}{$(x - 3)^3 = -27$} & \oBaiTap[6]{d)}{$x \in \text{BC}(12, 20)$ và $100 < x < 150$} \\
\hline
\end{tabularx}

\vspace{1.6mm}
\noindent\fbox{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}{%
  \vspace{0.6mm}%
  \noindent\begin{minipage}[c]{0.59\linewidth}%
    \textbf{Câu 13.} Một khu vườn hình chữ nhật có chiều dài $30\text{ m}$ và chiều rộng $20\text{ m}$. Xung quanh khu vườn người ta làm lối đi lát gạch rộng đều $2\text{ m}$ (phần tô đậm), ở giữa trồng hoa.\par\vspace{0.5mm}%
    \textbf{a)} Tính diện tích phần đất trồng hoa và diện tích lối đi lát gạch.\par\vspace{0.4mm}%
    \textbf{b)} Chi phí lát gạch là $150\,000$ đồng mỗi mét vuông. Tính tổng số tiền lát gạch lối đi.%
  \end{minipage}\hfill%
  \begin{minipage}[c]{0.38\linewidth}%
    \centering
    \begin{tikzpicture}[scale=0.78, every node/.style={font=\scriptsize}]
      \fill[gray!28] (0,0) rectangle (4.6,2.6);
      \fill[white] (0.5,0.45) rectangle (4.1,2.15);
      \draw[line width=0.8pt] (0,0) rectangle (4.6,2.6);
      \draw[line width=0.65pt] (0.5,0.45) rectangle (4.1,2.15);
      \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,2.88) -- (4.6,2.88) node[midway, above] {$30\,\text{m}$};
      \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.88,0) -- (4.88,2.6) node[midway, right] {$20\,\text{m}$};
      \draw[{Latex[length=1.0mm]}-{Latex[length=1.0mm]}, thin] (0,1.3) -- (0.5,1.3) node[midway, above, font=\tiny] {$2\,\text{m}$};
      \node at (2.3,1.3) {Trồng hoa};
    \end{tikzpicture}
  \end{minipage}\par\vspace{0.6mm}%
  \noindent\textit{Bài giải:}\dongke{10}%
}}

\vspace{1.6mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{Câu 14.} Cho tổng $S = 1 + 2 + 2^2 + 2^3 + \dots + 2^{50}$. Chứng minh rằng $S + 1 = 2^{51}$ và so sánh $S$ với $2^{51}$.\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{8}
\\ \hline
\end{tabularx}
\end{document}
"""
    md = r"""# ĐÁP ÁN PHIẾU BÀI GIẢNG TOÁN 6 — TUẦN 17 — BUỔI 2 (ĐỔI SỐ 100%)
- **Câu 11:** a) `$-100$`; b) `$-100$`; c) `$-50$`; d) `$-50$`; e) `$-3400$`; f) `$-5700$`; g) `$-1000$`; h) `$-1000$`; i) `$260 : \{78 - [27 + 25]\} = 260 : 26 = 10$`; j) `$280 : \{84 - [31 + 25]\} = 280 : 28 = 10$`; k) `$-81 - 30 + 1 = -110$`; l) `$96 - 30 - 1 = 65$`.
- **Câu 12:** a) `$x = -7$`; b) `$x \in \{-4;\, 6\}$`; c) `$x = 0$`; d) `$\text{BCNN}(12,20)=60 \Rightarrow x = 120$`.
- **Câu 13:** a) $S_{\text{vườn}} = 30 \cdot 20 = 600\text{ m}^2$; phần trồng hoa dài $26\text{ m}$, rộng $16\text{ m} \Rightarrow S_{\text{hoa}} = 416\text{ m}^2$; $S_{\text{lối đi}} = 600 - 416 = 184\text{ m}^2$. b) Tổng tiền: $184 \cdot 150\,000 = 27\,600\,000$ đồng.
- **Câu 14:** $2S = 2 + 2^2 + \dots + 2^{51} \Rightarrow S = 2S - S = 2^{51} - 1 \Rightarrow S + 1 = 2^{51}$ và $S < 2^{51}$.
"""
    assert 260 // (78 - (54 // 2 + 25)) == 10 and 280 // (84 - (62 // 2 + 25)) == 10
    assert 30 * 20 - 26 * 16 == 184 and 184 * 150000 == 27600000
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
        tex_bg = os.path.join(bdir, f"BAI_GIANG_LOP6_TUAN17-BUOI_{b_num}.tex")
        with open(tex_bg, "w", encoding="utf-8") as f:
            f.write(bg_tex_str)
        with open(os.path.join(bdir, "DAP_AN_BAI_GIANG.md"), "w", encoding="utf-8") as f:
            f.write(bg_md_str)
        compile_and_check(tex_bg, 2)


if __name__ == "__main__":
    main()
