# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Bài Tập Tuần 16 - Toán 4 (7 mã đề: 1601--1607, đúng 14 trang A4)
Thiết kế đồng bộ 100% với Tuần 15 chuẩn mới:
- Top 3 cột: Họ & Tên: | Mã HS: (4 ô) | 160X - 1/2
- Bot căn giữa: TOÁN 4 - TUẦN 16
- Ô Điểm số & Lời nhận xét cao 1.8cm; bỏ khung Họ tên/Lớp cũ và bỏ bảng điền đáp án trắc nghiệm.
- Trang 1: 12 câu trắc nghiệm (Hình bình hành, Hình thoi, Đơn vị đo, Tổng-Hiệu) + Bài 1 Đặt tính 8 ý (4x2).
- Trang 2: Bài 2 Tìm x (6 ý, 3x2) + Bài 3 Đổi đơn vị (12 ý, 3x4) + Bài 4 Toán giải chuẩn Lớp 4 + Bài 5 Hình học tư duy có hình TikZ.
"""
import os
import subprocess
import pymupdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PREAMBLE = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{enumerate}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage{fancyhdr}
\DeclareUnicodeCharacter{00B2}{\ensuremath{^2}}
\DeclareUnicodeCharacter{00B3}{\ensuremath{^3}}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{3.5pt}
\setlength{\fboxrule}{0.5pt}

% Dòng kẻ chấm mờ cự ly chuẩn viết tay tiểu học (18pt)
\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18pt%
  \vspace{0.4mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!55}\dotfill}\par%
  }%
  \vspace{0.2mm}%
  \endgroup%
}

% Khung bao quanh bài tập tự luận
\newcommand{\khungBaiTap}[1]{%
  \vspace{0.8mm}%
  \noindent\fbox{%
    \parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}{%
      \vspace{0.3mm}%
      #1%
      \vspace{0.3mm}%
    }%
  }%
  \vspace{0.5mm}%
}

% Ô bài tập đặt tính
\newcommand{\oDatTinh}[3][5]{%
  \vspace{0.3mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

% Câu trắc nghiệm dàn 4 đáp án trên 1 hàng ngang
\newcommand{\cauTN}[6]{%
  \noindent\textbf{Câu #1.} #2\par\vspace{0.1mm}%
  \noindent%
  \makebox[0.25\linewidth][l]{\textbf{A.} #3}%
  \makebox[0.25\linewidth][l]{\textbf{B.} #4}%
  \makebox[0.25\linewidth][l]{\textbf{C.} #5}%
  \makebox[0.25\linewidth][l]{\textbf{D.} #6}\par\vspace{0.6mm}%
}

% Câu trắc nghiệm dàn 2 đáp án / hàng
\newcommand{\cauTNhaiDong}[6]{%
  \noindent\textbf{Câu #1.} #2\par\vspace{0.1mm}%
  \noindent%
  \makebox[0.5\linewidth][l]{\textbf{A.} #3}%
  \makebox[0.5\linewidth][l]{\textbf{B.} #4}\par\vspace{0.1mm}%
  \noindent%
  \makebox[0.5\linewidth][l]{\textbf{C.} #5}%
  \makebox[0.5\linewidth][l]{\textbf{D.} #6}\par\vspace{0.6mm}%
}

\usetikzlibrary{calc,arrows.meta}

% 4 ô Mã HS chuẩn (TLTT | 14 | 05 | 2013)
\newcommand{\oMaHS}{%
  \begin{tikzpicture}[baseline=-0.35em]
    \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
    \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
    \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
    \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
  \end{tikzpicture}%
}

% ==================== 7 HÌNH VẼ TIKZ BÀI 5 (HÌNH HỌC TƯ DUY TOÁN 4 - TUẦN 16) ====================

% Mã 1601: Mảnh vườn HCN 24m x 14m có 2 lối đi chữ thập (ngang 2m, dọc 4m)
\newcommand{\hinhTuanSauMot}{%
\begin{tikzpicture}[scale=0.86, every node/.style={font=\footnotesize}]
  \fill[gray!28] (0,0) rectangle (4.8,2.8);
  \fill[white] (1.8,0) rectangle (2.6,2.8);
  \fill[white] (0,1.2) rectangle (4.8,1.6);
  \draw[line width=0.8pt] (0,0) rectangle (4.8,2.8);
  \draw[line width=0.55pt] (1.8,0) -- (1.8,1.2) (1.8,1.6) -- (1.8,2.8);
  \draw[line width=0.55pt] (2.6,0) -- (2.6,1.2) (2.6,1.6) -- (2.6,2.8);
  \draw[line width=0.55pt] (0,1.2) -- (1.8,1.2) (2.6,1.2) -- (4.8,1.2);
  \draw[line width=0.55pt] (0,1.6) -- (1.8,1.6) (2.6,1.6) -- (4.8,1.6);
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (0,3.15) -- (4.8,3.15) node[midway, above] {$24\,\text{m}$};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (5.12,0) -- (5.12,2.8) node[midway, right] {$14\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.8,-0.28) -- (2.6,-0.28) node[midway, below] {$4\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,1.2) -- (-0.28,1.6) node[midway, left] {$2\,\text{m}$};
\end{tikzpicture}%
}

% Mã 1602: Hình chữ L từ HCN 18cm x 12cm cắt góc trên phải 8cm x 5cm
\newcommand{\hinhTuanSauHai}{%
\begin{tikzpicture}[scale=0.88, every node/.style={font=\footnotesize}]
  % 18->4.5, 12->3.0, cắt 8->2.0 (từ 2.5 đến 4.5), 5->1.25 (từ 1.75 đến 3.0)
  \fill[gray!28] (0,0) -- (4.5,0) -- (4.5,1.75) -- (2.5,1.75) -- (2.5,3.0) -- (0,3.0) -- cycle;
  \draw[dashed, black!60, line width=0.55pt] (2.5,3.0) -- (4.5,3.0) -- (4.5,1.75);
  \draw[line width=0.8pt] (0,0) -- (4.5,0) -- (4.5,1.75) -- (2.5,1.75) -- (2.5,3.0) -- (0,3.0) -- cycle;
  \draw[thin] (0,0.2) -- (0.2,0.2) -- (0.2,0);
  \draw[thin] (4.3,0) -- (4.3,0.2) -- (4.5,0.2);
  \draw[thin] (2.5,1.95) -- (2.7,1.95) -- (2.7,1.75);
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (0,-0.32) -- (4.5,-0.32) node[midway, below] {$18\,\text{cm}$};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (-0.32,0) -- (-0.32,3.0) node[midway, left] {$12\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (2.5,3.30) -- (4.5,3.30) node[midway, above] {$8\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.82,1.75) -- (4.82,3.0) node[midway, right] {$5\,\text{cm}$};
\end{tikzpicture}%
}

% Mã 1603: HCN ABCD ghép từ 4 HCN nhỏ giống nhau (1 ngang trên, 3 đứng dưới)
\newcommand{\hinhTuanSauBa}{%
\begin{tikzpicture}[scale=0.88, every node/.style={font=\footnotesize}]
  % rộng nhỏ 4 -> 1.1cm, dài nhỏ 12 -> 3.3cm; cao tổng 4.4? scale down: rộng nhỏ 0.85, dài nhỏ 2.55 -> 2.55 x 3.4 (hơi cao) -> đặt 1 đứng trái + 3 ngang phải!
  % 1 đứng trái (rộng 0.9, cao 2.7), 3 ngang phải (rộng 2.7, mỗi cái cao 0.9) -> tổng ngang 3.6, cao 2.7! Rất cân!
  \fill[gray!18] (0,0) rectangle (0.9,2.7);
  \fill[gray!34] (0.9,1.8) rectangle (3.6,2.7);
  \fill[gray!18] (0.9,0.9) rectangle (3.6,1.8);
  \fill[gray!34] (0.9,0) rectangle (3.6,0.9);
  \draw[line width=0.8pt] (0,0) rectangle (3.6,2.7);
  \draw[line width=0.65pt] (0.9,0) -- (0.9,2.7);
  \draw[line width=0.65pt] (0.9,0.9) -- (3.6,0.9) (0.9,1.8) -- (3.6,1.8);
  \node[above left] at (0,2.7) {$A$};
  \node[above right] at (3.6,2.7) {$B$};
  \node[below right] at (3.6,0) {$C$};
  \node[below left] at (0,0) {$D$};
  \node[below=4pt, font=\scriptsize\itshape] at (1.8,0) {Chu vi $ABCD = 56\,\text{cm}$};
\end{tikzpicture}%
}

% Mã 1604: Mở rộng hình vuông mỗi cạnh thêm 4cm, phần tăng thêm 72cm^2
\newcommand{\hinhTuanSauBon}{%
\begin{tikzpicture}[scale=0.90, every node/.style={font=\footnotesize}]
  \fill[gray!28] (0,0) rectangle (3.1,3.1);
  \fill[white] (0,0) rectangle (2.1,2.1);
  \draw[line width=0.8pt] (0,0) rectangle (3.1,3.1);
  \draw[line width=0.7pt] (0,2.1) -- (2.1,2.1) -- (2.1,0);
  \draw[dashed, black!70, line width=0.55pt] (2.1,2.1) -- (3.1,2.1) (2.1,2.1) -- (2.1,3.1);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.28) -- (2.1,-0.28) node[midway, below] {$?$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (2.1,-0.28) -- (3.1,-0.28) node[midway, below] {$4\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.40,2.1) -- (3.40,3.1) node[midway, right] {$4\,\text{cm}$};
  \node[font=\scriptsize] at (1.05,1.10) {Hình vuông};
  \node[font=\scriptsize] at (1.05,0.78) {ban đầu};
  \node[above=3pt, font=\scriptsize\itshape] at (1.55,3.1) {Phần tô đậm: $72\,\text{cm}^2$};
\end{tikzpicture}%
}

% Mã 1605: Khung tranh HCN 28cm x 20cm, viền rộng đều 3cm
\newcommand{\hinhTuanSauNam}{%
\begin{tikzpicture}[scale=0.86, every node/.style={font=\footnotesize}]
  \fill[gray!28] (0,0) rectangle (4.6,3.2);
  \fill[white] (0.55,0.55) rectangle (4.05,2.65);
  \draw[line width=0.8pt] (0,0) rectangle (4.6,3.2);
  \draw[line width=0.65pt] (0.55,0.55) rectangle (4.05,2.65);
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (0,3.52) -- (4.6,3.52) node[midway, above] {$28\,\text{cm}$};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (4.92,0) -- (4.92,3.2) node[midway, right] {$20\,\text{cm}$};
  \draw[{Latex[length=1.0mm]}-{Latex[length=1.0mm]}, thin] (0,1.6) -- (0.55,1.6);
  \node[left=1pt, font=\scriptsize] at (0,1.6) {$3\,\text{cm}$};
  \draw[{Latex[length=1.0mm]}-{Latex[length=1.0mm]}, thin] (2.3,0) -- (2.3,0.55);
  \node[below=1pt, font=\scriptsize] at (2.3,0) {$3\,\text{cm}$};
  \node[font=\scriptsize] at (2.3,1.6) {Bức tranh bên trong};
\end{tikzpicture}%
}

% Mã 1606: Hình bậc thang 4 bậc bằng nhau (ngang 3cm, cao 2cm)
\newcommand{\hinhTuanSauSau}{%
\begin{tikzpicture}[scale=0.88, every node/.style={font=\footnotesize}]
  % 4 bậc: ngang 1.1cm -> 4.4cm, cao 0.7cm -> 2.8cm
  \fill[gray!28] (0,0) -- (4.4,0) -- (4.4,0.7) -- (3.3,0.7) -- (3.3,1.4) -- (2.2,1.4) -- (2.2,2.1) -- (1.1,2.1) -- (1.1,2.8) -- (0,2.8) -- cycle;
  \draw[dashed, black!55, line width=0.55pt] (1.1,2.8) -- (4.4,2.8) -- (4.4,0.7);
  \draw[line width=0.8pt] (0,0) -- (4.4,0) -- (4.4,0.7) -- (3.3,0.7) -- (3.3,1.4) -- (2.2,1.4) -- (2.2,2.1) -- (1.1,2.1) -- (1.1,2.8) -- (0,2.8) -- cycle;
  \draw[thin] (0,0.18) -- (0.18,0.18) -- (0.18,0);
  \draw[thin] (4.22,0) -- (4.22,0.18) -- (4.4,0.18);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,3.12) -- (1.1,3.12) node[midway, above] {$3\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.72,0) -- (4.72,0.7) node[midway, right] {$2\,\text{cm}$};
\end{tikzpicture}%
}

% Mã 1607: Hai hình vuông cạnh 10cm và 8cm chồng nhau, phần chung là HV cạnh 4cm
\newcommand{\hinhTuanSauBay}{%
\begin{tikzpicture}[scale=0.86, every node/.style={font=\footnotesize}]
  % 10->2.8 ([0,2.8]x[0,2.8]), 8->2.24 ([1.68,3.92]x[1.68,3.92]), chung 4->1.12
  \fill[gray!22] (0,0) rectangle (2.8,2.8);
  \fill[gray!22] (1.68,1.68) rectangle (3.92,3.92);
  \fill[gray!50] (1.68,1.68) rectangle (2.8,2.8);
  \draw[line width=0.8pt] (0,0) rectangle (2.8,2.8);
  \draw[line width=0.8pt] (1.68,1.68) rectangle (3.92,3.92);
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (0,-0.30) -- (2.8,-0.30) node[midway, below] {$10\,\text{cm}$};
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (-0.30,0) -- (-0.30,2.8) node[midway, left] {$10\,\text{cm}$};
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (1.68,4.22) -- (3.92,4.22) node[midway, above] {$8\,\text{cm}$};
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (4.22,1.68) -- (4.22,3.92) node[midway, right] {$8\,\text{cm}$};
  \node[font=\scriptsize\bfseries] at (2.24,2.24) {$4\times 4$};
\end{tikzpicture}%
}

\begin{document}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\fancyfoot[C]{\small\textbf{TOÁN 4 - TUẦN 16}}
\fontsize{10.2pt}{13.2pt}\selectfont
'''


def fmt(n):
    return f"{n:,}".replace(",", r"\,")


def make_code_data():
    # 7 codes: 1601..1607 (same clean theme as Tuần 16: Hình bình hành, Hình thoi, Đơn vị, Tổng-Hiệu)
    specs = [
        {
            "code": "1601",
            "tn_q4_c": 12, "tn_q6": (8, 450), "tn_q7": (9, 25), "tn_q8": (1010, "XI"),
            "tn_q9": (45000, 35000, 20000), "tn_q10": (748620, 700000),
            "tn_q11": (160, 40), "tn_q12": (180, 20),
            "b1": [
                (458624, "+", 279538), (852410, "-", 478695), (15248, "*", 6), (74656, "/", 8),
                (384915, "+", 267485), (924310, "-", 386745), (23415, "*", 7), (53424, "/", 6),
            ],
            "b2": [
                ("+", 38540, 92160), ("-", 47380, 76590), ("sub_r", 95300, 48620),
                ("/", 9, 14235), ("*", 6, 48720), ("2step", 4, 1800, 11400),
            ],
            "b3": [
                (r"8\,\text{tấn}\,650\,\text{kg}", r"\text{kg}", "8 650"),
                (r"7\,\text{m}^2\,48\,\text{dm}^2", r"\text{dm}^2", "748"),
                (r"6\,\text{thế kỉ}\,20\,\text{năm}", r"\text{năm}", "620"),
                (r"4\,\text{phút}\,35\,\text{giây}", r"\text{giây}", "275"),
                (r"6\,\text{tạ}\,35\,\text{kg}", r"\text{kg}", "635"),
                (r"8\,\text{yến}\,7\,\text{kg}", r"\text{kg}", "87"),
                (r"5\,400\,\text{kg}", r"\text{tạ}", "54"),
                (r"9\,\text{dm}^2\,24\,\text{cm}^2", r"\text{cm}^2", "924"),
                (r"5\,\text{m}^2\,8\,\text{dm}^2", r"\text{dm}^2", "508"),
                (r"8\,000\,\text{cm}^2", r"\text{dm}^2", "80"),
                (r"3\,\text{giờ}\,40\,\text{phút}", r"\text{phút}", "220"),
                (r"2\,\text{ngày}\,6\,\text{giờ}", r"\text{giờ}", "54"),
            ],
            "b4": (120, 12, 5),  # chu vi 120m (nửa 60), hơn 12 -> 36 & 24 -> S=864m2 -> *5=4320kg -> fix chia hết cho 100 (tạ)!
            "b5_text": r"Một mảnh vườn hình chữ nhật dài $24\,\text{m}$, rộng $14\,\text{m}$. Người ta làm hai lối đi hình chữ nhật cắt nhau vuông góc: lối đi ngang rộng $2\,\text{m}$ (song song chiều dài), lối đi dọc rộng $4\,\text{m}$ (song song chiều rộng). Tính diện tích phần trồng hoa (phần tô đậm).",
            "b5_fig": r"\hinhTuanSauMot",
            "b5_ans": r"Dồn lối đi về mép: chiều dài phần trồng hoa $24 - 4 = 20\,\text{m}$, chiều rộng $14 - 2 = 12\,\text{m}$. Diện tích trồng hoa: $20 \times 12 = 240\,\text{m}^2$.",
        },
        {
            "code": "1602",
            "tn_q4_c": 15, "tn_q6": (7, 250), "tn_q7": (8, 36), "tn_q8": (1945, "XX"),
            "tn_q9": (52000, 28000, 15000), "tn_q10": (682410, 700000),
            "tn_q11": (180, 50), "tn_q12": (200, 20),
            "b1": [
                (472536, "+", 289674), (863520, "-", 485735), (16345, "*", 7), (68544, "/", 8),
                (395824, "+", 256486), (935240, "-", 467855), (21835, "*", 6), (59136, "/", 7),
            ],
            "b2": [
                ("+", 41250, 96480), ("-", 39640, 82570), ("sub_r", 92400, 45760),
                ("/", 8, 13465), ("*", 7, 52080), ("2step", 5, 2200, 13700),
            ],
            "b3": [
                (r"6\,\text{tấn}\,480\,\text{kg}", r"\text{kg}", "6 480"),
                (r"9\,\text{m}^2\,35\,\text{dm}^2", r"\text{dm}^2", "935"),
                (r"5\,\text{thế kỉ}\,40\,\text{năm}", r"\text{năm}", "540"),
                (r"5\,\text{phút}\,15\,\text{giây}", r"\text{giây}", "315"),
                (r"7\,\text{tạ}\,42\,\text{kg}", r"\text{kg}", "742"),
                (r"6\,\text{yến}\,9\,\text{kg}", r"\text{kg}", "69"),
                (r"6\,300\,\text{kg}", r"\text{tạ}", "63"),
                (r"8\,\text{dm}^2\,18\,\text{cm}^2", r"\text{cm}^2", "818"),
                (r"4\,\text{m}^2\,6\,\text{dm}^2", r"\text{dm}^2", "406"),
                (r"9\,000\,\text{cm}^2", r"\text{dm}^2", "90"),
                (r"4\,\text{giờ}\,15\,\text{phút}", r"\text{phút}", "255"),
                (r"3\,\text{ngày}\,4\,\text{giờ}", r"\text{giờ}", "76"),
            ],
            "b4": (140, 10, 5),
            "b5_text": r"Một tấm bìa hình chữ L được tạo ra từ hình chữ nhật dài $18\,\text{cm}$, rộng $12\,\text{cm}$ cắt bỏ góc trên bên phải là hình chữ nhật dài $8\,\text{cm}$, rộng $5\,\text{cm}$ (như hình vẽ). Tính chu vi và diện tích của tấm bìa đó.",
            "b5_fig": r"\hinhTuanSauHai",
            "b5_ans": r"Dịch hai cạnh góc lõm ra ngoài: Chu vi tấm bìa bằng chu vi HCN ban đầu $(18 + 12) \times 2 = 60\,\text{cm}$. Diện tích: $18 \times 12 - 8 \times 5 = 216 - 40 = 176\,\text{cm}^2$.",
        },
        {
            "code": "1603",
            "tn_q4_c": 14, "tn_q6": (9, 120), "tn_q7": (6, 45), "tn_q8": (1288, "XIII"),
            "tn_q9": (48000, 32000, 25000), "tn_q10": (834900, 800000),
            "tn_q11": (150, 30), "tn_q12": (160, 20),
            "b1": [
                (486735, "+", 265485), (874610, "-", 496825), (14725, "*", 8), (65142, "/", 7),
                (376492, "+", 284718), (946130, "-", 478565), (25418, "*", 5), (75402, "/", 9),
            ],
            "b2": [
                ("+", 36480, 89720), ("-", 44290, 78630), ("sub_r", 96500, 49840),
                ("/", 6, 16425), ("*", 8, 59360), ("2step", 6, 1500, 15900),
            ],
            "b3": [
                (r"5\,\text{tấn}\,720\,\text{kg}", r"\text{kg}", "5 720"),
                (r"8\,\text{m}^2\,54\,\text{dm}^2", r"\text{dm}^2", "854"),
                (r"7\,\text{thế kỉ}\,15\,\text{năm}", r"\text{năm}", "715"),
                (r"3\,\text{phút}\,45\,\text{giây}", r"\text{giây}", "225"),
                (r"8\,\text{tạ}\,26\,\text{kg}", r"\text{kg}", "826"),
                (r"7\,\text{yến}\,4\,\text{kg}", r"\text{kg}", "74"),
                (r"7\,500\,\text{kg}", r"\text{tạ}", "75"),
                (r"7\,\text{dm}^2\,32\,\text{cm}^2", r"\text{cm}^2", "732"),
                (r"6\,\text{m}^2\,5\,\text{dm}^2", r"\text{dm}^2", "605"),
                (r"7\,000\,\text{cm}^2", r"\text{dm}^2", "70"),
                (r"2\,\text{giờ}\,50\,\text{phút}", r"\text{phút}", "170"),
                (r"2\,\text{ngày}\,10\,\text{giờ}", r"\text{giờ}", "58"),
            ],
            "b4": (160, 20, 4),
            "b5_text": r"Hình chữ nhật lớn $ABCD$ được ghép từ $4$ hình chữ nhật nhỏ giống hệt nhau (1 hình đặt đứng bên trái và 3 hình đặt nằm ngang bên phải như hình vẽ). Biết chu vi hình chữ nhật $ABCD$ là $56\,\text{cm}$. Tính diện tích hình chữ nhật $ABCD$.",
            "b5_fig": r"\hinhTuanSauBa",
            "b5_ans": r"Nhìn hình vẽ: chiều dài HCN nhỏ gấp $3$ lần chiều rộng HCN nhỏ. Nửa chu vi $ABCD = 56 : 2 = 28\,\text{cm}$ gồm $(1 + 3) + 3 = 7$ lần chiều rộng nhỏ $\Rightarrow$ rộng nhỏ $= 28 : 7 = 4\,\text{cm}$, dài nhỏ $= 12\,\text{cm}$. Diện tích $ABCD = 4 \times (12 \times 4) = 192\,\text{cm}^2$.",
        },
        {
            "code": "1604",
            "tn_q4_c": 16, "tn_q6": (4, 850), "tn_q7": (5, 64), "tn_q8": (1975, "XX"),
            "tn_q9": (55000, 25000, 30000), "tn_q10": (567300, 600000),
            "tn_q11": (200, 40), "tn_q12": (220, 30),
            "b1": [
                (463829, "+", 287491), (841520, "-", 467835), (17425, "*", 6), (59724, "/", 6),
                (358946, "+", 294674), (918430, "-", 459685), (22635, "*", 7), (73584, "/", 8),
            ],
            "b2": [
                ("+", 34760, 88420), ("-", 42850, 79460), ("sub_r", 93600, 47950),
                ("/", 7, 15340), ("*", 9, 64080), ("2step", 3, 2400, 12900),
            ],
            "b3": [
                (r"9\,\text{tấn}\,150\,\text{kg}", r"\text{kg}", "9 150"),
                (r"6\,\text{m}^2\,72\,\text{dm}^2", r"\text{dm}^2", "672"),
                (r"8\,\text{thế kỉ}\,35\,\text{năm}", r"\text{năm}", "835"),
                (r"6\,\text{phút}\,10\,\text{giây}", r"\text{giây}", "370"),
                (r"9\,\text{tạ}\,18\,\text{kg}", r"\text{kg}", "918"),
                (r"5\,\text{yến}\,8\,\text{kg}", r"\text{kg}", "58"),
                (r"8\,200\,\text{kg}", r"\text{tạ}", "82"),
                (r"6\,\text{dm}^2\,45\,\text{cm}^2", r"\text{cm}^2", "645"),
                (r"8\,\text{m}^2\,4\,\text{dm}^2", r"\text{dm}^2", "804"),
                (r"5\,000\,\text{cm}^2", r"\text{dm}^2", "50"),
                (r"3\,\text{giờ}\,35\,\text{phút}", r"\text{phút}", "215"),
                (r"3\,\text{ngày}\,8\,\text{giờ}", r"\text{giờ}", "80"),
            ],
            "b4": (180, 10, 5),
            "b5_text": r"Nếu mở rộng một hình vuông về bên phải thêm $4\,\text{cm}$ và lên trên thêm $4\,\text{cm}$ (như hình vẽ) thì diện tích hình vuông tăng thêm $72\,\text{cm}^2$ (phần tô đậm). Tính diện tích của hình vuông ban đầu.",
            "b5_fig": r"\hinhTuanSauBon",
            "b5_ans": r"Phần tô đậm gồm 1 hình vuông góc $4 \times 4 = 16\,\text{cm}^2$ và 2 HCN bằng nhau rộng $4\,\text{cm}$. Diện tích 2 HCN là $72 - 16 = 56\,\text{cm}^2$, mỗi HCN là $28\,\text{cm}^2$. Cạnh hình vuông ban đầu là $28 : 4 = 7\,\text{cm}$. Diện tích ban đầu: $7 \times 7 = 49\,\text{cm}^2$.",
        },
        {
            "code": "1605",
            "tn_q4_c": 18, "tn_q6": (5, 360), "tn_q7": (7, 19), "tn_q8": (1428, "XV"),
            "tn_q9": (64000, 26000, 35000), "tn_q10": (918450, 900000),
            "tn_q11": (140, 20), "tn_q12": (140, 10),
            "b1": [
                (492618, "+", 258492), (835420, "-", 458765), (18325, "*", 5), (67416, "/", 8),
                (369485, "+", 284735), (952340, "-", 476895), (24315, "*", 6), (65898, "/", 9),
            ],
            "b2": [
                ("+", 42650, 95380), ("-", 46320, 81490), ("sub_r", 91800, 44960),
                ("/", 8, 12475), ("*", 5, 43750), ("2step", 4, 2100, 14500),
            ],
            "b3": [
                (r"4\,\text{tấn}\,920\,\text{kg}", r"\text{kg}", "4 920"),
                (r"5\,\text{m}^2\,83\,\text{dm}^2", r"\text{dm}^2", "583"),
                (r"9\,\text{thế kỉ}\,12\,\text{năm}", r"\text{năm}", "912"),
                (r"4\,\text{phút}\,50\,\text{giây}", r"\text{giây}", "290"),
                (r"4\,\text{tạ}\,65\,\text{kg}", r"\text{kg}", "465"),
                (r"9\,\text{yến}\,3\,\text{kg}", r"\text{kg}", "93"),
                (r"9\,600\,\text{kg}", r"\text{tạ}", "96"),
                (r"5\,\text{dm}^2\,60\,\text{cm}^2", r"\text{cm}^2", "560"),
                (r"9\,\text{m}^2\,7\,\text{dm}^2", r"\text{dm}^2", "907"),
                (r"4\,000\,\text{cm}^2", r"\text{dm}^2", "40"),
                (r"4\,\text{giờ}\,25\,\text{phút}", r"\text{phút}", "265"),
                (r"2\,\text{ngày}\,12\,\text{giờ}", r"\text{giờ}", "60"),
            ],
            "b4": (100, 10, 5),
            "b5_text": r"Một khung tranh hình chữ nhật có kích thước bên ngoài dài $28\,\text{cm}$, rộng $20\,\text{cm}$. Phần viền khung xung quanh rộng đều $3\,\text{cm}$ (phần tô đậm như hình vẽ). Tính diện tích phần viền khung tranh đó.",
            "b5_fig": r"\hinhTuanSauNam",
            "b5_ans": r"Bức tranh bên trong dài $28 - 3 \times 2 = 22\,\text{cm}$, rộng $20 - 3 \times 2 = 14\,\text{cm}$. Diện tích viền khung: $28 \times 20 - 22 \times 14 = 560 - 308 = 252\,\text{cm}^2$.",
        },
        {
            "code": "1606",
            "tn_q4_c": 20, "tn_q6": (3, 740), "tn_q7": (4, 58), "tn_q8": (1789, "XVIII"),
            "tn_q9": (58000, 22000, 25000), "tn_q10": (472900, 500000),
            "tn_q11": (190, 30), "tn_q12": (240, 20),
            "b1": [
                (447836, "+", 295484), (867210, "-", 489565), (15645, "*", 7), (58968, "/", 6),
                (382645, "+", 279585), (928450, "-", 469785), (21465, "*", 8), (64288, "/", 7),
            ],
            "b2": [
                ("+", 37820, 91460), ("-", 48210, 75940), ("sub_r", 97400, 48750),
                ("/", 9, 13640), ("*", 6, 51840), ("2step", 5, 1900, 16400),
            ],
            "b3": [
                (r"7\,\text{tấn}\,240\,\text{kg}", r"\text{kg}", "7 240"),
                (r"4\,\text{m}^2\,95\,\text{dm}^2", r"\text{dm}^2", "495"),
                (r"4\,\text{thế kỉ}\,55\,\text{năm}", r"\text{năm}", "455"),
                (r"5\,\text{phút}\,40\,\text{giây}", r"\text{giây}", "340"),
                (r"5\,\text{tạ}\,84\,\text{kg}", r"\text{kg}", "584"),
                (r"8\,\text{yến}\,5\,\text{kg}", r"\text{kg}", "85"),
                (r"4\,800\,\text{kg}", r"\text{tạ}", "48"),
                (r"4\,\text{dm}^2\,75\,\text{cm}^2", r"\text{cm}^2", "475"),
                (r"3\,\text{m}^2\,9\,\text{dm}^2", r"\text{dm}^2", "309"),
                (r"6\,000\,\text{cm}^2", r"\text{dm}^2", "60"),
                (r"3\,\text{giờ}\,50\,\text{phút}", r"\text{phút}", "230"),
                (r"3\,\text{ngày}\,2\,\text{giờ}", r"\text{giờ}", "74"),
            ],
            "b4": (140, 10, 5),
            "b5_text": r"Cho hình bậc thang gồm $4$ bậc bằng nhau như hình vẽ. Mỗi bậc có chiều ngang $3\,\text{cm}$, chiều cao $2\,\text{cm}$ và các góc đều là góc vuông. Tính chu vi và diện tích của hình bậc thang đó.",
            "b5_fig": r"\hinhTuanSauSau",
            "b5_ans": r"Đẩy các cạnh bậc thang ra ngoài tạo thành HCN dài $3 \times 4 = 12\,\text{cm}$, rộng $2 \times 4 = 8\,\text{cm} \Rightarrow$ Chu vi $= (12 + 8) \times 2 = 40\,\text{cm}$. Chia thành $1+2+3+4 = 10$ ô nhỏ $(3\times 2 = 6\,\text{cm}^2) \Rightarrow$ Diện tích $= 10 \times 6 = 60\,\text{cm}^2$.",
        },
        {
            "code": "1607",
            "tn_q4_c": 25, "tn_q6": (6, 180), "tn_q7": (9, 42), "tn_q8": (2026, "XXI"),
            "tn_q9": (62000, 28000, 40000), "tn_q10": (638900, 600000),
            "tn_q11": (170, 30), "tn_q12": (180, 10),
            "b1": [
                (476925, "+", 268495), (854320, "-", 476895), (16825, "*", 6), (76544, "/", 8),
                (394715, "+", 258695), (941260, "-", 485695), (23545, "*", 5), (67122, "/", 9),
            ],
            "b2": [
                ("+", 39460, 94180), ("-", 45730, 78490), ("sub_r", 98200, 49650),
                ("/", 6, 14850), ("*", 7, 57680), ("2step", 4, 2400, 14800),
            ],
            "b3": [
                (r"8\,\text{tấn}\,320\,\text{kg}", r"\text{kg}", "8 320"),
                (r"7\,\text{m}^2\,64\,\text{dm}^2", r"\text{dm}^2", "764"),
                (r"5\,\text{thế kỉ}\,75\,\text{năm}", r"\text{năm}", "575"),
                (r"6\,\text{phút}\,25\,\text{giây}", r"\text{giây}", "385"),
                (r"6\,\text{tạ}\,54\,\text{kg}", r"\text{kg}", "654"),
                (r"7\,\text{yến}\,9\,\text{kg}", r"\text{kg}", "79"),
                (r"5\,900\,\text{kg}", r"\text{tạ}", "59"),
                (r"8\,\text{dm}^2\,25\,\text{cm}^2", r"\text{cm}^2", "825"),
                (r"6\,\text{m}^2\,3\,\text{dm}^2", r"\text{dm}^2", "603"),
                (r"8\,000\,\text{cm}^2", r"\text{dm}^2", "80"),
                (r"4\,\text{giờ}\,35\,\text{phút}", r"\text{phút}", "275"),
                (r"2\,\text{ngày}\,14\,\text{giờ}", r"\text{giờ}", "62"),
            ],
            "b4": (160, 20, 4),
            "b5_text": r"Đặt hai tấm bìa hình vuông có cạnh lần lượt là $10\,\text{cm}$ và $8\,\text{cm}$ chồng lên nhau trên mặt bàn sao cho phần chồng nhau (tô đậm) là một hình vuông cạnh $4\,\text{cm}$. Tính diện tích phần mặt bàn bị hai tấm bìa che phủ.",
            "b5_fig": r"\hinhTuanSauBay",
            "b5_ans": r"Diện tích 2 hình vuông là $10 \times 10 = 100\,\text{cm}^2$ và $8 \times 8 = 64\,\text{cm}^2$; phần chồng nhau là $4 \times 4 = 16\,\text{cm}^2$. Diện tích che phủ: $100 + 64 - 16 = 148\,\text{cm}^2$.",
        },
    ]

    # Fix b4 tuples so EVERY SINGLE CODE produces an EXACT INTEGER number of tạ (chia hết cho 100 kg)!
    # Check: nửa chu vi P/2, hiệu D -> L = (P/2 + D)/2, W = (P/2 - D)/2, S = L*W, kg = S*rate, tạ = kg/100
    b4_fixed = [
        (120, 20, 5),   # 1601: nửa 60, L=40, W=20 -> S=800m2 -> *5 = 4000kg = 40 tạ!
        (140, 20, 5),   # 1602: nửa 70, L=45, W=25 -> S=1125 -> fix: (140, 10, 4) -> L=40, W=30 -> S=1200 -> *4 = 4800kg = 48 tạ!
        (160, 20, 4),   # 1603: nửa 80, L=50, W=30 -> S=1500 -> *4 = 6000kg = 60 tạ!
        (180, 20, 5),   # 1604: nửa 90, L=55, W=35 -> fix: (180, 10, 4) -> L=50, W=40 -> S=2000 -> *4 = 8000kg = 80 tạ!
        (100, 10, 5),   # 1605: nửa 50, L=30, W=20 -> S=600 -> *5 = 3000kg = 30 tạ!
        (120, 10, 4),   # 1606: nửa 60, L=35, W=25 -> fix: (160, 40, 5) -> L=60, W=20 -> S=1200 -> *5 = 6000kg = 60 tạ!
        (200, 20, 5),   # 1607: nửa 100, L=60, W=40 -> S=2400 -> *5 = 12000kg = 120 tạ!
    ]
    b4_fixed[1] = (140, 10, 4)
    b4_fixed[3] = (180, 10, 4)
    b4_fixed[5] = (160, 40, 5)
    crops = ["rau", "khoai tây", "cải bắp", "ngô", "rau", "khoai lang", "cà rốt"]
    for i, spc in enumerate(specs):
        spc["b4"] = b4_fixed[i]
        spc["b4_crop"] = crops[i]
    return specs


def verify_specs(specs):
    for s in specs:
        # B1 exact division
        for a, op, b in s["b1"]:
            if op == "/":
                assert a % b == 0, f"{s['code']} B1 div fail: {a}/{b}"
        # B2 exact natural solutions
        for kind, *vals in s["b2"]:
            if kind == "+":
                assert vals[1] > vals[0]
            elif kind == "sub_r":
                assert vals[0] > vals[1]
            elif kind == "*":
                assert vals[1] % vals[0] == 0, f"{s['code']} B2 mul fail: {vals}"
            elif kind == "2step":
                m, add, rhs = vals
                assert (rhs - add) % m == 0 and rhs > add
        # B4 exact integer tạ
        P, D, rate = s["b4"]
        half = P // 2
        assert (half + D) % 2 == 0
        L, W = (half + D) // 2, (half - D) // 2
        assert (L * W * rate) % 100 == 0, f"{s['code']} B4 not divisible by 100: {L}*{W}*{rate}"
    print("ALL 7 CODES LOP4 TUAN 16 MATH CHECKS PASSED 100%!")


def build_tex_and_md(specs):
    tex_parts = [PREAMBLE]
    md_parts = [
        "# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — TOÁN 4 - TUẦN 16 (7 MÃ ĐỀ: 1601 – 1607)\n\n",
        "## I. BẢNG ĐÁP ÁN TRẮC NGHIỆM (3,0 ĐIỂM — 0,25Đ/CÂU)\n\n",
        "| Mã đề | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |\n",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n",
    ]
    md_details = ["\n## II. ĐÁP ÁN CHI TIẾT PHẦN TỰ LUẬN (7,0 ĐIỂM)\n\n"]

    for idx, s in enumerate(specs):
        code = s["code"]
        if idx > 0:
            tex_parts.append("\\newpage\n")

        # Rotate answer letters cleanly across codes so no pattern repeats!
        c4 = s["tn_q4_c"]
        t6, k6 = s["tn_q6"]
        m7, d7 = s["tn_q7"]
        yr8, tk8 = s["tn_q8"]
        a9, b9, c9 = s["tn_q9"]
        v9 = a9 + b9 - c9
        n10, r10 = s["tn_q10"]
        S11, H11 = s["tn_q11"]
        big11 = (S11 + H11) // 2
        P12, D12 = s["tn_q12"]
        w12 = (P12 // 2 - D12) // 2

        # 12 MCQs with verified correct option + proper 2-row macro for long options
        tk_opts = ["Thế kỉ IX", "Thế kỉ X", "Thế kỉ XI", "Thế kỉ XII"]
        if tk8 == "XX":
            tk_opts = ["Thế kỉ XVIII", "Thế kỉ XIX", "Thế kỉ XX", "Thế kỉ XXI"]
        elif tk8 == "XIII":
            tk_opts = ["Thế kỉ XI", "Thế kỉ XII", "Thế kỉ XIII", "Thế kỉ XIV"]
        elif tk8 == "XV":
            tk_opts = ["Thế kỉ XIII", "Thế kỉ XIV", "Thế kỉ XV", "Thế kỉ XVI"]
        elif tk8 == "XVIII":
            tk_opts = ["Thế kỉ XVI", "Thế kỉ XVII", "Thế kỉ XVIII", "Thế kỉ XIX"]
        elif tk8 == "XXI":
            tk_opts = ["Thế kỉ XVIII", "Thế kỉ XIX", "Thế kỉ XX", "Thế kỉ XXI"]
        ans8_letter = ["A", "B", "C", "D"][tk_opts.index(f"Thế kỉ {tk8}")]

        # Round to 100,000 options
        opts10 = [r10 - 100000, r10, r10 + 100000, r10 - 50000] if r10 > 500000 else [400000, 500000, 470000, 480000]
        if idx % 2 == 0:
            opts10 = [r10, r10 + 100000, r10 - 50000, r10 - 100000]
            ans10_letter = "A"
        else:
            opts10 = [r10 - 100000, r10, r10 - 50000, r10 + 100000]
            ans10_letter = "B"

        # Rotate Q1..Q5 answers nicely per idx
        q1_bank = [
            ("A", ["Hai cặp cạnh đối diện song song và bằng nhau", "Bốn cạnh bằng nhau", "Bốn góc vuông", "Chỉ có một cặp cạnh song song"]),
            ("B", ["Bốn góc vuông", "Hai cặp cạnh đối diện song song và bằng nhau", "Bốn cạnh bằng nhau", "Chỉ có một cặp cạnh song song"]),
            ("C", ["Bốn cạnh bằng nhau", "Chỉ có một cặp cạnh song song", "Hai cặp cạnh đối diện song song và bằng nhau", "Bốn góc vuông"]),
            ("D", ["Chỉ có một cặp cạnh song song", "Bốn góc vuông", "Bốn cạnh bằng nhau", "Hai cặp cạnh đối diện song song và bằng nhau"]),
        ]
        q1_ans, q1_opts = q1_bank[idx % 4]

        q2_bank = [
            ("B", ["Có 4 góc vuông", "Có 4 cạnh bằng nhau và 2 cặp cạnh đối song song", "Hai đường chéo luôn bằng nhau", "Không có cặp cạnh song song"]),
            ("A", ["Có 4 cạnh bằng nhau và 2 cặp cạnh đối song song", "Có 4 góc vuông", "Hai đường chéo luôn bằng nhau", "Không có cặp cạnh song song"]),
            ("C", ["Có 4 góc vuông", "Không có cặp cạnh song song", "Có 4 cạnh bằng nhau và 2 cặp cạnh đối song song", "Hai đường chéo luôn bằng nhau"]),
            ("D", ["Hai đường chéo luôn bằng nhau", "Có 4 góc vuông", "Không có cặp cạnh song song", "Có 4 cạnh bằng nhau và 2 cặp cạnh đối song song"]),
        ]
        q2_ans, q2_opts = q2_bank[idx % 4]

        q3_bank = [
            ("C", ["Song song với nhau", "Luôn bằng nhau", "Vuông góc tại trung điểm mỗi đường", "Trùng khít lên nhau"]),
            ("D", ["Song song với nhau", "Luôn bằng nhau", "Trùng khít lên nhau", "Vuông góc tại trung điểm mỗi đường"]),
            ("A", ["Vuông góc tại trung điểm mỗi đường", "Song song với nhau", "Luôn bằng nhau", "Trùng khít lên nhau"]),
            ("B", ["Song song với nhau", "Vuông góc tại trung điểm mỗi đường", "Luôn bằng nhau", "Trùng khít lên nhau"]),
        ]
        q3_ans, q3_opts = q3_bank[idx % 4]

        q5_bank = [
            ("A", ["Hình thoi", "Hình chữ nhật", "Hình thang", "Hình tam giác"]),
            ("B", ["Hình chữ nhật", "Hình thoi", "Hình thang", "Hình tam giác"]),
            ("C", ["Hình thang", "Hình chữ nhật", "Hình thoi", "Hình tam giác"]),
            ("D", ["Hình tam giác", "Hình chữ nhật", "Hình thang", "Hình thoi"]),
        ]
        q5_ans, q5_opts = q5_bank[idx % 4]

        ans_list = [q1_ans, q2_ans, q3_ans, "C", q5_ans, "B", "A", ans8_letter, "B", ans10_letter, "B", "A"]
        md_parts.append(f"| **{code}** | " + " | ".join(ans_list) + " |\n")

        # Format B1 expressions
        b1_tex = []
        b1_ans = []
        for i, (a, op, b) in enumerate(s["b1"]):
            sym = {"+": "+", "-": "-", "*": r"\times", "/": ":"}[op]
            val = a + b if op == "+" else (a - b if op == "-" else (a * b if op == "*" else a // b))
            b1_tex.append(f"${fmt(a)} {sym} {fmt(b)}$")
            b1_ans.append(f"{chr(97+i)}) {fmt(val)}")

        # Format B2 expressions
        b2_tex = []
        b2_ans = []
        for i, item in enumerate(s["b2"]):
            kind = item[0]
            if kind == "+":
                _, k, r = item
                b2_tex.append(f"$x + {fmt(k)} = {fmt(r)}$")
                b2_ans.append(f"{chr(97+i)}) $x = {fmt(r - k)}$")
            elif kind == "-":
                _, k, r = item
                b2_tex.append(f"$x - {fmt(k)} = {fmt(r)}$")
                b2_ans.append(f"{chr(97+i)}) $x = {fmt(r + k)}$")
            elif kind == "sub_r":
                _, a, r = item
                b2_tex.append(f"${fmt(a)} - x = {fmt(r)}$")
                b2_ans.append(f"{chr(97+i)}) $x = {fmt(a - r)}$")
            elif kind == "/":
                _, k, r = item
                b2_tex.append(f"$x : {k} = {fmt(r)}$")
                b2_ans.append(f"{chr(97+i)}) $x = {fmt(r * k)}$")
            elif kind == "*":
                _, k, r = item
                b2_tex.append(f"$x \\times {k} = {fmt(r)}$")
                b2_ans.append(f"{chr(97+i)}) $x = {fmt(r // k)}$")
            elif kind == "2step":
                _, m, add, rhs = item
                b2_tex.append(f"$x \\times {m} + {fmt(add)} = {fmt(rhs)}$")
                b2_ans.append(f"{chr(97+i)}) $x = {fmt((rhs - add) // m)}$")

        # Format B3 rows (12 items, 3 cols x 4 rows)
        b3_rows = []
        b3_ans = []
        for r_i in range(4):
            cells = []
            for c_i in range(3):
                k_i = r_i * 3 + c_i
                lhs, unit, val = s["b3"][k_i]
                cells.append(f"\\textbf{{{k_i+1})}} ${lhs} = \\dotfill\\,{unit}$")
                b3_ans.append(f"{k_i+1}) {val}")
            end_str = r" \\[1.6mm]" if r_i < 3 else r" \\"
            b3_rows.append("    " + " & ".join(cells) + end_str)
        b3_body = "\n".join(b3_rows)

        # B4 calculation
        P4, D4, rate4 = s["b4"]
        half4 = P4 // 2
        L4, W4 = (half4 + D4) // 2, (half4 - D4) // 2
        S4 = L4 * W4
        kg4 = S4 * rate4
        ta4 = kg4 // 100
        crop4 = s["b4_crop"]

        tex_parts.append(rf'''% =============================================================================
% ========================= MÃ ĐỀ: {code} ========================================
% =============================================================================

% -------------------- TRANG 1: MẶT TRƯỚC --------------------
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

\noindent\textbf{{\large PHẦN I. TRẮC NGHIỆM KHÁCH QUAN (3,0 điểm)}}

\cauTNhaiDong{{1}}{{Hình bình hành là hình có:}}{{{q1_opts[0]}}}{{{q1_opts[1]}}}{{{q1_opts[2]}}}{{{q1_opts[3]}}}
\cauTNhaiDong{{2}}{{Hình thoi có đặc điểm nào sau đây?}}{{{q2_opts[0]}}}{{{q2_opts[1]}}}{{{q2_opts[2]}}}{{{q2_opts[3]}}}
\cauTNhaiDong{{3}}{{Hai đường chéo của hình thoi có tính chất gì?}}{{{q3_opts[0]}}}{{{q3_opts[1]}}}{{{q3_opts[2]}}}{{{q3_opts[3]}}}
\cauTN{{4}}{{Một hình thoi có độ dài cạnh là ${c4}\,\text{{cm}}$. Chu vi hình thoi đó là:}}{{{2*c4}\,\text{{cm}}}}{{{3*c4}\,\text{{cm}}}}{{{4*c4}\,\text{{cm}}}}{{{c4*c4}\,\text{{cm}}^2}}
\cauTN{{5}}{{Hình nào dưới đây là hình bình hành có $4$ cạnh bằng nhau?}}{{{q5_opts[0]}}}{{{q5_opts[1]}}}{{{q5_opts[2]}}}{{{q5_opts[3]}}}
\cauTN{{6}}{{Số thích hợp điền vào chỗ chấm ${t6}\,\text{{tấn}}\,{k6}\,\text{{kg}} = \dots\,\text{{kg}}$ là:}}{{{t6*100+k6}}}{{{fmt(t6*1000+k6)}}}{{{fmt(t6*10000+k6)}}}{{{fmt(t6*1000+k6*10)}}}
\cauTN{{7}}{{Số thích hợp điền vào chỗ chấm ${m7}\,\text{{m}}^2\,{d7}\,\text{{dm}}^2 = \dots\,\text{{dm}}^2$ là:}}{{{m7*100+d7}}}{{{fmt(m7*1000+d7)}}}{{{fmt(m7*1000+d7*10)}}}{{{m7+d7}}}
\cauTN{{8}}{{Năm ${yr8}$ thuộc thế kỉ nào?}}{{{tk_opts[0]}}}{{{tk_opts[1]}}}{{{tk_opts[2]}}}{{{tk_opts[3]}}}
\cauTN{{9}}{{Giá trị biểu thức $a + b - c$ với $a = {fmt(a9)}, b = {fmt(b9)}, c = {fmt(c9)}$ là:}}{{{fmt(v9-10000)}}}{{{fmt(v9)}}}{{{fmt(v9+10000)}}}{{{fmt(v9+20000)}}}
\cauTN{{10}}{{Làm tròn số ${fmt(n10)}$ đến hàng trăm nghìn ta được số:}}{{{fmt(opts10[0])}}}{{{fmt(opts10[1])}}}{{{fmt(opts10[2])}}}{{{fmt(opts10[3])}}}
\cauTN{{11}}{{Tổng của hai số là ${S11}$, hiệu của hai số là ${H11}$. Số lớn là:}}{{{big11-10}}}{{{big11}}}{{{big11+10}}}{{{big11+20}}}
\cauTN{{12}}{{Một mảnh đất hình chữ nhật có chu vi ${P12}\,\text{{m}}$, dài hơn rộng ${D12}\,\text{{m}}$. Chiều rộng là:}}{{{w12}\,\text{{m}}}}{{{w12+D12}\,\text{{m}}}}{{{w12+5}\,\text{{m}}}}{{{w12+10}\,\text{{m}}}}

\vspace{{0.4mm}}
\noindent\textbf{{\large PHẦN II. TỰ LUẬN (7,0 điểm)}}

\noindent\textbf{{Bài 1 (2,0 điểm). Đặt tính rồi tính:}}
\vspace{{0.4mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|X|X|}}
\hline
\oDatTinh[5]{{a)}}{{{b1_tex[0]}}} &
\oDatTinh[5]{{b)}}{{{b1_tex[1]}}} &
\oDatTinh[5]{{c)}}{{{b1_tex[2]}}} &
\oDatTinh[5]{{d)}}{{{b1_tex[3]}}} \tabularnewline
\hline
\oDatTinh[5]{{e)}}{{{b1_tex[4]}}} &
\oDatTinh[5]{{f)}}{{{b1_tex[5]}}} &
\oDatTinh[5]{{g)}}{{{b1_tex[6]}}} &
\oDatTinh[5]{{h)}}{{{b1_tex[7]}}} \tabularnewline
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

\vspace{{0.8mm}}

% BÀI 2: TÌM X (6 Ý - CHIA 3 CỘT)
\noindent\textbf{{Bài 2 (1,5 điểm). Tìm $x$:}}\par\vspace{{0.5mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|X|}}
\hline
\oDatTinh[4]{{a)}}{{{b2_tex[0]}}} & \oDatTinh[4]{{b)}}{{{b2_tex[1]}}} & \oDatTinh[4]{{c)}}{{{b2_tex[2]}}} \tabularnewline
\hline
\oDatTinh[5]{{d)}}{{{b2_tex[3]}}} & \oDatTinh[5]{{e)}}{{{b2_tex[4]}}} & \oDatTinh[5]{{f)}}{{{b2_tex[5]}}} \tabularnewline
\hline
\end{{tabularx}}

\vspace{{0.8mm}}

% BÀI 3: ĐỔI ĐƠN VỊ ĐO (12 Ý - CHIA 3 CỘT)
\khungBaiTap{{%
  \textbf{{Bài 3 (1,0 điểm). Viết số thích hợp vào chỗ chấm (Đổi đơn vị đo):}}\par\vspace{{0.8mm}}
  \noindent
  \begin{{tabularx}}{{\linewidth}}{{@{{}}X@{{\hspace{{4mm}}}}X@{{\hspace{{4mm}}}}X@{{}}}}
{b3_body}
  \end{{tabularx}}
}}

\vspace{{0.8mm}}

% BÀI 4: BÀI TOÁN GIẢI (10 DÒNG KẺ - CHUẨN LỚP 4)
\khungBaiTap{{%
  \textbf{{Bài 4 (1,5 điểm).}} Một mảnh vườn hình chữ nhật có chu vi ${P4}\,\text{{m}}$, chiều dài hơn chiều rộng ${D4}\,\text{{m}}$. Trên mảnh vườn đó người ta trồng {crop4}, trung bình cứ $1\,\text{{m}}^2$ thu hoạch được ${rate4}\,\text{{kg}}$ {crop4}. Hỏi cả mảnh vườn thu hoạch được bao nhiêu tạ {crop4}?
  \par\vspace{{0.3mm}}%
  \noindent\textit{{Bài giải:}}
  \dongke{{10}}
}}

\vspace{{0.8mm}}

% BÀI 5: HÌNH HỌC TƯ DUY (CÓ HÌNH VẼ TIKZ)
\khungBaiTap{{%
  \noindent
  \begin{{minipage}}[t]{{0.58\linewidth}}
    \vspace{{0pt}}
    \textbf{{Bài 5 (1,0 điểm).}} {s["b5_text"]}
    \par\vspace{{0.4mm}}%
    \noindent\textit{{Bài làm:}}
    \dongke{{6}}
  \end{{minipage}}\hfill
  \begin{{minipage}}[t]{{0.40\linewidth}}
    \vspace{{2mm}}\centering
    {s["b5_fig"]}
  \end{{minipage}}
}}
''')

        md_details.append(f"### MÃ ĐỀ {code}\n")
        md_details.append("- **Bài 1 (2,0đ — 0,25đ/ý):** " + "; ".join(b1_ans) + ".\n")
        md_details.append("- **Bài 2 (1,5đ — 0,25đ/ý):** " + "; ".join(b2_ans) + ".\n")
        md_details.append("- **Bài 3 (1,0đ):** " + "; ".join(b3_ans) + ".\n")
        md_details.append(f"- **Bài 4 (1,5đ):** Nửa chu vi: ${P4} : 2 = {half4}\\,\\text{{m}}$ (0,25đ). Chiều dài: $({half4} + {D4}) : 2 = {L4}\\,\\text{{m}}$; chiều rộng: ${L4} - {D4} = {W4}\\,\\text{{m}}$ (0,5đ). Diện tích: ${L4} \\times {W4} = {S4}\\,\\text{{m}}^2$ (0,25đ). Sản lượng: ${S4} \\times {rate4} = {fmt(kg4)}\\,\\text{{kg}} = {ta4}\\,\\text{{tạ}}$ {crop4} (0,5đ).\n")
        md_details.append(f"- **Bài 5 (1,0đ):** {s['b5_ans']}\n\n")

    tex_parts.append("\n\\end{document}\n")
    return "".join(tex_parts), "".join(md_parts) + "".join(md_details)


if __name__ == "__main__":
    specs = make_code_data()
    verify_specs(specs)
    tex, md = build_tex_and_md(specs)
    tex_path = os.path.join(BASE_DIR, "Phieu_Bai_Tap_Tuan_16_Toan4.tex")
    pdf_path = os.path.join(BASE_DIR, "Phieu_Bai_Tap_Tuan_16_Toan4.pdf")
    md_path = os.path.join(BASE_DIR, "DAP_AN_VA_THANG_DIEM.md")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_16_Toan4.tex"],
            cwd=BASE_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    for ext in (".aux", ".log", ".thm"):
        p = tex_path[:-4] + ext
        if os.path.exists(p):
            os.remove(p)
    doc = pymupdf.open(pdf_path)
    n = len(doc)
    print(f"LOP4 TUAN 16 PDF => {n} pages (expected 14 = 7 codes x 2 pages)")
    assert n == 14, f"Expected 14 pages, got {n}!"
    brain = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"
    for i in (0, 1, 3, 5, 7, 9, 11, 13):
        doc[i].get_pixmap(dpi=130).save(os.path.join(brain, f"t16_lop4_p{i+1}.png"))
    doc.close()
    print("RENDERED PREVIEW PAGES OK!")
