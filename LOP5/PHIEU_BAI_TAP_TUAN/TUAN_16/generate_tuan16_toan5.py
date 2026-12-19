# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Bài Tập Tuần 16 - Toán 5 (7 mã đề: 1601--1607, đúng 14 trang A4)
- Nội dung bám sát 100% Đề chính thức Cuối Học Kỳ I Toán 5 — Sở GD&ĐT Hà Nội (2026–2027):
  + Phần I. Trắc nghiệm (4,0đ — 8 câu): Cấu tạo số thập phân, Hỗn số -> thập phân, Làm tròn,
    Đếm số thập phân từ 5 thẻ số, Đường cao tam giác tù (TikZ), Phân số bể nước, Đ/S đổi đơn vị,
    Điền chỗ chấm chu vi nửa hình tròn chạy 10 vòng (TikZ).
  + Phần II. Tự luận (6,0đ — 4 bài): Bài 1 Đặt tính 4 phép tính thập phân (+,-,×,:),
    Bài 2 Mảnh đất hình thang vuông chia khu nhà ở + sân vườn tam giác (TikZ),
    Bài 3 Bảng chiều cao 4 bạn & giải thích sắp xếp, Bài 4 Tính bằng cách thuận tiện.
- Form chuẩn mới Tuần 15: Top 3 cột (Họ & Tên | Mã HS 4 ô | 160X - 1/2), Bot căn giữa (TOÁN 5 - TUẦN 16).
"""
from decimal import Decimal as D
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
\usepackage[top=0.55cm, bottom=1.0cm, footskip=0.50cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage{fancyhdr}
\usetikzlibrary{calc,arrows.meta}
\DeclareUnicodeCharacter{00B2}{\ensuremath{^2}}
\DeclareUnicodeCharacter{00B3}{\ensuremath{^3}}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{3.5pt}
\setlength{\fboxrule}{0.5pt}

\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18pt%
  \vspace{0.35mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!55}\dotfill}\par%
  }%
  \vspace{0.2mm}%
  \endgroup%
}

\newcommand{\khungBaiTap}[1]{%
  \vspace{0.7mm}%
  \noindent\fbox{%
    \parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}{%
      \vspace{0.3mm}%
      #1%
      \vspace{0.3mm}%
    }%
  }%
  \vspace{0.4mm}%
}

\newcommand{\oDatTinh}[3][5]{%
  \vspace{0.3mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\newcommand{\cauTN}[6]{%
  \noindent\textbf{Câu #1.} #2\par\vspace{0.2mm}%
  \noindent\hspace*{0.3cm}%
  \makebox[0.24\linewidth][l]{\textbf{A.} #3}%
  \makebox[0.24\linewidth][l]{\textbf{B.} #4}%
  \makebox[0.24\linewidth][l]{\textbf{C.} #5}%
  \makebox[0.24\linewidth][l]{\textbf{D.} #6}\par\vspace{1.2mm}%
}

% Tấm thẻ số Câu 4
\newcommand{\theSo}[1]{%
  \tikz[baseline=-0.30em]\node[draw, line width=0.6pt, minimum width=5.4mm, minimum height=5.8mm, inner sep=1pt]{\textbf{#1}};%
}

% Ô trống Đ/S Câu 7
\newcommand{\oTrong}{%
  \tikz[baseline=-0.28em]\draw[line width=0.6pt] (0,0) rectangle (0.62,0.56);%
}

% 4 ô Mã HS chuẩn (TLTT | 14 | 05 | 2013)
\newcommand{\oMaHS}{%
  \begin{tikzpicture}[baseline=-0.35em]
    \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
    \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
    \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
    \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
  \end{tikzpicture}%
}

% Macro vẽ Tam giác tù Câu 5: #1=A, #2=B, #3=C, #4=H, #5=K
\newcommand{\hinhTamGiacTu}[5]{%
\begin{tikzpicture}[scale=0.82, every node/.style={font=\footnotesize}]
  \coordinate (H) at (0,0);
  \coordinate (B) at (1.4,0);
  \coordinate (C) at (5.6,0);
  \coordinate (A) at (0,2.8);
  % K = chân đường cao từ B lên AC: A(0,2.8), C(5.6,0) => vec AC = 2.8*(2,-1)
  % t = (1.4*2 + 2.8*1)/5 = 5.6/5 = 1.12 -> K = (2.24, 1.68)
  \coordinate (K) at (2.24,1.68);
  \draw[line width=0.85pt] (A) -- (B) -- (C) -- cycle;
  \draw[line width=0.75pt] (A) -- (H);
  \draw[dashed, line width=0.75pt] (H) -- (B);
  \draw[line width=0.75pt] (B) -- (K);
  \draw[line width=0.6pt] (0,0.22) -- (0.22,0.22) -- (0.22,0);
  \draw[line width=0.6pt] ($(K)!0.20cm!(C)$) -- ($($(K)!0.20cm!(C)$) + ($(K)!0.20cm!(B)$) - (K)$) -- ($(K)!0.20cm!(B)$);
  \node[above] at (A) {$#1$};
  \node[below] at (H) {$#4$};
  \node[below] at (B) {$#2$};
  \node[below right] at (C) {$#3$};
  \node[above right] at (K) {$#5$};
\end{tikzpicture}%
}

% Macro vẽ Nửa hình tròn Câu 8: #1 = đường kính (VD: 34)
\newcommand{\hinhNuaTron}[1]{%
\begin{tikzpicture}[scale=0.82, every node/.style={font=\footnotesize}]
  \draw[line width=0.9pt] (-2.1,0) -- (2.1,0) arc (0:180:2.1);
  \fill (0,0) circle (1.5pt);
  \draw[{Latex[length=1.8mm]}-{Latex[length=1.8mm]}, line width=0.65pt] (-2.1,-0.28) -- (2.1,-0.28) node[midway, below=1pt] {\textbf{#1 m}};
\end{tikzpicture}%
}

% Macro vẽ Hình thang vuông Bài 2: #1=đáy trên, #2=cao, #3=đáy dưới
\newcommand{\hinhThangVuong}[3]{%
\begin{tikzpicture}[scale=0.68, every node/.style={font=\scriptsize}]
  \draw[line width=0.9pt] (0,0) -- (5.5,0) -- (3.7,4.6) -- (0,4.6) -- cycle;
  \draw[line width=0.8pt] (3.7,0) -- (3.7,4.6);
  \draw[line width=0.6pt] (3.7,0.28) -- (3.42,0.28) -- (3.42,0);
  \node[font=\bfseries\scriptsize] at (1.85,2.4) {Khu nhà ở};
  \node[rotate=90, font=\bfseries\tiny] at (4.12,1.40) {Khu sân vườn};
  \draw[{Latex[length=1.8mm]}-{Latex[length=1.8mm]}, line width=0.65pt] (0,4.98) -- (3.7,4.98) node[midway, above=1pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.8mm]}-{Latex[length=1.8mm]}, line width=0.65pt] (-0.42,0) -- (-0.42,4.6) node[midway, rotate=-90, below=1pt] {\textbf{#2 m}};
  \draw[{Latex[length=1.8mm]}-{Latex[length=1.8mm]}, line width=0.65pt] (0,-0.38) -- (5.5,-0.38) node[midway, below=1pt] {\textbf{#3 m}};
\end{tikzpicture}%
}

\begin{document}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\fancyfoot[C]{\small\textbf{TOÁN 5 - TUẦN 16}}
\fontsize{10.3pt}{13.6pt}\selectfont
'''


def vn(val):
    """Format Decimal or string with Vietnamese comma decimal separator."""
    s = str(val)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def vn_md(val):
    s = str(val)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",")


def fmt_int(n):
    return f"{n:,}".replace(",", r"\,")


def fmt_int_md(n):
    return f"{n:,}".replace(",", " ")


SPECS = [
    {
        "code": "1601",
        "q1": (47, 6, 3, 8, "B"),  # 47,638
        "q2": (8, 5, 100, "D"),    # 8 5/100 = 8,05
        "q3": ("Diện tích tỉnh Bắc Ninh khoảng $822{,}71\\,\\text{km}^2$", "822,71", 823, "A"),
        "q4": (["7", "3", "5", "9"], "nhỏ hơn $5$", "6 số", "B"),  # phần nguyên chỉ có 3 -> 6 số
        "q5": (("A", "B", "C", "H", "K"), "D"),  # đáy BC -> đường cao AH
        "q6": (2, 5, "C"),  # 3/5
        "q7": (r"345\,\text{dm}^2 = 34{,}5\,\text{m}^2", "S", r"2\,\text{ha} = 0{,}02\,\text{km}^2", "Đ"),
        "q8_d": 34,  # (34*3.14/2 + 34)*10 = 873,8 m
        "b1": ("46.28", "75.34", "364.5", "78.8", "48.5", "2.6", "17.28", "3.6"),  # 17.28 / 3.6 = 4.8
        "b2": (10, 12, 14, 80000),  # (10+14)*12/2 = 144 m2; tam giác (4*12)/2 = 24 m2 -> 1 920 000 đ
        "b3": ([("An", "1.38"), ("Bình", "1.35"), ("Chi", "1.31"), ("Dũng", "1.3")], "bé đến lớn", "Dũng, Chi, Bình, An"),
        "b4": (r"20{,}26 \times 42 - 20{,}26 : 0{,}1 + 20{,}26 \times 68", "20.26", "42", "0.1", "68", "2026"),
    },
    {
        "code": "1602",
        "q1": (63, 4, 7, 5, "C"),  # 63,475
        "q2": (7, 9, 100, "B"),    # 7,09
        "q3": ("Diện tích Thành phố Hải Phòng khoảng $1526{,}44\\,\\text{km}^2$", "1526,44", 1526, "C"),
        "q4": (["6", "1", "4", "8"], "nhỏ hơn $6$", "12 số", "C"),  # phần nguyên 1 hoặc 4 -> 2*6 = 12 số
        "q5": (("M", "N", "P", "H", "K"), "A"),  # đáy NP -> MH
        "q6": (4, 7, "B"),  # 3/7
        "q7": (r"420\,\text{dm}^2 = 4{,}2\,\text{m}^2", "Đ", r"5\,\text{ha} = 0{,}5\,\text{km}^2", "S"),
        "q8_d": 42,  # (42*3.14/2 + 42)*10 = 1079,4 m
        "b1": ("54.67", "68.45", "412.3", "85.6", "62.4", "2.5", "18.72", "3.6"),  # 18.72 / 3.6 = 5.2
        "b2": (8, 16, 12, 85000),  # (8+12)*16/2 = 160; tam giác 4*16/2 = 32 -> 2 720 000 đ
        "b3": ([("An", "1.42"), ("Bình", "1.4"), ("Chi", "1.39"), ("Dũng", "1.45")], "bé đến lớn", "Chi, Bình, An, Dũng"),
        "b4": (r"20{,}27 \times 38 - 20{,}27 : 0{,}1 + 20{,}27 \times 72", "20.27", "38", "0.1", "72", "2027"),
    },
    {
        "code": "1603",
        "q1": (82, 5, 1, 9, "A"),  # 82,519
        "q2": (6, 3, 100, "C"),    # 6,03
        "q3": ("Diện tích Thành phố Đà Nẵng khoảng $1284{,}73\\,\\text{km}^2$", "1284,73", 1285, "B"),
        "q4": (["9", "2", "6", "7"], "nhỏ hơn $5$", "6 số", "B"),  # phần nguyên chỉ có 2 -> 6 số
        "q5": (("D", "E", "F", "I", "K"), "C"),  # đáy EF -> DI
        "q6": (5, 8, "A"),  # 3/8
        "q7": (r"185\,\text{dm}^2 = 18{,}5\,\text{m}^2", "S", r"3\,\text{ha} = 0{,}03\,\text{km}^2", "Đ"),
        "q8_d": 28,  # (28*3.14/2 + 28)*10 = 719,6 m
        "b1": ("63.48", "59.75", "394.2", "76.8", "54.5", "2.8", "19.32", "4.2"),  # 19.32 / 4.2 = 4.6
        "b2": (11, 14, 15, 75000),  # (11+15)*14/2 = 182; tam giác 4*14/2 = 28 -> 2 100 000 đ
        "b3": ([("An", "1.46"), ("Bình", "1.41"), ("Chi", "1.4"), ("Dũng", "1.44")], "bé đến lớn", "Chi, Bình, Dũng, An"),
        "b4": (r"15{,}8 \times 45 + 15{,}8 : 0{,}1 + 15{,}8 \times 45", "15.8", "45", "-0.1", "45", "1580"),
    },
    {
        "code": "1604",
        "q1": (39, 7, 4, 6, "D"),  # 39,746
        "q2": (5, 8, 100, "A"),    # 5,08
        "q3": ("Diện tích tỉnh Quảng Ninh khoảng $6207{,}95\\,\\text{km}^2$", "6207,95", 6208, "A"),
        "q4": (["8", "2", "3", "7"], "nhỏ hơn $5$", "12 số", "C"),  # phần nguyên 2 hoặc 3 -> 12 số
        "q5": (("P", "Q", "R", "M", "N"), "B"),  # đáy QR -> PM
        "q6": (3, 7, "D"),  # 4/7
        "q7": (r"560\,\text{dm}^2 = 5{,}6\,\text{m}^2", "Đ", r"4\,\text{ha} = 0{,}4\,\text{km}^2", "S"),
        "q8_d": 36,  # (36*3.14/2 + 36)*10 = 925,2 m
        "b1": ("72.36", "48.85", "426.1", "97.4", "45.6", "3.5", "21.84", "4.2"),  # 21.84 / 4.2 = 5.2
        "b2": (9, 16, 13, 95000),  # (9+13)*16/2 = 176; tam giác 4*16/2 = 32 -> 3 040 000 đ
        "b3": ([("An", "1.36"), ("Bình", "1.28"), ("Chi", "1.3"), ("Dũng", "1.33")], "bé đến lớn", "Bình, Chi, Dũng, An"),
        "b4": (r"25{,}4 \times 64 - 25{,}4 : 0{,}25 + 25{,}4 \times 40", "25.4", "64", "0.25", "40", "2540"),
    },
    {
        "code": "1605",
        "q1": (74, 3, 9, 2, "B"),  # 74,392
        "q2": (4, 6, 100, "D"),    # 4,06
        "q3": ("Diện tích tỉnh Hưng Yên khoảng $930{,}22\\,\\text{km}^2$", "930,22", 930, "C"),
        "q4": (["9", "1", "5", "8"], "nhỏ hơn $4$", "6 số", "B"),  # phần nguyên chỉ có 1 -> 6 số
        "q5": (("A", "B", "C", "E", "F"), "D"),  # đáy BC -> AE
        "q6": (4, 9, "C"),  # 5/9
        "q7": (r"675\,\text{dm}^2 = 67{,}5\,\text{m}^2", "S", r"7\,\text{ha} = 0{,}07\,\text{km}^2", "Đ"),
        "q8_d": 44,  # (44*3.14/2 + 44)*10 = 1130,8 m
        "b1": ("58.49", "64.76", "372.6", "84.9", "64.5", "2.4", "22.68", "3.6"),  # 22.68 / 3.6 = 6.3
        "b2": (12, 14, 16, 80000),  # (12+16)*14/2 = 196; tam giác 4*14/2 = 28 -> 2 240 000 đ
        "b3": ([("An", "1.5"), ("Bình", "1.47"), ("Chi", "1.53"), ("Dũng", "1.49")], "bé đến lớn", "Bình, Dũng, An, Chi"),
        "b4": (r"18{,}5 \times 57 - 18{,}5 : 0{,}1 + 18{,}5 \times 53", "18.5", "57", "0.1", "53", "1850"),
    },
    {
        "code": "1606",
        "q1": (58, 9, 2, 4, "C"),  # 58,924
        "q2": (3, 4, 100, "B"),    # 3,04
        "q3": ("Diện tích tỉnh Ninh Bình khoảng $1411{,}78\\,\\text{km}^2$", "1411,78", 1412, "A"),
        "q4": (["7", "2", "4", "9"], "nhỏ hơn $6$", "12 số", "C"),  # phần nguyên 2 hoặc 4 -> 12 số
        "q5": (("H", "I", "K", "M", "N"), "A"),  # đáy IK -> HM
        "q6": (5, 9, "B"),  # 4/9
        "q7": (r"810\,\text{dm}^2 = 8{,}1\,\text{m}^2", "Đ", r"9\,\text{ha} = 0{,}9\,\text{km}^2", "S"),
        "q8_d": 32,  # (32*3.14/2 + 32)*10 = 822,4 m
        "b1": ("67.54", "58.68", "453.4", "96.7", "52.8", "2.5", "20.16", "4.8"),  # 20.16 / 4.8 = 4.2
        "b2": (10, 16, 15, 90000),  # (10+15)*16/2 = 200; tam giác 5*16/2 = 40 -> 3 600 000 đ
        "b3": ([("An", "1.32"), ("Bình", "1.27"), ("Chi", "1.35"), ("Dũng", "1.3")], "bé đến lớn", "Bình, Dũng, An, Chi"),
        "b4": (r"32{,}5 \times 48 - 32{,}5 : 0{,}5 + 32{,}5 \times 54", "32.5", "48", "0.5", "54", "3250"),
    },
    {
        "code": "1607",
        "q1": (91, 2, 6, 7, "A"),  # 91,267
        "q2": (7, 2, 100, "C"),    # 7,02
        "q3": ("Diện tích tỉnh Thanh Hóa khoảng $11114{,}71\\,\\text{km}^2$", "11114,71", 11115, "B"),
        "q4": (["8", "3", "6", "9"], "nhỏ hơn $5$", "6 số", "B"),  # phần nguyên chỉ có 3 -> 6 số
        "q5": (("E", "F", "G", "H", "I"), "C"),  # đáy FG -> EH
        "q6": (3, 8, "A"),  # 5/8
        "q7": (r"492\,\text{dm}^2 = 49{,}2\,\text{m}^2", "S", r"6\,\text{ha} = 0{,}06\,\text{km}^2", "Đ"),
        "q8_d": 46,  # (46*3.14/2 + 46)*10 = 1182,2 m
        "b1": ("49.85", "78.47", "431.2", "87.5", "56.4", "2.5", "23.04", "4.8"),  # 23.04 / 4.8 = 4.8
        "b2": (11, 18, 15, 85000),  # (11+15)*18/2 = 234; tam giác 4*18/2 = 36 -> 3 060 000 đ
        "b3": ([("An", "1.44"), ("Bình", "1.4"), ("Chi", "1.37"), ("Dũng", "1.48")], "bé đến lớn", "Chi, Bình, An, Dũng"),
        "b4": (r"20{,}26 \times 65 - 20{,}26 : 0{,}2 + 20{,}26 \times 40", "20.26", "65", "0.2", "40", "2026"),
    },
]


def verify_all():
    for s in SPECS:
        # Q8
        d = D(str(s["q8_d"]))
        dist = (d * D("3.14") / 2 + d) * 10
        assert dist == dist.quantize(D("0.1"))
        # B1
        a1, b1, a2, b2, a3, b3, a4, b4 = [D(x) for x in s["b1"]]
        q = a4 / b4
        assert q == q.quantize(D("0.1")), f"{s['code']} B1 div not exact 1dp: {q}"
        # B2
        top, h, bot, price = s["b2"]
        assert ((top + bot) * h) % 2 == 0 and ((bot - top) * h) % 2 == 0
        # B3 ordering check
        ordered = sorted(s["b3"][0], key=lambda it: D(it[1]))
        assert ", ".join(name for name, _ in ordered) == s["b3"][2], f"{s['code']} B3 mismatch!"
        # B4 exact check
        _, base, m1, div_k, m2, exp = s["b4"]
        if div_k.startswith("-"):
            val = D(base) * D(m1) + D(base) / D(div_k[1:]) + D(base) * D(m2)
        else:
            val = D(base) * D(m1) - D(base) / D(div_k) + D(base) * D(m2)
        assert val == D(exp), f"{s['code']} B4 mismatch: {val} vs {exp}"
    print("ALL 7 CODES LOP5 TUAN 16 (HANOI HK1 FORMAT) PASSED 100%!")


def place_option(correct_val, distractors, letter):
    idx = ["A", "B", "C", "D"].index(letter)
    opts = list(distractors)
    opts.insert(idx, correct_val)
    return opts


def build_tex_and_md():
    tex = [PREAMBLE]
    md = [
        "# ĐÁP ÁN & HƯỚNG DẪN CHẤM — TOÁN 5 - TUẦN 16 (7 MÃ ĐỀ `1601–1607`, CHUẨN ĐỀ HK1 HÀ NỘI)\n\n",
        "## I. BẢNG ĐÁP ÁN TRẮC NGHIỆM (4,0 ĐIỂM — 0,5Đ/CÂU)\n\n",
        "| Mã đề | Câu 1 | Câu 2 | Câu 3 | Câu 4 | Câu 5 | Câu 6 | Câu 7 (a; b) | Câu 8 (m) |\n",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n",
    ]
    md_det = ["\n## II. ĐÁP ÁN CHI TIẾT PHẦN TỰ LUẬN (6,0 ĐIỂM)\n\n"]

    for idx, s in enumerate(SPECS):
        code = s["code"]
        if idx > 0:
            tex.append("\\newpage\n")

        # Q1
        u, t1, t2, t3, ans1 = s["q1"]
        corr1 = f"${u}{{,}}{t1}{t2}{t3}$"
        opts1 = place_option(corr1, [f"${u}{{,}}{t2}{t1}{t3}$", f"${u}{{,}}{t1}{t3}{t2}$", f"${u}{{,}}{t3}{t2}{t1}$"], ans1)

        # Q2
        w2, num2, den2, ans2 = s["q2"]
        corr2 = f"${w2}{{,}}0{num2}$"
        opts2 = place_option(corr2, [f"${w2}{{,}}{num2}$", f"${w2}{{,}}{num2}0$", f"${w2}{{,}}00{num2}$"], ans2)

        # Q3
        desc3, raw3, rnd3, ans3 = s["q3"]
        floor3 = int(raw3.split(",")[0])
        other3 = floor3 if rnd3 == floor3 + 1 else floor3 + 1
        d1 = raw3.split(",")[1][0]
        d1_alt = str((int(d1) + 1) % 10)
        opts3 = place_option(
            f"${rnd3}\\,\\text{{km}}^2$",
            [f"${floor3}{{,}}{d1}\\,\\text{{km}}^2$", f"${other3}\\,\\text{{km}}^2$", f"${floor3}{{,}}{d1_alt}\\,\\text{{km}}^2$"],
            ans3,
        )

        # Q4
        cards, cond4, corr4_str, ans4 = s["q4"]
        cards_tex = r"\; ;\; ".join(f"\\theSo{{{c}}}" for c in cards + [","])
        opts4 = ["$4$ số", "$6$ số", "$12$ số", "$24$ số"]

        # Q5
        (A, B, C, H, K), ans5 = s["q5"]
        opts5 = place_option(f"${A}{H}$", [f"${B}{K}$", f"${A}{B}$", f"${A}{C}$"], ans5)

        # Q6
        n6, d6, ans6 = s["q6"]
        rem6 = d6 - n6
        opts6 = place_option(
            rf"$\dfrac{{{rem6}}}{{{d6}}}$",
            [rf"$\dfrac{{{n6}}}{{{d6}}}$", rf"$\dfrac{{{d6}}}{{{d6}}}$", rf"$\dfrac{{{d6}}}{{{n6}}}$"],
            ans6,
        )

        # Q7
        s7a, a7a, s7b, a7b = s["q7"]

        # Q8
        d8 = s["q8_d"]
        dist8 = (D(str(d8)) * D("3.14") / 2 + D(str(d8))) * 10

        md.append(f"| **{code}** | {ans1} | {ans2} | {ans3} | {ans4} ({corr4_str}) | {ans5} (${A}{H}$) | {ans6} ($\\frac{{{rem6}}}{{{d6}}}$) | {a7a}; {a7b} | {vn_md(dist8)} m |\n")

        # B1
        a1, b1, a2, b2, a3, b3, a4, b4 = s["b1"]
        r1 = D(a1) + D(b1)
        r2 = D(a2) - D(b2)
        r3 = D(a3) * D(b3)
        r4 = D(a4) / D(b4)

        # B2
        top, h, bot, price = s["b2"]
        S_land = (top + bot) * h // 2
        tri_base = bot - top
        S_tri = tri_base * h // 2
        money = S_tri * price

        # B3
        b3_rows, b3_dir, b3_ans = s["b3"]

        # B4
        b4_tex, _, _, _, _, b4_ans = s["b4"]

        tex.append(rf'''% =============================================================================
% ========================= MÃ ĐỀ: {code} ========================================
% =============================================================================

% -------------------- TRANG 1: MẶT TRƯỚC --------------------
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 1}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|p{{3.2cm}}|X|}}
\hline
\centering\textbf{{Điểm số}} & \centering\textbf{{Lời nhận xét của thầy cô}} \tabularnewline
\rule{{0pt}}{{1.8cm}} & \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent\textbf{{\large I. TRẮC NGHIỆM (4,0 điểm)}} \textit{{(Khoanh vào chữ cái trước đáp án đúng hoặc thực hiện theo yêu cầu)}}\par
\vspace{{1.6mm}}

\cauTN{{1}}{{Số thập phân gồm ${u}$ đơn vị, ${t1}$ phần mười, ${t2}$ phần trăm, ${t3}$ phần nghìn viết là:}}{{{opts1[0]}}}{{{opts1[1]}}}{{{opts1[2]}}}{{{opts1[3]}}}

\cauTN{{2}}{{Hỗn số ${w2}\dfrac{{{num2}}}{{{den2}}}$ được viết dưới dạng số thập phân là:}}{{{opts2[0]}}}{{{opts2[1]}}}{{{opts2[2]}}}{{{opts2[3]}}}

\cauTN{{3}}{{{desc3}. Làm tròn số đo diện tích đó đến số tự nhiên gần nhất được số:}}{{{opts3[0]}}}{{{opts3[1]}}}{{{opts3[2]}}}{{{opts3[3]}}}

\cauTN{{4}}{{Từ năm tấm thẻ\; {cards_tex}\; lập các số thập phân {cond4} có phần thập phân gồm ba chữ số. Lập được tất cả:}}{{{opts4[0]}}}{{{opts4[1]}}}{{{opts4[2]}}}{{{opts4[3]}}}

\noindent\textbf{{Câu 5.}} Cho tam giác ${A}{B}{C}$ \textit{{(như hình vẽ bên)}}, đường cao ứng với cạnh đáy ${B}{C}$ là:\par
\vspace{{0.8mm}}
\noindent
\begin{{minipage}}[t]{{0.35\linewidth}}
  \vspace{{1.5mm}}
  \hspace*{{0.4cm}}\textbf{{A.}} {opts5[0]}\par\vspace{{2.2mm}}
  \hspace*{{0.4cm}}\textbf{{B.}} {opts5[1]}\par\vspace{{2.2mm}}
  \hspace*{{0.4cm}}\textbf{{C.}} {opts5[2]}\par\vspace{{2.2mm}}
  \hspace*{{0.4cm}}\textbf{{D.}} {opts5[3]}
\end{{minipage}}%
\begin{{minipage}}[t]{{0.62\linewidth}}
  \vspace{{0pt}}\centering
  \hinhTamGiacTu{{{A}}}{{{B}}}{{{C}}}{{{H}}}{{{K}}}
\end{{minipage}}

\vspace{{2.2mm}}

\cauTN{{6}}{{Người ta mở vòi nước chảy vào một bể không có nước. Sau $1$ giờ, vòi đã chảy được $\dfrac{{{n6}}}{{{d6}}}$ bể nước. Phân số chỉ phần bể chưa có nước là:}}{{{opts6[0]}}}{{{opts6[1]}}}{{{opts6[2]}}}{{{opts6[3]}}}

\vspace{{0.8mm}}
\noindent\textbf{{Câu 7.}} Đúng ghi \textbf{{Đ}}, sai ghi \textbf{{S}} vào ô trống:\par
\vspace{{1.6mm}}
\noindent\hspace*{{0.4cm}}%
\makebox[9.2cm][l]{{\textbf{{a)}} ${s7a}$\;\; \oTrong}}%
\textbf{{b)}} ${s7b}$\;\; \oTrong\par

\vspace{{2.4mm}}
\noindent\textbf{{Câu 8.}} Điền vào chỗ chấm:\par
\vspace{{0.8mm}}
\noindent
\begin{{minipage}}[t]{{0.62\linewidth}}
  \vspace{{0pt}}
  Trước nhà Nam có một vườn hoa dạng nửa hình tròn với kích thước như hình vẽ bên. Để rèn luyện sức khoẻ, mỗi buổi sáng, Nam chạy $10$ vòng xung quanh vườn hoa \textit{{(chạy sát mép vườn hoa)}}. Mỗi sáng, bạn Nam chạy được số mét là:\par\vspace{{1.2mm}}
  \noindent\makebox[4.8cm]{{\dotfill}}\,$\text{{m}}$.
\end{{minipage}}\hfill
\begin{{minipage}}[t]{{0.35\linewidth}}
  \vspace{{-1mm}}\centering
  \hinhNuaTron{{{d8}}}
\end{{minipage}}

\vspace{{2.0mm}}
\noindent\textbf{{\large II. TỰ LUẬN (6,0 điểm)}}\par
\vspace{{0.8mm}}

\noindent\textbf{{Bài 1 (2,0 điểm). Đặt tính rồi tính:}}\par\vspace{{0.4mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|X|X|}}
\hline
\oDatTinh[5]{{a)}}{{$ {vn(a1)} + {vn(b1)} $}} &
\oDatTinh[5]{{b)}}{{$ {vn(a2)} - {vn(b2)} $}} &
\oDatTinh[5]{{c)}}{{$ {vn(a3)} \times {vn(b3)} $}} &
\oDatTinh[5]{{d)}}{{$ {vn(a4)} : {vn(b4)} $}} \tabularnewline
\hline
\end{{tabularx}}

\newpage
% -------------------- TRANG 2: MẶT SAU --------------------
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 2}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

% BÀI 2: HÌNH THANG VUÔNG CHIA KHU NHÀ Ở + SÂN VƯỜN TAM GIÁC
\khungBaiTap{{%
  \noindent
  \begin{{minipage}}[t]{{0.64\linewidth}}
    \vspace{{0pt}}
    \textbf{{Bài 2 (2,0 điểm).}} Mảnh đất nhà bác Hoà có dạng hình thang vuông. Bác chia mảnh đất thành hai phần như hình vẽ bên.\par\vspace{{0.4mm}}
    \textbf{{a)}} Tính diện tích mảnh đất đó.\par\vspace{{0.3mm}}
    \textbf{{b)}} Bác Hoà dự định trồng cỏ trên khu sân vườn hình tam giác. Giá tiền mua mỗi mét vuông cỏ là ${fmt_int(price)}$ đồng. Tính số tiền bác Hoà mua cỏ để vừa đủ trồng kín khu sân vườn.\par
    \vspace{{0.5mm}}
    \noindent\textit{{Bài giải:}}
  \end{{minipage}}\hfill
  \begin{{minipage}}[t]{{0.34\linewidth}}
    \vspace{{0pt}}\centering
    \hinhThangVuong{{{top}}}{{{h}}}{{{bot}}}
  \end{{minipage}}
  \vspace{{0.2mm}}
  \dongke{{13}}
}}

\vspace{{1.2mm}}

% BÀI 3: BẢNG SO SÁNH CHIỀU CAO 4 BẠN
\khungBaiTap{{%
  \textbf{{Bài 3 (1,0 điểm).}} Bảng dưới đây cho biết chiều cao của bốn bạn:\par\vspace{{0.8mm}}
  \noindent
  \begin{{tabularx}}{{\linewidth}}{{|>{{\centering\arraybackslash}}p{{3.2cm}}|*{{4}}{{>{{\centering\arraybackslash}}X|}}}}
  \hline
  \textbf{{Tên}} & {b3_rows[0][0]} & {b3_rows[1][0]} & {b3_rows[2][0]} & {b3_rows[3][0]} \\
  \hline
  \textbf{{Chiều cao}} & ${vn(b3_rows[0][1])}\,\text{{m}}$ & ${vn(b3_rows[1][1])}\,\text{{m}}$ & ${vn(b3_rows[2][1])}\,\text{{m}}$ & ${vn(b3_rows[3][1])}\,\text{{m}}$ \\
  \hline
  \end{{tabularx}}\par\vspace{{0.8mm}}
  \textit{{Viết tên các bạn theo thứ tự số đo chiều cao từ {b3_dir} và giải thích cách sắp xếp.}}\par
  \dongke{{6}}
}}

\vspace{{1.2mm}}

% BÀI 4: TÍNH BẰNG CÁCH THUẬN TIỆN
\khungBaiTap{{%
  \textbf{{Bài 4 (1,0 điểm). Tính bằng cách thuận tiện:}}\quad ${b4_tex}$\par\vspace{{0.3mm}}
  \noindent\textit{{Bài làm:}}
  \dongke{{8}}
}}
''')

        md_det.append(f"### MÃ ĐỀ {code}\n")
        md_det.append(f"- **Bài 1 (2,0đ — 0,5đ/ý):** a) `{vn_md(r1)}`; b) `{vn_md(r2)}`; c) `{vn_md(r3)}`; d) `{vn_md(r4)}`.\n")
        md_det.append(f"- **Bài 2 (2,0đ):** a) $S_{{\\text{{đất}}}} = \\frac{{({top} + {bot}) \\times {h}}}{{2}} = {S_land}\\,\\text{{m}}^2$ (1,0đ). b) Đáy tam giác: ${bot} - {top} = {tri_base}\\,\\text{{m}}$; $S_{{\\text{{sân vườn}}}} = \\frac{{{tri_base} \\times {h}}}{{2}} = {S_tri}\\,\\text{{m}}^2$; Tiền cỏ: ${S_tri} \\times {fmt_int_md(price)} = {fmt_int_md(money)}$ đồng (1,0đ).\n")
        md_det.append(f"- **Bài 3 (1,0đ):** Thứ tự từ {b3_dir}: **{b3_ans}** (đổi số thập phân 1 chữ số sang 2 chữ số phần thập phân rồi so sánh cùng phần nguyên $1$).\n")
        md_det.append(f"- **Bài 4 (1,0đ):** Kết quả = **`{b4_ans}`** (đổi phép chia cho số thập phân sang phép nhân, đặt thừa số chung ra tổng/hiệu tròn $100$).\n\n")

    tex.append("\n\\end{document}\n")
    return "".join(tex), "".join(md) + "".join(md_det)


if __name__ == "__main__":
    verify_all()
    tex_str, md_str = build_tex_and_md()
    tex_path = os.path.join(BASE_DIR, "Phieu_Bai_Tap_Tuan_16_Toan5.tex")
    pdf_path = os.path.join(BASE_DIR, "Phieu_Bai_Tap_Tuan_16_Toan5.pdf")
    md_path = os.path.join(BASE_DIR, "DAP_AN_VA_THANG_DIEM.md")
    open(tex_path, "w", encoding="utf-8").write(tex_str)
    open(md_path, "w", encoding="utf-8").write(md_str)
    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_16_Toan5.tex"],
            cwd=BASE_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    for ext in (".aux", ".log", ".thm"):
        p = tex_path[:-4] + ext
        if os.path.exists(p):
            os.remove(p)
    d = pymupdf.open(pdf_path)
    n = len(d)
    print(f"LOP5 TUAN 16 PDF => {n} pages (expected 14 = 7 codes x 2 pages)")
    brain = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"
    for i in (0, 1, 2, 3):
        if i < n:
            d[i].get_pixmap(dpi=140).save(os.path.join(brain, f"t16_lop5_hn_p{i+1}.png"))
    d.close()
    assert n == 14, f"Expected 14 pages, got {n}!"
    print("RENDERED PREVIEW PAGES OK!")
