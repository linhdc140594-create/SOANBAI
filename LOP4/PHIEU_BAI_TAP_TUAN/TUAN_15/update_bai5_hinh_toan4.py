# -*- coding: utf-8 -*-
import os
import re
import subprocess
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
TEX_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4.tex")
PDF_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4.pdf")
MD_PATH = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM.md")

TIKZ_FIGURES = r'''
% ==================== 7 HÌNH VẼ TIKZ BÀI 5 (HÌNH HỌC TƯ DUY TOÁN 4) ====================

% Mã 1501: Mảnh vườn HCN 20m x 12m có 2 lối đi chữ thập (ngang 2m, dọc 3m)
\newcommand{\hinhTuDuyMot}{%
\begin{tikzpicture}[scale=0.86, every node/.style={font=\footnotesize}]
  % 20m -> 4.6cm, 12m -> 2.76cm; dọc 3m -> 0.69cm, ngang 2m -> 0.46cm
  \fill[gray!28] (0,0) rectangle (4.6,2.76);
  \fill[white] (1.61,0) rectangle (2.30,2.76);
  \fill[white] (0,1.15) rectangle (4.6,1.61);
  \draw[line width=0.8pt] (0,0) rectangle (4.6,2.76);
  \draw[line width=0.55pt] (1.61,0) -- (1.61,1.15) (1.61,1.61) -- (1.61,2.76);
  \draw[line width=0.55pt] (2.30,0) -- (2.30,1.15) (2.30,1.61) -- (2.30,2.76);
  \draw[line width=0.55pt] (0,1.15) -- (1.61,1.15) (2.30,1.15) -- (4.6,1.15);
  \draw[line width=0.55pt] (0,1.61) -- (1.61,1.61) (2.30,1.61) -- (4.6,1.61);
  % Kích thước
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (0,3.12) -- (4.6,3.12) node[midway, above] {$20\,\text{m}$};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (4.95,0) -- (4.95,2.76) node[midway, right] {$12\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.61,-0.28) -- (2.30,-0.28) node[midway, below] {$3\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,1.15) -- (-0.28,1.61) node[midway, left] {$2\,\text{m}$};
\end{tikzpicture}%
}

% Mã 1502: Hình bậc thang 3 bậc bằng nhau (ngang 4cm, cao 2cm)
\newcommand{\hinhTuDuyHai}{%
\begin{tikzpicture}[scale=0.92, every node/.style={font=\footnotesize}]
  % 12cm -> 4.2cm (mỗi bậc ngang 1.4cm), 6cm -> 2.4cm (mỗi bậc cao 0.8cm)
  \fill[gray!28] (0,0) -- (4.2,0) -- (4.2,0.8) -- (2.8,0.8) -- (2.8,1.6) -- (1.4,1.6) -- (1.4,2.4) -- (0,2.4) -- cycle;
  \draw[dashed, black!55, line width=0.55pt] (1.4,2.4) -- (4.2,2.4) -- (4.2,0.8);
  \draw[line width=0.8pt] (0,0) -- (4.2,0) -- (4.2,0.8) -- (2.8,0.8) -- (2.8,1.6) -- (1.4,1.6) -- (1.4,2.4) -- (0,2.4) -- cycle;
  % Ký hiệu góc vuông
  \draw[thin] (0,0.18) -- (0.18,0.18) -- (0.18,0);
  \draw[thin] (4.02,0) -- (4.02,0.18) -- (4.2,0.18);
  \draw[thin] (2.8,0.98) -- (2.98,0.98) -- (2.98,0.8);
  \draw[thin] (1.4,1.78) -- (1.58,1.78) -- (1.58,1.6);
  % Kích thước mẫu trên 1 bậc (các bậc bằng nhau)
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,2.72) -- (1.4,2.72) node[midway, above] {$4\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.52,0) -- (4.52,0.8) node[midway, right] {$2\,\text{cm}$};
\end{tikzpicture}%
}

% Mã 1503: HCN ABCD ghép từ 5 HCN nhỏ giống nhau (2 ngang trái, 3 đứng phải)
\newcommand{\hinhTuDuyBa}{%
\begin{tikzpicture}[scale=0.92, every node/.style={font=\footnotesize}]
  % 20 -> 5.0cm, 8 -> 2.0cm (ô nhỏ 2.0 x 1.0)
  \fill[gray!18] (0,0) rectangle (2.0,1.0);
  \fill[gray!34] (0,1.0) rectangle (2.0,2.0);
  \fill[gray!18] (2.0,0) rectangle (3.0,2.0);
  \fill[gray!34] (3.0,0) rectangle (4.0,2.0);
  \fill[gray!18] (4.0,0) rectangle (5.0,2.0);
  \draw[line width=0.8pt] (0,0) rectangle (5.0,2.0);
  \draw[line width=0.65pt] (0,1.0) -- (2.0,1.0);
  \draw[line width=0.65pt] (2.0,0) -- (2.0,2.0) (3.0,0) -- (3.0,2.0) (4.0,0) -- (4.0,2.0);
  \node[above left] at (0,2.0) {$A$};
  \node[above right] at (5.0,2.0) {$B$};
  \node[below right] at (5.0,0) {$C$};
  \node[below left] at (0,0) {$D$};
  \node[below=4pt, font=\scriptsize\itshape] at (2.5,0) {Chu vi $ABCD = 56\,\text{cm}$};
\end{tikzpicture}%
}

% Mã 1504: Mở rộng hình vuông mỗi cạnh thêm 3cm, phần tăng thêm 51cm^2
\newcommand{\hinhTuDuyBon}{%
\begin{tikzpicture}[scale=0.92, every node/.style={font=\footnotesize}]
  % Hình vuông ban đầu 2.1 x 2.1, mở rộng thêm 0.9 -> 3.0 x 3.0
  \fill[gray!28] (0,0) rectangle (3.0,3.0);
  \fill[white] (0,0) rectangle (2.1,2.1);
  \draw[line width=0.8pt] (0,0) rectangle (3.0,3.0);
  \draw[line width=0.7pt] (0,2.1) -- (2.1,2.1) -- (2.1,0);
  \draw[dashed, black!70, line width=0.55pt] (2.1,2.1) -- (3.0,2.1) (2.1,2.1) -- (2.1,3.0);
  % Ký hiệu cạnh "?"
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.28) -- (2.1,-0.28) node[midway, below] {$?$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (2.1,-0.28) -- (3.0,-0.28) node[midway, below] {$3\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.32,2.1) -- (3.32,3.0) node[midway, right] {$3\,\text{cm}$};
  \node[font=\scriptsize] at (1.05,1.05) {Hình vuông};
  \node[font=\scriptsize] at (1.05,0.72) {ban đầu};
  \node[above=3pt, font=\scriptsize\itshape] at (1.5,3.0) {Phần tô đậm: $51\,\text{cm}^2$};
\end{tikzpicture}%
}

% Mã 1505: Mảnh đất HCN 30m x 20m có lối đi rộng đều 2m chạy sát mép trong
\newcommand{\hinhTuDuyNam}{%
\begin{tikzpicture}[scale=0.88, every node/.style={font=\footnotesize}]
  % 30m -> 4.8cm, 20m -> 3.2cm, lối đi 2m -> 0.42cm (hơi phóng nhẹ cho rõ chữ)
  \fill[gray!28] (0,0) rectangle (4.8,3.2);
  \fill[white] (0.45,0.45) rectangle (4.35,2.75);
  \draw[line width=0.8pt] (0,0) rectangle (4.8,3.2);
  \draw[line width=0.65pt] (0.45,0.45) rectangle (4.35,2.75);
  % Kích thước ngoài
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (0,3.52) -- (4.8,3.52) node[midway, above] {$30\,\text{m}$};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (5.12,0) -- (5.12,3.2) node[midway, right] {$20\,\text{m}$};
  % Bề rộng lối đi 2m
  \draw[{Latex[length=1.0mm]}-{Latex[length=1.0mm]}, thin] (0,1.6) -- (0.45,1.6);
  \node[left=1pt, font=\scriptsize] at (0,1.6) {$2\,\text{m}$};
  \draw[{Latex[length=1.0mm]}-{Latex[length=1.0mm]}, thin] (2.4,0) -- (2.4,0.45);
  \node[below=1pt, font=\scriptsize] at (2.4,0) {$2\,\text{m}$};
  \node[font=\scriptsize] at (2.4,1.6) {Phần đất trong};
\end{tikzpicture}%
}

% Mã 1506: Hình chữ U từ HCN 16cm x 10cm khoét lõm giữa cạnh trên (rộng 6cm, sâu 4cm)
\newcommand{\hinhTuDuySau}{%
\begin{tikzpicture}[scale=0.88, every node/.style={font=\footnotesize}]
  % 16cm -> 4.8cm, 10cm -> 3.0cm, lõm rộng 6cm -> 1.8cm (từ 1.5 đến 3.3), sâu 4cm -> 1.2cm (từ 3.0 xuống 1.8)
  \fill[gray!28] (0,0) -- (4.8,0) -- (4.8,3.0) -- (3.3,3.0) -- (3.3,1.8) -- (1.5,1.8) -- (1.5,3.0) -- (0,3.0) -- cycle;
  \draw[dashed, black!60, line width=0.55pt] (1.5,3.0) -- (3.3,3.0);
  \draw[line width=0.8pt] (0,0) -- (4.8,0) -- (4.8,3.0) -- (3.3,3.0) -- (3.3,1.8) -- (1.5,1.8) -- (1.5,3.0) -- (0,3.0) -- cycle;
  % Góc vuông
  \draw[thin] (0,0.2) -- (0.2,0.2) -- (0.2,0);
  \draw[thin] (4.6,0) -- (4.6,0.2) -- (4.8,0.2);
  % Kích thước
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (0,-0.32) -- (4.8,-0.32) node[midway, below] {$16\,\text{cm}$};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, thin] (5.12,0) -- (5.12,3.0) node[midway, right] {$10\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.5,3.30) -- (3.3,3.30) node[midway, above] {$6\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (2.4,1.8) -- (2.4,3.0) node[midway, right=1pt, font=\scriptsize] {$4\,\text{cm}$};
\end{tikzpicture}%
}

% Mã 1507: Hai hình vuông cạnh 9cm và 7cm chồng nhau, phần chung là HV cạnh 3cm
\newcommand{\hinhTuDuyBay}{%
\begin{tikzpicture}[scale=0.88, every node/.style={font=\footnotesize}]
  % 9cm -> 2.7cm ([0,2.7]x[0,2.7]), 7cm -> 2.1cm ([1.8,3.9]x[1.8,3.9]), chung 3cm -> 0.9cm ([1.8,2.7]x[1.8,2.7])
  \fill[gray!22] (0,0) rectangle (2.7,2.7);
  \fill[gray!22] (1.8,1.8) rectangle (3.9,3.9);
  \fill[gray!50] (1.8,1.8) rectangle (2.7,2.7);
  \draw[line width=0.8pt] (0,0) rectangle (2.7,2.7);
  \draw[line width=0.8pt] (1.8,1.8) rectangle (3.9,3.9);
  % Kích thước
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (0,-0.30) -- (2.7,-0.30) node[midway, below] {$9\,\text{cm}$};
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (-0.30,0) -- (-0.30,2.7) node[midway, left] {$9\,\text{cm}$};
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (1.8,4.20) -- (3.9,4.20) node[midway, above] {$7\,\text{cm}$};
  \draw[{Latex[length=1.3mm]}-{Latex[length=1.3mm]}, thin] (4.20,1.8) -- (4.20,3.9) node[midway, right] {$7\,\text{cm}$};
  \node[font=\scriptsize\bfseries] at (2.25,2.25) {$3\times 3$};
\end{tikzpicture}%
}
'''

BAI5_DATA = {
    "1501": {
        "stem": r"Một mảnh vườn hình chữ nhật dài $20\,\text{m}$, rộng $12\,\text{m}$. Người ta làm hai lối đi hình chữ nhật cắt nhau vuông góc: lối đi ngang rộng $2\,\text{m}$ (song song chiều dài), lối đi dọc rộng $3\,\text{m}$ (song song chiều rộng). Tính diện tích phần trồng hoa (phần tô đậm).",
        "macro": r"\hinhTuDuyMot",
        "vspace_fig": "3mm",
        "dk4": 10,
        "dk5": 6,
        "md": """**Bài 5 (1,0 điểm): Hình học tư duy (Lối đi chữ thập -- Dồn lối đi)**
- *Đề bài:* Một mảnh vườn hình chữ nhật dài $20\\,\\text{m}$, rộng $12\\,\\text{m}$. Người ta làm hai lối đi hình chữ nhật cắt nhau vuông góc: lối đi ngang rộng $2\\,\\text{m}$, lối đi dọc rộng $3\\,\\text{m}$. Tính diện tích phần trồng hoa (phần tô đậm).
- *Lời giải chi tiết:*
  - Khi dồn hai lối đi về sát hai cạnh mép vườn, $4$ mảnh trồng hoa ghép khít lại thành một hình chữ nhật mới. *(0,25đ)*
  - Chiều dài phần trồng hoa là: $20 - 3 = 17\\text{ (m)}$. *(0,25đ)*
  - Chiều rộng phần trồng hoa là: $12 - 2 = 10\\text{ (m)}$. *(0,25đ)*
  - Diện tích phần trồng hoa là: $17 \\times 10 = \\mathbf{170\\text{ (m}^2\\text{)}}$. *(0,25đ)*
  - *(Cách 2 -- Bù trừ: $20 \\times 12 - (20 \\times 2 + 12 \\times 3 - 3 \\times 2) = 240 - 70 = 170\\text{ m}^2$.)*"""
    },
    "1502": {
        "stem": r"Hình bên là hình bậc thang gồm $3$ bậc bằng nhau. Mỗi bậc có chiều ngang $4\,\text{cm}$ và chiều cao $2\,\text{cm}$ (các góc đều vuông). Tính chu vi và diện tích hình bậc thang đó.",
        "macro": r"\hinhTuDuyHai",
        "vspace_fig": "4mm",
        "dk4": 10,
        "dk5": 7,
        "md": """**Bài 5 (1,0 điểm): Hình học tư duy (Hình bậc thang -- Mẹo đẩy cạnh)**
- *Đề bài:* Hình bậc thang gồm $3$ bậc bằng nhau, mỗi bậc ngang $4\\,\\text{cm}$, cao $2\\,\\text{cm}$ (các góc đều vuông). Tính chu vi và diện tích hình bậc thang đó.
- *Lời giải chi tiết:*
  - Đẩy các đoạn nằm ngang lên cạnh trên và các đoạn thẳng đứng sang cạnh phải, chu vi hình bậc thang bằng chu vi hình chữ nhật bao ngoài. *(0,25đ)*
  - Chiều dài bao ngoài: $4 \\times 3 = 12\\text{ (cm)}$; chiều cao bao ngoài: $2 \\times 3 = 6\\text{ (cm)}$. Chu vi hình bậc thang là: $(12 + 6) \\times 2 = \\mathbf{36\\text{ (cm)}}$. *(0,25đ)*
  - Chia hình thành $3$ hình chữ nhật nằm ngang cao $2\\,\\text{cm}$, chiều dài lần lượt là $12\\,\\text{cm}, 8\\,\\text{cm}, 4\\,\\text{cm}$. *(0,25đ)*
  - Diện tích hình bậc thang là: $(12 + 8 + 4) \\times 2 = \\mathbf{48\\text{ (cm}^2\\text{)}}$. *(0,25đ)*"""
    },
    "1503": {
        "stem": r"Hình chữ nhật $ABCD$ được ghép khít bởi $5$ hình chữ nhật nhỏ giống hệt nhau như hình bên. Biết chu vi hình chữ nhật $ABCD$ là $56\,\text{cm}$. Tính diện tích hình chữ nhật $ABCD$.",
        "macro": r"\hinhTuDuyBa",
        "vspace_fig": "5mm",
        "dk4": 9,
        "dk5": 7,
        "md": """**Bài 5 (1,0 điểm): Hình học tư duy (Ghép 5 hình chữ nhật nhỏ bằng nhau)**
- *Đề bài:* Hình chữ nhật $ABCD$ được ghép khít bởi $5$ hình chữ nhật nhỏ giống hệt nhau (2 nằm ngang xếp chồng bên trái, 3 dựng đứng bên phải). Biết chu vi $ABCD$ là $56\\,\\text{cm}$. Tính diện tích $ABCD$.
- *Lời giải chi tiết:*
  - Coi chiều rộng hình nhỏ là $1$ phần. Vì $2$ hình nằm ngang xếp chồng có tổng chiều rộng bằng chiều dài hình nhỏ nên chiều dài hình nhỏ bằng $2$ phần. *(0,25đ)*
  - Suy ra chiều rộng $AD$ ứng với $2$ phần; chiều dài $AB$ ứng với $2 + 1 + 1 + 1 = 5$ phần. *(0,25đ)*
  - Nửa chu vi $ABCD$ là: $56 : 2 = 28\\text{ (cm)}$ (ứng với $5 + 2 = 7$ phần). Giá trị $1$ phần là: $28 : 7 = 4\\text{ (cm)}$. Do đó $AD = 8\\,\\text{cm}$, $AB = 20\\,\\text{cm}$. *(0,25đ)*
  - Diện tích hình chữ nhật $ABCD$ là: $20 \\times 8 = \\mathbf{160\\text{ (cm}^2\\text{)}}$. *(0,25đ)*"""
    },
    "1504": {
        "stem": r"Cho một hình vuông. Người ta kéo dài hai cạnh kề nhau, mỗi cạnh thêm $3\,\text{cm}$ để được hình vuông lớn hơn (hình bên). Biết diện tích phần tăng thêm (tô đậm) là $51\,\text{cm}^2$. Tính diện tích hình vuông ban đầu.",
        "macro": r"\hinhTuDuyBon",
        "vspace_fig": "2mm",
        "dk4": 9,
        "dk5": 7,
        "md": """**Bài 5 (1,0 điểm): Hình học tư duy (Mở rộng hình vuông)**
- *Đề bài:* Kéo dài hai cạnh kề nhau của một hình vuông, mỗi cạnh thêm $3\\,\\text{cm}$ được hình vuông mới có diện tích tăng thêm $51\\,\\text{cm}^2$. Tính diện tích hình vuông ban đầu.
- *Lời giải chi tiết:*
  - Chia phần tô đậm thành $2$ hình chữ nhật bằng nhau (rộng $3\\,\\text{cm}$, dài bằng cạnh hình vuông cũ) và $1$ hình vuông nhỏ góc cạnh $3\\,\\text{cm}$. *(0,25đ)*
  - Diện tích hình vuông nhỏ ở góc là: $3 \\times 3 = 9\\text{ (cm}^2\\text{)}$. *(0,25đ)*
  - Diện tích mỗi hình chữ nhật tăng thêm là: $(51 - 9) : 2 = 21\\text{ (cm}^2\\text{)}$. Cạnh hình vuông ban đầu là: $21 : 3 = 7\\text{ (cm)}$. *(0,25đ)*
  - Diện tích hình vuông ban đầu là: $7 \\times 7 = \\mathbf{49\\text{ (cm}^2\\text{)}}$. *(0,25đ)*"""
    },
    "1505": {
        "stem": r"Một mảnh đất hình chữ nhật dài $30\,\text{m}$, rộng $20\,\text{m}$. Người ta làm một lối đi rộng đều $2\,\text{m}$ chạy sát mép trong, bao quanh mảnh đất (phần tô đậm) như hình bên. Tính diện tích lối đi.",
        "macro": r"\hinhTuDuyNam",
        "vspace_fig": "2mm",
        "dk4": 10,
        "dk5": 7,
        "md": """**Bài 5 (1,0 điểm): Hình học tư duy (Lối đi bao quanh -- Tránh bẫy trừ 1 lần)**
- *Đề bài:* Mảnh đất hình chữ nhật dài $30\\,\\text{m}$, rộng $20\\,\\text{m}$ có lối đi rộng đều $2\\,\\text{m}$ chạy sát mép trong bao quanh mảnh đất. Tính diện tích lối đi.
- *Lời giải chi tiết:*
  - Vì lối đi nằm ở cả hai phía đối nhau của mỗi chiều nên mỗi kích thước của phần đất trong giảm đi $2 \\times 2 = 4\\text{ (m)}$. *(0,25đ)*
  - Chiều dài phần đất trong: $30 - 4 = 26\\text{ (m)}$; chiều rộng phần đất trong: $20 - 4 = 16\\text{ (m)}$. *(0,25đ)*
  - Diện tích cả mảnh đất: $30 \\times 20 = 600\\text{ (m}^2\\text{)}$; diện tích phần đất trong: $26 \\times 16 = 416\\text{ (m}^2\\text{)}$. *(0,25đ)*
  - Diện tích lối đi là: $600 - 416 = \\mathbf{184\\text{ (m}^2\\text{)}}$. *(0,25đ)*"""
    },
    "1506": {
        "stem": r"Từ một hình chữ nhật dài $16\,\text{cm}$, rộng $10\,\text{cm}$, người ta cắt bỏ một hình chữ nhật nhỏ ở giữa cạnh dài (rộng $6\,\text{cm}$, sâu $4\,\text{cm}$) tạo thành hình chữ U tô đậm (các góc đều vuông). Tính chu vi và diện tích hình chữ U.",
        "macro": r"\hinhTuDuySau",
        "vspace_fig": "2mm",
        "dk4": 10,
        "dk5": 6,
        "md": """**Bài 5 (1,0 điểm): Hình học tư duy (Hình chữ U -- Cắt lõm giữa cạnh)**
- *Đề bài:* Hình chữ nhật dài $16\\,\\text{cm}$, rộng $10\\,\\text{cm}$ bị cắt bỏ một hình chữ nhật ở giữa cạnh dài (rộng $6\\,\\text{cm}$, sâu $4\\,\\text{cm}$) tạo thành hình chữ U. Tính chu vi và diện tích hình chữ U.
- *Lời giải chi tiết:*
  - Đẩy đáy vết lõm $6\\,\\text{cm}$ lên cạnh trên, chu vi hình chữ U bằng chu vi hình chữ nhật ban đầu cộng thêm $2$ lần chiều sâu vết lõm ($2 \\times 4\\,\\text{cm}$). *(0,25đ)*
  - Chu vi hình chữ U là: $(16 + 10) \\times 2 + 2 \\times 4 = 52 + 8 = \\mathbf{60\\text{ (cm)}}$. *(0,25đ)*
  - Diện tích hình chữ nhật ban đầu: $16 \\times 10 = 160\\text{ (cm}^2\\text{)}$; diện tích phần cắt bỏ: $6 \\times 4 = 24\\text{ (cm}^2\\text{)}$. *(0,25đ)*
  - Diện tích hình chữ U là: $160 - 24 = \\mathbf{136\\text{ (cm}^2\\text{)}}$. *(0,25đ)*"""
    },
    "1507": {
        "stem": r"Hai hình vuông cạnh $9\,\text{cm}$ và cạnh $7\,\text{cm}$ đặt chồng lên nhau một phần như hình bên. Biết phần chung (tô đậm hơn) là một hình vuông cạnh $3\,\text{cm}$. Tính diện tích toàn bộ hình tạo bởi hai hình vuông đó.",
        "macro": r"\hinhTuDuyBay",
        "vspace_fig": "0mm",
        "dk4": 10,
        "dk5": 7,
        "md": """**Bài 5 (1,0 điểm): Hình học tư duy (Hai hình vuông chồng nhau -- Bù trừ)**
- *Đề bài:* Hai hình vuông cạnh $9\\,\\text{cm}$ và $7\\,\\text{cm}$ đặt chồng lên nhau một phần; phần chung là hình vuông cạnh $3\\,\\text{cm}$. Tính diện tích toàn bộ hình tạo bởi hai hình vuông đó.
- *Lời giải chi tiết:*
  - Diện tích hình vuông lớn là: $9 \\times 9 = 81\\text{ (cm}^2\\text{)}$. *(0,25đ)*
  - Diện tích hình vuông nhỏ là: $7 \\times 7 = 49\\text{ (cm}^2\\text{)}$. *(0,25đ)*
  - Diện tích phần chung bị chồng lên nhau là: $3 \\times 3 = 9\\text{ (cm}^2\\text{)}$. *(0,25đ)*
  - Vì phần chung được tính $2$ lần nên diện tích toàn bộ hình là: $81 + 49 - 9 = \\mathbf{121\\text{ (cm}^2\\text{)}}$. *(0,25đ)*"""
    },
}

def main():
    with open(TEX_PATH, "r", encoding="utf-8") as f:
        tex = f.read()

    # 1. Add or replace TIKZ_FIGURES cleanly
    if r"\usetikzlibrary{calc,arrows.meta}" not in tex:
        tex = tex.replace(
            r"% 4 ô Mã HS chuẩn (TLTT | 14 | 05 | 2013)",
            r"\usetikzlibrary{calc,arrows.meta}" + "\n\n" + r"% 4 ô Mã HS chuẩn (TLTT | 14 | 05 | 2013)",
        )
    if r"\hinhTuDuyMot" in tex:
        tex = re.sub(
            r'% ==================== 7 HÌNH VẼ TIKZ.*?(?=\\begin\{document\})',
            lambda _: TIKZ_FIGURES.lstrip() + "\n",
            tex,
            flags=re.S,
        )
    else:
        tex = tex.replace(
            r"\begin{document}",
            TIKZ_FIGURES + "\n" + r"\begin{document}",
        )

    # 2. Replace Bài 4 dongke and Bài 5 block for each code 1501..1507
    parts = re.split(r'(% =+\s*\n% =+ MÃ ĐỀ: \d+ =+\s*\n% =+)', tex)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        hdr = parts[i]
        code = re.search(r'MÃ ĐỀ:\s*(\d+)', hdr).group(1)
        body = parts[i + 1]
        info = BAI5_DATA[code]

        # Adjust Bài 4 dongke
        body = re.sub(r'(% BÀI 4:.*?\\dongke\{)\d+(\})', rf'\g<1>{info["dk4"]}\g<2>', body, flags=re.S)

        # Replace Bài 5 block
        new_b5 = (
            f"% BÀI 5: HÌNH HỌC TƯ DUY (CÓ HÌNH VẼ)\n"
            "\\khungBaiTap{%\n"
            "  \\noindent\n"
            "  \\begin{minipage}[t]{0.58\\linewidth}\n"
            "    \\vspace{0pt}\n"
            f"    \\textbf{{Bài 5 (1,0 điểm).}} {info['stem']}\n"
            "    \\par\\vspace{0.4mm}%\n"
            "    \\noindent\\textit{Bài làm:}\n"
            f"    \\dongke{{{info['dk5']}}}\n"
            "  \\end{minipage}\\hfill\n"
            "  \\begin{minipage}[t]{0.40\\linewidth}\n"
            f"    \\vspace{{{info['vspace_fig']}}}\\centering\n"
            f"    {info['macro']}\n"
            "  \\end{minipage}\n"
            "}"
        )
        body, n_sub = re.subn(r'% BÀI 5:.*?\n\\khungBaiTap\{.*?\n\}', lambda _: new_b5, body, count=1, flags=re.S)
        assert n_sub == 1, f"Failed to replace Bai 5 in code {code}"

        out.append(hdr)
        out.append(body)

    with open(TEX_PATH, "w", encoding="utf-8") as f:
        f.write("".join(out))
    print("Updated Phieu_Bai_Tap_Tuan_15_Toan4.tex with 7 TikZ geometry problems!")

    # 3. Update DAP_AN_VA_THANG_DIEM.md Bài 5 sections
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md = f.read()
    md_parts = re.split(r'(### 📌 MÃ ĐỀ:\s*\d+)', md)
    md_out = [md_parts[0]]
    for i in range(1, len(md_parts), 2):
        sec_hdr = md_parts[i]
        code = re.search(r'(\d+)', sec_hdr).group(1)
        sec_body = md_parts[i + 1]
        sec_body, n_md = re.subn(
            r'\*\*Bài 5 \(1,0 điểm\):.*?(?=\n---|\Z)',
            lambda _: BAI5_DATA[code]["md"],
            sec_body,
            count=1,
            flags=re.S,
        )
        assert n_md == 1, f"Failed to update Bai 5 in MD for code {code}"
        md_out.append(sec_hdr)
        md_out.append(sec_body)
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write("".join(md_out))
    print("Updated DAP_AN_VA_THANG_DIEM.md!")

    # 4. Compile pdflatex (2 passes)
    for pass_no in (1, 2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_15_Toan4.tex"],
            cwd=CUR_DIR, capture_output=True, text=True, errors="replace"
        )
        if pass_no == 2 and res.returncode != 0:
            print("pdflatex ERROR:", res.stdout[-1500:])
            return

    # 5. Measure all 14 pages & render previews of Page 1 + all 7 Page 2s for visual QA
    doc = pymupdf.open(PDF_PATH)
    print(f"Total pages: {len(doc)} (Target: 14)")
    for idx, page in enumerate(doc):
        pix = page.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        gray = np.mean(img, axis=2) if pix.n >= 3 else img[:, :, 0]
        cut = pix.h - int((12.0 / 25.4) * 150)
        ys = np.where(gray[:cut, :] < 250)[0]
        m = ((pix.h - ys[-1]) / 150.0) * 25.4 if len(ys) else 0.0
        print(f"  Page {idx+1:02d}: body bottom = {m:.2f} mm (gap above ~10mm footer = {m-10.0:.2f} mm)")
        if idx == 0:
            pix.save(os.path.join(CUR_DIR, "page_1.png"))
        if idx == 1:
            pix.save(os.path.join(CUR_DIR, "page_2.png"))
        if idx % 2 == 1:
            code_num = 1501 + idx // 2
            pix.save(os.path.join(CUR_DIR, f"_qa_p2_{code_num}.png"))
    doc.close()

    for ext in (".aux", ".log"):
        p = os.path.join(CUR_DIR, f"Phieu_Bai_Tap_Tuan_15_Toan4{ext}")
        if os.path.exists(p):
            os.remove(p)

if __name__ == "__main__":
    main()
