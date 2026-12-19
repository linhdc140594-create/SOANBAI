# -*- coding: utf-8 -*-
"""
Biên soạn:
1. Phiếu Bài Tập Tuần 16 - Toán 5 (7 mã đề: 1601--1607, đúng 14 trang A4):
   - Bám sát 100% cấu trúc Đề chính thức Cuối HK1 Toán 5 Hà Nội (2026–2027).
   - ĐA DẠNG HÓA toàn bộ 3 câu hình (Câu 5, Câu 8, Bài 2) trên cả 7 mã đề với 21 hình TikZ riêng biệt!
   - Form chuẩn mới Tuần 15: Top 3 cột (Họ & Tên | Mã HS 4 ô | 160X - 1/2), Bot căn giữa (TOÁN 5 - TUẦN 16).
2. Phiếu Bài Giảng Tổng Hợp Bài 2 & Bài 4 (BAI_GIANG_BAI2_BAI4.pdf, đúng 2 trang A4 chia 2 cột, đổi số hoàn toàn).
3. Đáp án & thang điểm chi tiết (DAP_AN_VA_THANG_DIEM.md) cho cả 7 mã đề và Phiếu Bài Giảng.
"""
from decimal import Decimal as D
import os
import subprocess
import pymupdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PREAMBLE_COMMON_TIKZ = r'''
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

% ================= 7 HÌNH CÂU 5 (TRẮC NGHIỆM HÌNH HỌC) =================
% 1601: Tam giác tù ABC, đường cao AH (ngoài) và BK (trong)
\newcommand{\hinhQFiveOne}{%
\begin{tikzpicture}[scale=0.73, every node/.style={font=\footnotesize}]
  \coordinate (H) at (0,0);
  \coordinate (B) at (1.4,0);
  \coordinate (C) at (5.4,0);
  \coordinate (A) at (0,2.7);
  \coordinate (K) at (2.16,1.62);
  \draw[line width=0.85pt] (A) -- (B) -- (C) -- cycle;
  \draw[line width=0.75pt] (A) -- (H);
  \draw[dashed, line width=0.75pt] (H) -- (B);
  \draw[line width=0.75pt] (B) -- (K);
  \draw[line width=0.6pt] (0,0.22) -- (0.22,0.22) -- (0.22,0);
  \draw[line width=0.6pt] ($(K)!0.20cm!(C)$) -- ($($(K)!0.20cm!(C)$) + ($(K)!0.20cm!(B)$) - (K)$) -- ($(K)!0.20cm!(B)$);
  \node[above] at (A) {$A$};
  \node[below] at (H) {$H$};
  \node[below] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[above right] at (K) {$K$};
\end{tikzpicture}%
}

% 1602: Hình thang MNPQ, đường cao MH vuông góc PQ
\newcommand{\hinhQFiveTwo}{%
\begin{tikzpicture}[scale=0.73, every node/.style={font=\footnotesize}]
  \coordinate (Q) at (0,0);
  \coordinate (H) at (1.1,0);
  \coordinate (P) at (5.2,0);
  \coordinate (M) at (1.1,2.5);
  \coordinate (N) at (3.9,2.5);
  \draw[line width=0.85pt] (Q) -- (P) -- (N) -- (M) -- cycle;
  \draw[dashed, line width=0.75pt] (M) -- (H);
  \draw[line width=0.6pt] (1.1,0.24) -- (1.34,0.24) -- (1.34,0);
  \node[above left] at (M) {$M$};
  \node[above right] at (N) {$N$};
  \node[below right] at (P) {$P$};
  \node[below left] at (Q) {$Q$};
  \node[below] at (H) {$H$};
\end{tikzpicture}%
}

% 1603: Tam giác vuông DEF vuông tại E, có thêm đường cao EK vuông góc DF
\newcommand{\hinhQFiveThree}{%
\begin{tikzpicture}[scale=0.73, every node/.style={font=\footnotesize}]
  \coordinate (E) at (0,0);
  \coordinate (F) at (4.6,0);
  \coordinate (D) at (0,2.7);
  % K = foot of E on DF: D(0,2.7), F(4.6,0), t = 2.7^2 / (4.6^2 + 2.7^2) = 7.29 / 28.45 = 0.25624
  \coordinate (K) at (1.18,2.01);
  \draw[line width=0.85pt] (D) -- (E) -- (F) -- cycle;
  \draw[line width=0.75pt] (E) -- (K);
  \draw[line width=0.6pt] (0,0.24) -- (0.24,0.24) -- (0.24,0);
  \draw[line width=0.6pt] ($(K)!0.20cm!(F)$) -- ($($(K)!0.20cm!(F)$) + ($(K)!0.20cm!(E)$) - (K)$) -- ($(K)!0.20cm!(E)$);
  \node[above left] at (D) {$D$};
  \node[below left] at (E) {$E$};
  \node[below right] at (F) {$F$};
  \node[above right] at (K) {$K$};
\end{tikzpicture}%
}

% 1604: Tính diện tích tam giác ABC (đáy 12 cm, cao 7 cm, cạnh bên nhiễu 9 cm)
\newcommand{\hinhQFiveFour}{%
\begin{tikzpicture}[scale=0.73, every node/.style={font=\footnotesize}]
  \coordinate (B) at (0,0);
  \coordinate (C) at (5.0,0);
  \coordinate (H) at (1.8,0);
  \coordinate (A) at (1.8,2.5);
  \draw[line width=0.85pt] (A) -- (B) -- (C) -- cycle;
  \draw[dashed, line width=0.75pt] (A) -- (H);
  \draw[line width=0.6pt] (1.8,0.22) -- (2.02,0.22) -- (2.02,0);
  \node[above] at (A) {$A$};
  \node[below left] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[below] at (H) {$H$};
  \node[right] at (1.82,1.25) {$7\,\text{cm}$};
  \node[left] at (0.85,1.45) {$9\,\text{cm}$};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,-0.48) -- (5.0,-0.48) node[midway, below=0.5pt] {$12\,\text{cm}$};
\end{tikzpicture}%
}

% 1605: Tam giác nhọn MNP có 2 đường cao PK (xuống MN) và MI (xuống NP)
\newcommand{\hinhQFiveFive}{%
\begin{tikzpicture}[scale=0.73, every node/.style={font=\footnotesize}]
  \coordinate (M) at (0,0);
  \coordinate (N) at (4.8,0);
  \coordinate (K) at (3.4,0);
  \coordinate (P) at (3.4,2.7);
  % I = foot of M on NP: N(4.8,0), P(3.4,2.7) => v=(-1.4,2.7), t = 6.72/9.25 = 0.7265 => I=(3.78,1.96)
  \coordinate (I) at (3.78,1.96);
  \draw[line width=0.85pt] (M) -- (N) -- (P) -- cycle;
  \draw[line width=0.75pt] (P) -- (K);
  \draw[line width=0.75pt] (M) -- (I);
  \draw[line width=0.6pt] (3.4,0.22) -- (3.18,0.22) -- (3.18,0);
  \draw[line width=0.6pt] ($(I)!0.20cm!(N)$) -- ($($(I)!0.20cm!(N)$) + ($(I)!0.20cm!(M)$) - (I)$) -- ($(I)!0.20cm!(M)$);
  \node[below left] at (M) {$M$};
  \node[below right] at (N) {$N$};
  \node[above] at (P) {$P$};
  \node[below] at (K) {$K$};
  \node[above right] at (I) {$I$};
\end{tikzpicture}%
}

% 1606: Hình tròn tâm O, bán kính r = 5 cm
\newcommand{\hinhQFiveSix}{%
\begin{tikzpicture}[scale=0.73, every node/.style={font=\footnotesize}]
  \draw[line width=0.85pt] (0,0) circle (1.32);
  \fill (0,0) circle (1.6pt);
  \draw[line width=0.75pt] (0,0) -- (1.32,0) node[midway, above=1pt] {$5\,\text{cm}$};
  \node[left] at (-0.05,0) {$O$};
\end{tikzpicture}%
}

% 1607: Hình thang vuông ABCD (đáy bé 6 cm, đáy lớn 10 cm, cao 5 cm, cạnh xiên nhiễu 6,4 cm)
\newcommand{\hinhQFiveSeven}{%
\begin{tikzpicture}[scale=0.73, every node/.style={font=\footnotesize}]
  \coordinate (D) at (0,0);
  \coordinate (C) at (4.5,0);
  \coordinate (B) at (2.7,2.3);
  \coordinate (A) at (0,2.3);
  \draw[line width=0.85pt] (A) -- (B) -- (C) -- (D) -- cycle;
  \draw[line width=0.6pt] (0,0.24) -- (0.24,0.24) -- (0.24,0);
  \draw[line width=0.6pt] (0,2.06) -- (0.24,2.06) -- (0.24,2.3);
  \node[above left] at (A) {$A$};
  \node[above right] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[below left] at (D) {$D$};
  \node[above] at (1.35,2.32) {$6\,\text{cm}$};
  \node[below] at (2.25,-0.05) {$10\,\text{cm}$};
  \node[left] at (-0.06,1.15) {$5\,\text{cm}$};
  \node[right] at (3.72,1.25) {$6{,}4\,\text{cm}$};
\end{tikzpicture}%
}

% ================= 7 HÌNH CÂU 8 (ĐIỀN CHỖ CHẤM THỰC TẾ) =================
% 1601: Nửa hình tròn đường kính 34 m
\newcommand{\hinhQEightOne}{%
\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \draw[line width=0.9pt] (-2.0,0) -- (2.0,0) arc (0:180:2.0);
  \fill (0,0) circle (1.4pt);
  \draw[{Latex[length=1.7mm]}-{Latex[length=1.7mm]}, line width=0.65pt] (-2.0,-0.28) -- (2.0,-0.28) node[midway, below=1pt] {\textbf{34 m}};
\end{tikzpicture}%
}

% 1602: Sân vận động = HCN 40m x 20m + 2 nửa hình tròn hai đầu
\newcommand{\hinhQEightTwo}{%
\begin{tikzpicture}[scale=0.70, every node/.style={font=\scriptsize}]
  \draw[line width=0.9pt] (-1.5,-0.95) -- (1.5,-0.95) arc (-90:90:0.95) -- (-1.5,0.95) arc (90:270:0.95);
  \draw[dashed, line width=0.65pt] (-1.5,-0.95) -- (-1.5,0.95);
  \draw[dashed, line width=0.65pt] (1.5,-0.95) -- (1.5,0.95);
  \draw[{Latex[length=1.5mm]}-{Latex[length=1.5mm]}, line width=0.6pt] (-1.5,1.22) -- (1.5,1.22) node[midway, above=0.5pt] {\textbf{40 m}};
  \node[right] at (-1.45,0) {\textbf{20 m}};
\end{tikzpicture}%
}

% 1603: 1/4 hình tròn bán kính 10 m
\newcommand{\hinhQEightThree}{%
\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \draw[line width=0.9pt] (0,0) -- (2.1,0) arc (0:90:2.1) -- cycle;
  \draw[line width=0.6pt] (0,0.24) -- (0.24,0.24) -- (0.24,0);
  \node[below] at (1.05,-0.05) {\textbf{10 m}};
  \node[left] at (-0.05,1.05) {\textbf{10 m}};
\end{tikzpicture}%
}

% 1604: HCN 24m x 14m ghép thêm 1 nửa hình tròn bên phải
\newcommand{\hinhQEightFour}{%
\begin{tikzpicture}[scale=0.70, every node/.style={font=\scriptsize}]
  \draw[line width=0.9pt] (-1.8,-0.95) -- (1.1,-0.95) arc (-90:90:0.95) -- (-1.8,0.95) -- cycle;
  \draw[dashed, line width=0.65pt] (1.1,-0.95) -- (1.1,0.95);
  \draw[{Latex[length=1.5mm]}-{Latex[length=1.5mm]}, line width=0.6pt] (-1.8,1.22) -- (1.1,1.22) node[midway, above=0.5pt] {\textbf{24 m}};
  \draw[{Latex[length=1.5mm]}-{Latex[length=1.5mm]}, line width=0.6pt] (-2.12,-0.95) -- (-2.12,0.95) node[midway, left=0.5pt] {\textbf{14 m}};
\end{tikzpicture}%
}

% 1605: Vành khuyên 2 hình tròn đồng tâm R = 10 m, r = 6 m (lối đi tô xám nhạt)
\newcommand{\hinhQEightFive}{%
\begin{tikzpicture}[scale=0.70, every node/.style={font=\tiny}]
  \fill[gray!18] (0,0) circle (1.50);
  \fill[white] (0,0) circle (0.86);
  \draw[line width=0.85pt] (0,0) circle (1.50);
  \draw[line width=0.75pt] (0,0) circle (0.86);
  \fill (0,0) circle (1.3pt);
  \draw[line width=0.65pt] (0,0) -- (0.86,0) node[midway, above=0pt] {\textbf{6 m}};
  \draw[line width=0.65pt] (0,0) -- (-1.06,-1.06);
  \node[below right=-2pt] at (-0.80,-0.80) {\textbf{10 m}};
\end{tikzpicture}%
}

% 1606: Nửa hình tròn cho BÁN KÍNH r = 15 m
\newcommand{\hinhQEightSix}{%
\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \draw[line width=0.9pt] (-1.95,0) -- (1.95,0) arc (0:180:1.95);
  \fill (0,0) circle (1.5pt);
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.65pt] (0,-0.28) -- (1.95,-0.28) node[midway, below=1pt] {\textbf{15 m}};
  \node[above] at (0,0.04) {$O$};
\end{tikzpicture}%
}

% 1607: Hình bông hoa 4 cánh = hình vuông cạnh 10 cm + 4 nửa hình tròn trên 4 cạnh
\newcommand{\hinhQEightSeven}{%
\begin{tikzpicture}[scale=0.62, every node/.style={font=\scriptsize}]
  \draw[line width=0.85pt] (-0.85,0.85) arc (180:0:0.85)
                           arc (90:-90:0.85)
                           arc (0:-180:0.85)
                           arc (-90:-270:0.85);
  \draw[dashed, line width=0.65pt] (-0.85,-0.85) rectangle (0.85,0.85);
  \node at (0,0) {\textbf{10 cm}};
\end{tikzpicture}%
}

% ================= 7 HÌNH BÀI 2 (TỰ LUẬN THỰC TẾ — THAM SỐ HÓA ĐỂ DÙNG CHUNG CHO BÀI GIẢNG) =================
% Dạng 1: Hình thang vuông = Khu nhà ở (HCN) + Khu sân vườn (tam giác vuông)
% #1=đáy trên, #2=cao, #3=đáy dưới, #4=scale
\newcommand{\hinhBaiHaiThangVuong}[4]{%
\begin{tikzpicture}[scale=#4, every node/.style={font=\scriptsize}]
  \draw[line width=0.85pt] (0,0) -- (5.5,0) -- (3.7,4.5) -- (0,4.5) -- cycle;
  \draw[line width=0.75pt] (3.7,0) -- (3.7,4.5);
  \draw[line width=0.55pt] (3.7,0.28) -- (3.42,0.28) -- (3.42,0);
  \node[font=\bfseries\scriptsize] at (1.85,2.3) {Khu nhà ở};
  \node[rotate=90, font=\bfseries\tiny] at (4.14,1.45) {Sân vườn};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,4.88) -- (3.7,4.88) node[midway, above=0.5pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (-0.42,0) -- (-0.42,4.5) node[midway, rotate=-90, below=0.5pt] {\textbf{#2 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,-0.38) -- (5.5,-0.38) node[midway, below=0.5pt] {\textbf{#3 m}};
\end{tikzpicture}%
}

% Dạng 2: HCN dài #1, rộng #2; góc trồng hoa tam giác vuông cạnh #3 (ngang) x #4 (dọc), #5=scale
\newcommand{\hinhBaiHaiHCNCatGoc}[5]{%
\begin{tikzpicture}[scale=#5, every node/.style={font=\scriptsize}]
  \fill[gray!18] (3.3,0) -- (5.4,0) -- (5.4,2.0) -- cycle;
  \draw[line width=0.85pt] (0,0) rectangle (5.4,3.8);
  \draw[line width=0.8pt] (3.3,0) -- (5.4,2.0);
  \draw[line width=0.55pt] (5.4,0.28) -- (5.12,0.28) -- (5.12,0);
  \node[font=\bfseries\scriptsize] at (2.2,2.2) {Sân lát gạch};
  \node[font=\bfseries\tiny] at (4.68,0.58) {Hoa};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,4.16) -- (5.4,4.16) node[midway, above=0.5pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (-0.40,0) -- (-0.40,3.8) node[midway, rotate=-90, below=0.5pt] {\textbf{#2 m}};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, line width=0.6pt] (3.3,-0.35) -- (5.4,-0.35) node[midway, below=0.5pt] {\textbf{#3 m}};
  \draw[{Latex[length=1.4mm]}-{Latex[length=1.4mm]}, line width=0.6pt] (5.75,0) -- (5.75,2.0) node[midway, rotate=-90, above=0.5pt] {\textbf{#4 m}};
\end{tikzpicture}%
}

% Dạng 3: Mảnh đất ngôi nhà nằm ngang = HCN (#1 x #2) + tam giác cao #3 gắn bên phải, #4=scale
\newcommand{\hinhBaiHaiHCNGhepTG}[4]{%
\begin{tikzpicture}[scale=#4, every node/.style={font=\scriptsize}]
  \fill[gray!16] (3.8,0) -- (5.7,1.9) -- (3.8,3.8) -- cycle;
  \draw[line width=0.85pt] (0,0) -- (3.8,0) -- (5.7,1.9) -- (3.8,3.8) -- (0,3.8) -- cycle;
  \draw[line width=0.75pt] (3.8,0) -- (3.8,3.8);
  \draw[dashed, line width=0.7pt] (3.8,1.9) -- (5.7,1.9);
  \draw[line width=0.55pt] (3.8,2.16) -- (4.06,2.16) -- (4.06,1.9);
  \node[font=\bfseries\scriptsize] at (1.9,1.9) {Khu nhà};
  \node[font=\bfseries\tiny] at (4.65,2.22) {#3 m};
  \node[font=\bfseries\tiny] at (4.45,1.35) {Trồng rau};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,4.16) -- (3.8,4.16) node[midway, above=0.5pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (-0.40,0) -- (-0.40,3.8) node[midway, rotate=-90, below=0.5pt] {\textbf{#2 m}};
\end{tikzpicture}%
}

% Dạng 4: Sân HCN (#1 x #2) giữa có bồn hoa hình tròn bán kính #3, #4=scale
\newcommand{\hinhBaiHaiHCNBonTron}[4]{%
\begin{tikzpicture}[scale=#4, every node/.style={font=\scriptsize}]
  \draw[line width=0.85pt] (0,0) rectangle (5.4,3.8);
  \fill[gray!18] (2.7,1.9) circle (1.32);
  \draw[line width=0.8pt] (2.7,1.9) circle (1.32);
  \fill (2.7,1.9) circle (1.5pt);
  \draw[line width=0.65pt] (2.7,1.9) -- (4.02,1.9) node[midway, above=0pt] {\textbf{#3 m}};
  \node[font=\bfseries\tiny] at (2.7,1.28) {Bồn hoa};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,4.16) -- (5.4,4.16) node[midway, above=0.5pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (-0.40,0) -- (-0.40,3.8) node[midway, rotate=-90, below=0.5pt] {\textbf{#2 m}};
\end{tikzpicture}%
}

% Dạng 5: Mảnh đất hình chữ L: đáy dưới #1, cạnh trái #2, cạnh trên #3, cạnh phải dưới #4, #5=scale
\newcommand{\hinhBaiHaiChuL}[5]{%
\begin{tikzpicture}[scale=#5, every node/.style={font=\scriptsize}]
  \fill[gray!14] (0,0) rectangle (5.4,2.3);
  \draw[line width=0.85pt] (0,0) -- (5.4,0) -- (5.4,2.3) -- (3.3,2.3) -- (3.3,4.2) -- (0,4.2) -- cycle;
  \draw[dashed, line width=0.75pt] (0,2.3) -- (3.3,2.3);
  \node[font=\bfseries\scriptsize] at (1.65,3.25) {Nhà kho};
  \node[font=\bfseries\scriptsize] at (2.7,1.15) {Sân lát gạch};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,4.56) -- (3.3,4.56) node[midway, above=0.5pt] {\textbf{#3 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (-0.42,0) -- (-0.42,4.2) node[midway, rotate=-90, below=0.5pt] {\textbf{#2 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,-0.38) -- (5.4,-0.38) node[midway, below=0.5pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.5mm]}-{Latex[length=1.5mm]}, line width=0.6pt] (5.78,0) -- (5.78,2.3) node[midway, rotate=-90, above=0.5pt] {\textbf{#4 m}};
\end{tikzpicture}%
}

% Dạng 6: Hình thang đáy bé #1, đáy lớn #2, cao #3 có lối đi rộng #4 ở giữa, #5=scale
\newcommand{\hinhBaiHaiThangLoiDi}[5]{%
\begin{tikzpicture}[scale=#5, every node/.style={font=\scriptsize}]
  \fill[gray!22] (2.35,0) rectangle (3.15,3.8);
  \draw[line width=0.85pt] (0,0) -- (5.5,0) -- (4.5,3.8) -- (1.0,3.8) -- cycle;
  \draw[line width=0.75pt] (2.35,0) -- (2.35,3.8);
  \draw[line width=0.75pt] (3.15,0) -- (3.15,3.8);
  \draw[line width=0.55pt] (2.35,0.26) -- (2.09,0.26) -- (2.09,0);
  \node[rotate=90, font=\bfseries\tiny] at (2.75,1.9) {Lối đi #4 m};
  \node[font=\bfseries\tiny] at (1.3,1.7) {Vườn};
  \node[font=\bfseries\tiny] at (4.15,1.7) {Vườn};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (1.0,4.16) -- (4.5,4.16) node[midway, above=0.5pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,-0.38) -- (5.5,-0.38) node[midway, below=0.5pt] {\textbf{#2 m}};
  \draw[{Latex[length=1.5mm]}-{Latex[length=1.5mm]}, line width=0.6pt] (-0.38,0) -- (-0.38,3.8) node[midway, rotate=-90, below=0.5pt] {\textbf{#3 m}};
\end{tikzpicture}%
}

% Dạng 7: HCN (#1 x #2) ghép thêm nửa hình tròn sân khấu bên phải, #3=scale
\newcommand{\hinhBaiHaiHCNNuaTron}[3]{%
\begin{tikzpicture}[scale=#3, every node/.style={font=\scriptsize}]
  \fill[gray!18] (3.7,0) arc (-90:90:1.7) -- cycle;
  \draw[line width=0.85pt] (0,0) -- (3.7,0) arc (-90:90:1.7) -- (0,3.4) -- cycle;
  \draw[dashed, line width=0.75pt] (3.7,0) -- (3.7,3.4);
  \node[font=\bfseries\scriptsize] at (1.85,1.7) {Khu sân};
  \node[rotate=90, font=\bfseries\tiny] at (4.45,1.7) {Sân khấu};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (0,3.78) -- (3.7,3.78) node[midway, above=0.5pt] {\textbf{#1 m}};
  \draw[{Latex[length=1.6mm]}-{Latex[length=1.6mm]}, line width=0.6pt] (-0.42,0) -- (-0.42,3.4) node[midway, rotate=-90, below=0.5pt] {\textbf{#2 m}};
\end{tikzpicture}%
}
'''

PREAMBLE_EXAM = r'''\documentclass[12pt,a4paper]{article}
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
  \noindent\textbf{Câu #1.} #2\par\vspace{0.15mm}%
  \noindent\hspace*{0.3cm}%
  \makebox[0.24\linewidth][l]{\textbf{A.} #3}%
  \makebox[0.24\linewidth][l]{\textbf{B.} #4}%
  \makebox[0.24\linewidth][l]{\textbf{C.} #5}%
  \makebox[0.24\linewidth][l]{\textbf{D.} #6}\par\vspace{0.85mm}%
}
''' + PREAMBLE_COMMON_TIKZ + r'''
\begin{document}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\fancyfoot[C]{\small\textbf{TOÁN 5 - TUẦN 16}}
\fontsize{10.3pt}{13.6pt}\selectfont
'''


def vn(val):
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


def place_option(correct_val, distractors, letter):
    idx = ["A", "B", "C", "D"].index(letter)
    opts = list(distractors)
    opts.insert(idx, correct_val)
    return opts


SPECS = [
    {
        "code": "1601",
        "q1": (47, 6, 3, 8, "B"),
        "q2": (8, 5, 100, "D"),
        "q3": ("Diện tích tỉnh Bắc Ninh khoảng $822{,}71\\,\\text{km}^2$", "822,71", 823, "A"),
        "q4": (["7", "3", "5", "9"], "nhỏ hơn $5$", "6 số", "B"),
        "q5": {
            "prompt": r"Cho tam giác $ABC$ \textit{(như hình vẽ bên)}, đường cao ứng với cạnh đáy $BC$ là:",
            "opts": ["$BK$", "$AB$", "$AC$", "$AH$"],
            "ans": "D",
            "ans_text": "$AH$",
            "tikz": r"\hinhQFiveOne",
        },
        "q6": (2, 5, "C"),
        "q7": (r"345\,\text{dm}^2 = 34{,}5\,\text{m}^2", "S", r"2\,\text{ha} = 0{,}02\,\text{km}^2", "Đ"),
        "q8": {
            "prompt": r"Trước nhà Nam có một vườn hoa dạng nửa hình tròn với kích thước như hình vẽ bên. Để rèn luyện sức khoẻ, mỗi buổi sáng, Nam chạy $10$ vòng xung quanh vườn hoa \textit{(chạy sát mép vườn hoa)}. Mỗi sáng, bạn Nam chạy được số mét là:",
            "unit": r"\text{m}",
            "tikz": r"\hinhQEightOne",
            "ans_val": D("873.8"),
            "ans_md": "873,8 m",
        },
        "b1": ("46.28", "75.34", "364.5", "78.8", "48.5", "2.6", "17.28", "3.6"),
        "b2": {
            "type": "thang_vuong",
            "params": (10, 12, 14, 80000),
            "prompt_a": "Tính diện tích mảnh đất đó.",
            "prompt_b": r"Bác Hoà dự định trồng cỏ trên khu sân vườn hình tam giác. Giá tiền mua mỗi mét vuông cỏ là $80\,000$ đồng. Tính số tiền bác Hoà mua cỏ để vừa đủ trồng kín khu sân vườn.",
            "intro": r"Mảnh đất nhà bác Hoà có dạng hình thang vuông. Bác chia mảnh đất thành hai phần như hình vẽ bên.",
            "tikz": r"\hinhBaiHaiThangVuong{10}{12}{14}{0.66}",
            "lines": 13,
        },
        "b3": ([("An", "1.38"), ("Bình", "1.35"), ("Chi", "1.31"), ("Dũng", "1.3")], "bé đến lớn", "Dũng, Chi, Bình, An"),
        "b4": (r"20{,}26 \times 42 - 20{,}26 : 0{,}1 + 20{,}26 \times 68", "20.26", "42", "0.1", "68", "2026"),
    },
    {
        "code": "1602",
        "q1": (63, 4, 7, 5, "C"),
        "q2": (7, 9, 100, "B"),
        "q3": ("Diện tích Thành phố Hải Phòng khoảng $1526{,}44\\,\\text{km}^2$", "1526,44", 1526, "C"),
        "q4": (["6", "1", "4", "8"], "nhỏ hơn $6$", "12 số", "C"),
        "q5": {
            "prompt": r"Cho hình thang $MNPQ$ \textit{(như hình vẽ bên)}, đoạn thẳng nào là đường cao của hình thang $MNPQ$?",
            "opts": ["$MH$", "$MN$", "$MQ$", "$NP$"],
            "ans": "A",
            "ans_text": "$MH$",
            "tikz": r"\hinhQFiveTwo",
        },
        "q6": (4, 7, "B"),
        "q7": (r"420\,\text{dm}^2 = 4{,}2\,\text{m}^2", "Đ", r"5\,\text{ha} = 0{,}5\,\text{km}^2", "S"),
        "q8": {
            "prompt": r"Một sân thể thao gồm phần hình chữ nhật và hai nửa hình tròn gắn ở hai đầu \textit{(như hình vẽ bên)}. Mỗi buổi chiều, Minh chạy $5$ vòng xung quanh mép sân. Mỗi chiều, Minh chạy được số mét là:",
            "unit": r"\text{m}",
            "tikz": r"\hinhQEightTwo",
            "ans_val": D("714"),
            "ans_md": "714 m",
        },
        "b1": ("54.67", "68.45", "412.3", "85.6", "62.4", "2.5", "18.72", "3.6"),
        "b2": {
            "type": "hcn_cat_goc",
            "params": (20, 12, 8, 6, 120000),
            "intro": r"Một khu sân hình chữ nhật có kích thước như hình vẽ bên. Ở một góc, người ta dành một phần hình tam giác vuông để trồng hoa, phần còn lại lát gạch.",
            "prompt_a": "Tính diện tích phần trồng hoa và diện tích phần sân lát gạch.",
            "prompt_b": r"Biết giá tiền lát gạch là $120\,000$ đồng mỗi mét vuông. Tính tổng số tiền lát gạch phần sân còn lại.",
            "tikz": r"\hinhBaiHaiHCNCatGoc{20}{12}{8}{6}{0.68}",
            "lines": 13,
        },
        "b3": ([("An", "1.42"), ("Bình", "1.4"), ("Chi", "1.39"), ("Dũng", "1.45")], "bé đến lớn", "Chi, Bình, An, Dũng"),
        "b4": (r"20{,}27 \times 38 - 20{,}27 : 0{,}1 + 20{,}27 \times 72", "20.27", "38", "0.1", "72", "2027"),
    },
    {
        "code": "1603",
        "q1": (82, 5, 1, 9, "A"),
        "q2": (6, 3, 100, "C"),
        "q3": ("Diện tích Thành phố Đà Nẵng khoảng $1284{,}73\\,\\text{km}^2$", "1284,73", 1285, "B"),
        "q4": (["9", "2", "6", "7"], "nhỏ hơn $5$", "6 số", "B"),
        "q5": {
            "prompt": r"Cho tam giác $DEF$ vuông tại $E$ \textit{(như hình vẽ bên)}, đường cao ứng với cạnh đáy $EF$ là:",
            "opts": ["$EK$", "$DF$", "$DE$", "$KF$"],
            "ans": "C",
            "ans_text": "$DE$",
            "tikz": r"\hinhQFiveThree",
        },
        "q6": (5, 8, "A"),
        "q7": (r"185\,\text{dm}^2 = 18{,}5\,\text{m}^2", "S", r"3\,\text{ha} = 0{,}03\,\text{km}^2", "Đ"),
        "q8": {
            "prompt": r"Trong góc sân trường có một bồn hoa dạng $\dfrac{1}{4}$ hình tròn bán kính $10\,\text{m}$ \textit{(như hình vẽ bên)}. Người ta muốn làm hàng rào bao kín xung quanh bồn hoa đó. Độ dài hàng rào cần làm là:",
            "unit": r"\text{m}",
            "tikz": r"\hinhQEightThree",
            "ans_val": D("35.7"),
            "ans_md": "35,7 m",
        },
        "b1": ("63.48", "59.75", "394.2", "76.8", "54.5", "2.8", "19.32", "4.2"),
        "b2": {
            "type": "hcn_ghep_tg",
            "params": (18, 12, 6, 75000),
            "intro": r"Mảnh đất nhà bác Bình gồm một phần hình chữ nhật làm nhà và một phần hình tam giác để trồng rau \textit{(như hình vẽ bên)}.",
            "prompt_a": "Tính diện tích toàn bộ mảnh đất nhà bác Bình.",
            "prompt_b": r"Bác Bình trồng rau sạch trên phần đất hình tam giác, mỗi mét vuông hết $75\,000$ đồng tiền giống và chăm sóc. Tính tổng số tiền bác Bình cần dùng.",
            "tikz": r"\hinhBaiHaiHCNGhepTG{18}{12}{6}{0.68}",
            "lines": 13,
        },
        "b3": ([("An", "1.46"), ("Bình", "1.41"), ("Chi", "1.4"), ("Dũng", "1.44")], "bé đến lớn", "Chi, Bình, Dũng, An"),
        "b4": (r"15{,}8 \times 45 + 15{,}8 : 0{,}1 + 15{,}8 \times 45", "15.8", "45", "-0.1", "45", "1580"),
    },
    {
        "code": "1604",
        "q1": (39, 7, 4, 6, "D"),
        "q2": (5, 8, 100, "A"),
        "q3": ("Diện tích tỉnh Quảng Ninh khoảng $6207{,}95\\,\\text{km}^2$", "6207,95", 6208, "A"),
        "q4": (["8", "2", "3", "7"], "nhỏ hơn $5$", "12 số", "C"),
        "q5": {
            "prompt": r"Cho tam giác $ABC$ có kích thước như hình vẽ bên. Diện tích của tam giác $ABC$ là:",
            "opts": [r"$84\,\text{cm}^2$", r"$42\,\text{cm}^2$", r"$54\,\text{cm}^2$", r"$31{,}5\,\text{cm}^2$"],
            "ans": "B",
            "ans_text": r"$42\,\text{cm}^2$",
            "tikz": r"\hinhQFiveFour",
        },
        "q6": (3, 7, "D"),
        "q7": (r"560\,\text{dm}^2 = 5{,}6\,\text{m}^2", "Đ", r"4\,\text{ha} = 0{,}4\,\text{km}^2", "S"),
        "q8": {
            "prompt": r"Một khu vườn gồm phần hình chữ nhật và một nửa hình tròn gắn vào một cạnh chiều rộng \textit{(như hình vẽ bên)}. Mỗi sáng, Lan chạy $10$ vòng sát mép khu vườn. Số mét Lan chạy được mỗi sáng là:",
            "unit": r"\text{m}",
            "tikz": r"\hinhQEightFour",
            "ans_val": D("839.8"),
            "ans_md": "839,8 m",
        },
        "b1": ("72.36", "48.85", "426.1", "97.4", "45.6", "3.5", "21.84", "4.2"),
        "b2": {
            "type": "hcn_bon_tron",
            "params": (25, 16, 4, 100000),
            "intro": r"Một sân trường hình chữ nhật dài $25\,\text{m}$, rộng $16\,\text{m}$. Ở chính giữa sân có một bồn hoa hình tròn bán kính $4\,\text{m}$ \textit{(như hình vẽ bên)}.",
            "prompt_a": "Tính diện tích bồn hoa hình tròn và diện tích phần sân còn lại.",
            "prompt_b": r"Nhà trường mua hoa trồng kín bồn hoa với giá $100\,000$ đồng mỗi mét vuông. Tính số tiền nhà trường cần chi để trồng hoa.",
            "tikz": r"\hinhBaiHaiHCNBonTron{25}{16}{4}{0.68}",
            "lines": 13,
        },
        "b3": ([("An", "1.36"), ("Bình", "1.28"), ("Chi", "1.3"), ("Dũng", "1.33")], "bé đến lớn", "Bình, Chi, Dũng, An"),
        "b4": (r"25{,}4 \times 64 - 25{,}4 : 0{,}25 + 25{,}4 \times 40", "25.4", "64", "0.25", "40", "2540"),
    },
    {
        "code": "1605",
        "q1": (74, 3, 9, 2, "B"),
        "q2": (4, 6, 100, "D"),
        "q3": ("Diện tích tỉnh Hưng Yên khoảng $930{,}22\\,\\text{km}^2$", "930,22", 930, "C"),
        "q4": (["9", "1", "5", "8"], "nhỏ hơn $4$", "6 số", "B"),
        "q5": {
            "prompt": r"Cho tam giác $MNP$ \textit{(như hình vẽ bên)}, đường cao ứng với cạnh đáy $MN$ là:",
            "opts": ["$MI$", "$MP$", "$NP$", "$PK$"],
            "ans": "D",
            "ans_text": "$PK$",
            "tikz": r"\hinhQFiveFive",
        },
        "q6": (4, 9, "C"),
        "q7": (r"675\,\text{dm}^2 = 67{,}5\,\text{m}^2", "S", r"7\,\text{ha} = 0{,}07\,\text{km}^2", "Đ"),
        "q8": {
            "prompt": r"Một bồn hoa hình tròn bán kính $6\,\text{m}$ được bao quanh bởi một lối đi hình vành khuyên tạo thành hình tròn lớn bán kính $10\,\text{m}$ \textit{(phần tô đậm như hình bên)}. Diện tích lối đi là:",
            "unit": r"\text{m}^2",
            "tikz": r"\hinhQEightFive",
            "ans_val": D("200.96"),
            "ans_md": "200,96 m²",
        },
        "b1": ("58.49", "64.76", "372.6", "84.9", "64.5", "2.4", "22.68", "3.6"),
        "b2": {
            "type": "chu_L",
            "params": (16, 14, 10, 8, 125000),
            "intro": r"Mảnh đất nhà chú Hùng có dạng hình chữ L với các kích thước như hình vẽ bên. Chú chia mảnh đất theo nét đứt thành nhà kho (phần trên) và sân lát gạch (phần dưới).",
            "prompt_a": "Tính diện tích toàn bộ mảnh đất nhà chú Hùng.",
            "prompt_b": r"Tính số tiền chú Hùng cần trả để lát gạch kín phần sân bên dưới, biết mỗi mét vuông gạch hết $125\,000$ đồng.",
            "tikz": r"\hinhBaiHaiChuL{16}{14}{10}{8}{0.66}",
            "lines": 13,
        },
        "b3": ([("An", "1.5"), ("Bình", "1.47"), ("Chi", "1.53"), ("Dũng", "1.49")], "bé đến lớn", "Bình, Dũng, An, Chi"),
        "b4": (r"18{,}5 \times 57 - 18{,}5 : 0{,}1 + 18{,}5 \times 53", "18.5", "57", "0.1", "53", "1850"),
    },
    {
        "code": "1606",
        "q1": (58, 9, 2, 4, "C"),
        "q2": (3, 4, 100, "B"),
        "q3": ("Diện tích tỉnh Ninh Bình khoảng $1411{,}78\\,\\text{km}^2$", "1411,78", 1412, "A"),
        "q4": (["7", "2", "4", "9"], "nhỏ hơn $6$", "12 số", "C"),
        "q5": {
            "prompt": r"Cho hình tròn tâm $O$ có bán kính $5\,\text{cm}$ \textit{(như hình vẽ bên)}. Diện tích hình tròn đó là:",
            "opts": [r"$78{,}5\,\text{cm}^2$", r"$31{,}4\,\text{cm}^2$", r"$15{,}7\,\text{cm}^2$", r"$314\,\text{cm}^2$"],
            "ans": "A",
            "ans_text": r"$78{,}5\,\text{cm}^2$",
            "tikz": r"\hinhQFiveSix",
        },
        "q6": (5, 9, "B"),
        "q7": (r"810\,\text{dm}^2 = 8{,}1\,\text{m}^2", "Đ", r"9\,\text{ha} = 0{,}9\,\text{km}^2", "S"),
        "q8": {
            "prompt": r"Một vườn hoa dạng nửa hình tròn tâm $O$ có bán kính $15\,\text{m}$ \textit{(như hình vẽ bên)}. Mỗi buổi sáng, Huy chạy $10$ vòng sát mép vườn hoa. Mỗi sáng, Huy chạy được số mét là:",
            "unit": r"\text{m}",
            "tikz": r"\hinhQEightSix",
            "ans_val": D("771"),
            "ans_md": "771 m",
        },
        "b1": ("67.54", "58.68", "453.4", "96.7", "52.8", "2.5", "20.16", "4.8"),
        "b2": {
            "type": "thang_loi_di",
            "params": (14, 22, 15, 2, 45000),
            "intro": r"Một khu vườn hình thang có đáy bé $14\,\text{m}$, đáy lớn $22\,\text{m}$, chiều cao $15\,\text{m}$. Ở giữa vườn người ta làm một lối đi hình chữ nhật rộng $2\,\text{m}$ \textit{(như hình vẽ bên)}.",
            "prompt_a": "Tính diện tích khu vườn hình thang đó.",
            "prompt_b": r"Phần đất còn lại (không tính lối đi) được dùng để trồng cây ăn quả. Biết tiền cây giống mỗi mét vuông là $45\,000$ đồng, tính tổng số tiền mua cây giống.",
            "tikz": r"\hinhBaiHaiThangLoiDi{14}{22}{15}{2}{0.68}",
            "lines": 13,
        },
        "b3": ([("An", "1.32"), ("Bình", "1.27"), ("Chi", "1.35"), ("Dũng", "1.3")], "bé đến lớn", "Bình, Dũng, An, Chi"),
        "b4": (r"32{,}5 \times 48 - 32{,}5 : 0{,}5 + 32{,}5 \times 54", "32.5", "48", "0.5", "54", "3250"),
    },
    {
        "code": "1607",
        "q1": (91, 2, 6, 7, "A"),
        "q2": (7, 2, 100, "C"),
        "q3": ("Diện tích tỉnh Thanh Hóa khoảng $11114{,}71\\,\\text{km}^2$", "11114,71", 11115, "B"),
        "q4": (["8", "3", "6", "9"], "nhỏ hơn $5$", "6 số", "B"),
        "q5": {
            "prompt": r"Cho hình thang vuông $ABCD$ có kích thước như hình vẽ bên. Diện tích hình thang $ABCD$ là:",
            "opts": [r"$80\,\text{cm}^2$", r"$51{,}2\,\text{cm}^2$", r"$40\,\text{cm}^2$", r"$32\,\text{cm}^2$"],
            "ans": "C",
            "ans_text": r"$40\,\text{cm}^2$",
            "tikz": r"\hinhQFiveSeven",
        },
        "q6": (3, 8, "A"),
        "q7": (r"492\,\text{dm}^2 = 49{,}2\,\text{m}^2", "S", r"6\,\text{ha} = 0{,}06\,\text{km}^2", "Đ"),
        "q8": {
            "prompt": r"Một tấm bìa hình bông hoa bốn cánh được ghép bởi bốn nửa hình tròn gắn trên bốn cạnh của một hình vuông cạnh $10\,\text{cm}$ \textit{(như hình vẽ bên)}. Chu vi của tấm bìa hình bông hoa đó là:",
            "unit": r"\text{cm}",
            "tikz": r"\hinhQEightSeven",
            "ans_val": D("62.8"),
            "ans_md": "62,8 cm",
        },
        "b1": ("49.85", "78.47", "431.2", "87.5", "56.4", "2.5", "23.04", "4.8"),
        "b2": {
            "type": "hcn_nua_tron",
            "params": (20, 10, 200000),
            "intro": r"Một khu vui chơi gồm phần sân hình chữ nhật dài $20\,\text{m}$, rộng $10\,\text{m}$ ghép liền với phần sân khấu dạng nửa hình tròn \textit{(như hình vẽ bên)}.",
            "prompt_a": "Tính diện tích toàn bộ khu vui chơi đó.",
            "prompt_b": r"Người ta trải thảm nhân tạo kín phần sân khấu nửa hình tròn với giá $200\,000$ đồng mỗi mét vuông. Tính số tiền mua thảm để trải kín phần sân khấu.",
            "tikz": r"\hinhBaiHaiHCNNuaTron{20}{10}{0.68}",
            "lines": 13,
        },
        "b3": ([("An", "1.44"), ("Bình", "1.4"), ("Chi", "1.37"), ("Dũng", "1.48")], "bé đến lớn", "Chi, Bình, An, Dũng"),
        "b4": (r"20{,}26 \times 65 - 20{,}26 : 0{,}2 + 20{,}26 \times 40", "20.26", "65", "0.2", "40", "2026"),
    },
]


def calc_b2(b2):
    t = b2["type"]
    p = b2["params"]
    if t == "thang_vuong":
        top, h, bot, price = p
        s_all = D((top + bot) * h) / 2
        s_sub = D((bot - top) * h) / 2
        money = s_sub * price
        desc = f"a) $S_{{\\text{{đất}}}} = \\frac{{({top}+{bot})\\times {h}}}{{2}} = {vn_md(s_all)}\\,\\text{{m}}^2$ (1,0đ). b) Đáy tam giác ${bot}-{top}={bot-top}\\,\\text{{m}}$, $S_{{\\text{{sân vườn}}}} = \\frac{{{bot-top}\\times {h}}}{{2}} = {vn_md(s_sub)}\\,\\text{{m}}^2$; Tiền cỏ = ${vn_md(s_sub)} \\times {fmt_int_md(price)} = {fmt_int_md(int(money))}$ đồng (1,0đ)."
        return s_all, s_sub, money, desc
    elif t == "hcn_cat_goc":
        L, W, a, b, price = p
        s_hcn = D(L * W)
        s_tri = D(a * b) / 2
        s_rem = s_hcn - s_tri
        money = s_rem * price
        desc = f"a) $S_{{\\text{{hoa}}}} = \\frac{{{a}\\times {b}}}{{2}} = {vn_md(s_tri)}\\,\\text{{m}}^2$; $S_{{\\text{{lát gạch}}}} = {L}\\times {W} - {vn_md(s_tri)} = {vn_md(s_rem)}\\,\\text{{m}}^2$ (1,0đ). b) Tiền lát gạch = ${vn_md(s_rem)} \\times {fmt_int_md(price)} = {fmt_int_md(int(money))}$ đồng (1,0đ)."
        return s_rem, s_tri, money, desc
    elif t == "hcn_ghep_tg":
        L, W, h, price = p
        s_hcn = D(L * W)
        s_tri = D(W * h) / 2
        s_all = s_hcn + s_tri
        money = s_tri * price
        desc = f"a) $S_{{\\text{{nhà}}}} = {L}\\times {W} = {vn_md(s_hcn)}\\,\\text{{m}}^2$; $S_{{\\text{{rau}}}} = \\frac{{{W}\\times {h}}}{{2}} = {vn_md(s_tri)}\\,\\text{{m}}^2$; $S_{{\\text{{cả mảnh đất}}}} = {vn_md(s_all)}\\,\\text{{m}}^2$ (1,0đ). b) Tiền trồng rau = ${vn_md(s_tri)} \\times {fmt_int_md(price)} = {fmt_int_md(int(money))}$ đồng (1,0đ)."
        return s_all, s_tri, money, desc
    elif t == "hcn_bon_tron":
        L, W, r, price = p
        s_hcn = D(L * W)
        s_cir = D(r * r) * D("3.14")
        s_rem = s_hcn - s_cir
        money = s_cir * price
        desc = f"a) $S_{{\\text{{bồn hoa}}}} = {r}\\times {r}\\times 3{{,}}14 = {vn_md(s_cir)}\\,\\text{{m}}^2$; $S_{{\\text{{còn lại}}}} = {L}\\times {W} - {vn_md(s_cir)} = {vn_md(s_rem)}\\,\\text{{m}}^2$ (1,0đ). b) Tiền trồng hoa = ${vn_md(s_cir)} \\times {fmt_int_md(price)} = {fmt_int_md(int(money))}$ đồng (1,0đ)."
        return s_rem, s_cir, money, desc
    elif t == "chu_L":
        bot, left, top, rbot, price = p
        h_top = left - rbot
        s_top = D(top * h_top)
        s_bot = D(bot * rbot)
        s_all = s_top + s_bot
        assert s_all == D(bot * left) - D((bot - top) * h_top)
        money = s_bot * price
        desc = f"a) Chiều cao nhà kho: ${left}-{rbot}={h_top}\\,\\text{{m}}$; $S_{{\\text{{kho}}}} = {top}\\times {h_top} = {vn_md(s_top)}\\,\\text{{m}}^2$; $S_{{\\text{{sân}}}} = {bot}\\times {rbot} = {vn_md(s_bot)}\\,\\text{{m}}^2$; $S_{{\\text{{đất}}}} = {vn_md(s_all)}\\,\\text{{m}}^2$ (1,0đ). b) Tiền lát gạch = ${vn_md(s_bot)} \\times {fmt_int_md(price)} = {fmt_int_md(int(money))}$ đồng (1,0đ)."
        return s_all, s_bot, money, desc
    elif t == "thang_loi_di":
        top, bot, h, w_path, price = p
        s_all = D((top + bot) * h) / 2
        s_path = D(w_path * h)
        s_rem = s_all - s_path
        money = s_rem * price
        desc = f"a) $S_{{\\text{{vườn}}}} = \\frac{{({top}+{bot})\\times {h}}}{{2}} = {vn_md(s_all)}\\,\\text{{m}}^2$ (1,0đ). b) $S_{{\\text{{lối đi}}}} = {w_path}\\times {h} = {vn_md(s_path)}\\,\\text{{m}}^2$; $S_{{\\text{{trồng cây}}}} = {vn_md(s_rem)}\\,\\text{{m}}^2$; Tiền cây = ${vn_md(s_rem)} \\times {fmt_int_md(price)} = {fmt_int_md(int(money))}$ đồng (1,0đ)."
        return s_all, s_rem, money, desc
    elif t == "hcn_nua_tron":
        L, W, price = p
        r = D(W) / 2
        s_hcn = D(L * W)
        s_semi = r * r * D("3.14") / 2
        s_all = s_hcn + s_semi
        money = s_semi * price
        desc = f"a) $S_{{\\text{{HCN}}}} = {L}\\times {W} = {vn_md(s_hcn)}\\,\\text{{m}}^2$; bán kính $r = {W}:2 = {vn_md(r)}\\,\\text{{m}}$; $S_{{\\text{{nửa tròn}}}} = {vn_md(r)}\\times {vn_md(r)}\\times 3{{,}}14 : 2 = {vn_md(s_semi)}\\,\\text{{m}}^2$; $S_{{\\text{{khu vui chơi}}}} = {vn_md(s_all)}\\,\\text{{m}}^2$ (1,0đ). b) Tiền thảm = ${vn_md(s_semi)} \\times {fmt_int_md(price)} = {fmt_int_md(int(money))}$ đồng (1,0đ)."
        return s_all, s_semi, money, desc
    raise ValueError(t)


# ==================== DỮ LIỆU PHIẾU BÀI GIẢNG (ĐỔI SỐ HOÀN TOÀN) ====================
LECTURE_B2 = [
    {
        "title": "Bài 1 (Hình thang vuông chia hai khu)",
        "type": "thang_vuong",
        "params": (12, 10, 18, 75000),
        "text": r"Mảnh đất hình thang vuông chia thành khu nhà ở và khu sân vườn tam giác \textit{(hình vẽ)}. \textbf{a)} Tính diện tích mảnh đất. \textbf{b)} Trồng cỏ khu sân vườn giá $75\,000$ đ/$\text{m}^2$. Tính số tiền mua cỏ.",
        "tikz": r"\hinhBaiHaiThangVuong{12}{10}{18}{0.48}",
        "lines": 9,
    },
    {
        "title": "Bài 2 (Hình chữ nhật cắt góc tam giác)",
        "type": "hcn_cat_goc",
        "params": (24, 15, 10, 8, 100000),
        "text": r"Khu sân hình chữ nhật có góc tam giác vuông trồng hoa \textit{(hình vẽ)}, phần còn lại lát gạch. \textbf{a)} Tính diện tích phần trồng hoa và phần lát gạch. \textbf{b)} Giá lát gạch $100\,000$ đ/$\text{m}^2$. Tính tiền lát gạch.",
        "tikz": r"\hinhBaiHaiHCNCatGoc{24}{15}{10}{8}{0.48}",
        "lines": 9,
    },
    {
        "title": "Bài 3 (Sân hình chữ nhật có bồn hoa tròn)",
        "type": "hcn_bon_tron",
        "params": (30, 20, 5, 120000),
        "text": r"Sân hình chữ nhật dài $30\,\text{m}$, rộng $20\,\text{m}$, giữa sân có bồn hoa hình tròn bán kính $5\,\text{m}$ \textit{(hình vẽ)}. \textbf{a)} Tính diện tích bồn hoa và phần sân còn lại. \textbf{b)} Trồng hoa kín bồn giá $120\,000$ đ/$\text{m}^2$. Tính tiền trồng hoa.",
        "tikz": r"\hinhBaiHaiHCNBonTron{30}{20}{5}{0.48}",
        "lines": 10,
    },
    {
        "title": "Bài 4 (Mảnh đất hình chữ L cắt ghép)",
        "type": "chu_L",
        "params": (18, 15, 10, 9, 150000),
        "text": r"Mảnh đất hình chữ L chia theo nét đứt thành nhà kho và sân lát gạch \textit{(hình vẽ)}. \textbf{a)} Tính diện tích toàn bộ mảnh đất. \textbf{b)} Tính tiền lát gạch phần sân bên dưới với giá $150\,000$ đ/$\text{m}^2$.",
        "tikz": r"\hinhBaiHaiChuL{18}{15}{10}{9}{0.48}",
        "lines": 10,
    },
    {
        "title": "Bài 5 (Vườn hình thang có lối đi ở giữa)",
        "type": "thang_loi_di",
        "params": (16, 24, 12, 2, 50000),
        "text": r"Khu vườn hình thang đáy bé $16\,\text{m}$, đáy lớn $24\,\text{m}$, cao $12\,\text{m}$, giữa vườn có lối đi rộng $2\,\text{m}$ \textit{(hình vẽ)}. \textbf{a)} Tính diện tích khu vườn. \textbf{b)} Phần còn lại trồng cây giá $50\,000$ đ/$\text{m}^2$. Tính tiền cây.",
        "tikz": r"\hinhBaiHaiThangLoiDi{16}{24}{12}{2}{0.46}",
        "lines": 9,
    },
    {
        "title": "Bài 6 (Sân hình chữ nhật ghép nửa hình tròn)",
        "type": "hcn_nua_tron",
        "params": (25, 12, 200000),
        "text": r"Khu vui chơi gồm sân hình chữ nhật dài $25\,\text{m}$, rộng $12\,\text{m}$ ghép liền sân khấu nửa hình tròn \textit{(hình vẽ)}. \textbf{a)} Tính diện tích khu vui chơi. \textbf{b)} Trải thảm phần sân khấu giá $200\,000$ đ/$\text{m}^2$. Tính tiền thảm.",
        "tikz": r"\hinhBaiHaiHCNNuaTron{25}{12}{0.46}",
        "lines": 9,
    },
]

LECTURE_B4 = [
    ("a)", r"20{,}25 \times 36 - 20{,}25 : 0{,}1 + 20{,}25 \times 74", D("20.25") * 36 - D("20.25") / D("0.1") + D("20.25") * 74, D("2025")),
    ("b)", r"14{,}8 \times 52 + 14{,}8 : 0{,}25 + 14{,}8 \times 44", D("14.8") * 52 + D("14.8") / D("0.25") + D("14.8") * 44, D("1480")),
    ("c)", r"36{,}5 \times 68 - 36{,}5 : 0{,}2 + 36{,}5 \times 37", D("36.5") * 68 - D("36.5") / D("0.2") + D("36.5") * 37, D("3650")),
    ("d)", r"12{,}4 \times 43 + 12{,}4 : 0{,}5 + 12{,}4 \times 55", D("12.4") * 43 + D("12.4") / D("0.5") + D("12.4") * 55, D("1240")),
    ("e)", r"45{,}6 \times 78 - 45{,}6 : 0{,}125 + 45{,}6 \times 30", D("45.6") * 78 - D("45.6") / D("0.125") + D("45.6") * 30, D("4560")),
    ("f)", r"17{,}5 \times 89 + 17{,}5 : 0{,}1 + 17{,}5", D("17.5") * 89 + D("17.5") / D("0.1") + D("17.5"), D("1750")),
]


def verify_all():
    # Kiểm chứng 7 Câu 8 đa dạng
    assert (D("34") * D("3.14") / 2 + D("34")) * 10 == SPECS[0]["q8"]["ans_val"]
    assert (D("40") * 2 + D("20") * D("3.14")) * 5 == SPECS[1]["q8"]["ans_val"]
    assert D("10") * 2 * D("3.14") / 4 + D("20") == SPECS[2]["q8"]["ans_val"]
    assert (D("24") * 2 + D("14") + D("14") * D("3.14") / 2) * 10 == SPECS[3]["q8"]["ans_val"]
    assert (D("10") * D("10") - D("6") * D("6")) * D("3.14") == SPECS[4]["q8"]["ans_val"]
    assert (D("15") * D("3.14") + D("30")) * 10 == SPECS[5]["q8"]["ans_val"]
    assert D("2") * D("10") * D("3.14") == SPECS[6]["q8"]["ans_val"]

    # Kiểm chứng 7 mã đề (B1, B2, B3, B4)
    for s in SPECS:
        a1, b1, a2, b2, a3, b3, a4, b4 = [D(x) for x in s["b1"]]
        q = a4 / b4
        assert q == q.quantize(D("0.1")), f"{s['code']} B1 div not exact 1dp: {q}"

        s_main, s_sub, money, _ = calc_b2(s["b2"])
        assert money == int(money), f"{s['code']} B2 money not integer: {money}"

        ordered = sorted(s["b3"][0], key=lambda it: D(it[1]))
        assert ", ".join(name for name, _ in ordered) == s["b3"][2], f"{s['code']} B3 mismatch!"

        _, base, m1, div_k, m2, exp = s["b4"]
        if div_k.startswith("-"):
            val = D(base) * D(m1) + D(base) / D(div_k[1:]) + D(base) * D(m2)
        else:
            val = D(base) * D(m1) - D(base) / D(div_k) + D(base) * D(m2)
        assert val == D(exp), f"{s['code']} B4 mismatch: {val} vs {exp}"

    # Kiểm chứng Phiếu Bài Giảng (6 bài hình + 6 câu tính thuận tiện)
    for lb in LECTURE_B2:
        _, _, money, _ = calc_b2(lb)
        assert money == int(money), f"Lecture {lb['title']} money not integer: {money}"
    for label, _, val, exp in LECTURE_B4:
        assert val == exp, f"Lecture B4 {label} mismatch: {val} vs {exp}"

    print("ALL 7 EXAM CODES (21 DIVERSE GEOMETRY FIGURES) + LECTURE SHEET PASSED 100%!")


def build_exam_and_md():
    tex = [PREAMBLE_EXAM]
    md = [
        "# ĐÁP ÁN & HƯỚNG DẪN CHẤM — TOÁN 5 - TUẦN 16 (7 MÃ ĐỀ `1601–1607`, ĐA DẠNG HÌNH HỌC + PHIẾU BÀI GIẢNG)\n\n",
        "## I. BẢNG ĐÁP ÁN TRẮC NGHIỆM (4,0 ĐIỂM — 0,5Đ/CÂU)\n\n",
        "| Mã đề | Câu 1 | Câu 2 | Câu 3 | Câu 4 | Câu 5 | Câu 6 | Câu 7 (a; b) | Câu 8 |\n",
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n",
    ]
    md_det = ["\n## II. ĐÁP ÁN CHI TIẾT PHẦN TỰ LUẬN (6,0 ĐIỂM)\n\n"]

    for idx, s in enumerate(SPECS):
        code = s["code"]
        if idx > 0:
            tex.append("\\newpage\n")

        u, t1, t2, t3, ans1 = s["q1"]
        corr1 = f"${u}{{,}}{t1}{t2}{t3}$"
        opts1 = place_option(corr1, [f"${u}{{,}}{t2}{t1}{t3}$", f"${u}{{,}}{t1}{t3}{t2}$", f"${u}{{,}}{t3}{t2}{t1}$"], ans1)

        w2, num2, den2, ans2 = s["q2"]
        corr2 = f"${w2}{{,}}0{num2}$"
        opts2 = place_option(corr2, [f"${w2}{{,}}{num2}$", f"${w2}{{,}}{num2}0$", f"${w2}{{,}}00{num2}$"], ans2)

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

        cards, cond4, corr4_str, ans4 = s["q4"]
        cards_tex = r"\; ;\; ".join(f"\\theSo{{{c}}}" for c in cards + [","])
        opts4 = ["$4$ số", "$6$ số", "$12$ số", "$24$ số"]

        q5 = s["q5"]
        opts5 = q5["opts"]

        n6, d6, ans6 = s["q6"]
        rem6 = d6 - n6
        opts6 = place_option(
            rf"$\dfrac{{{rem6}}}{{{d6}}}$",
            [rf"$\dfrac{{{n6}}}{{{d6}}}$", rf"$\dfrac{{{d6}}}{{{d6}}}$", rf"$\dfrac{{{d6}}}{{{n6}}}$"],
            ans6,
        )

        s7a, a7a, s7b, a7b = s["q7"]
        q8 = s["q8"]

        md.append(f"| **{code}** | {ans1} | {ans2} | {ans3} | {ans4} ({corr4_str}) | {q5['ans']} ({q5['ans_text']}) | {ans6} ($\\frac{{{rem6}}}{{{d6}}}$) | {a7a}; {a7b} | {q8['ans_md']} |\n")

        a1, b1, a2, b2, a3, b3, a4, b4 = s["b1"]
        r1 = D(a1) + D(b1)
        r2 = D(a2) - D(b2)
        r3 = D(a3) * D(b3)
        r4 = D(a4) / D(b4)

        b2_spec = s["b2"]
        _, _, _, b2_desc = calc_b2(b2_spec)
        b3_rows, b3_dir, b3_ans = s["b3"]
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

\noindent\textbf{{Câu 5.}} {q5['prompt']}\par
\vspace{{0.5mm}}
\noindent
\begin{{minipage}}[t]{{0.36\linewidth}}
  \vspace{{0.8mm}}
  \hspace*{{0.4cm}}\textbf{{A.}} {opts5[0]}\par\vspace{{1.5mm}}
  \hspace*{{0.4cm}}\textbf{{B.}} {opts5[1]}\par\vspace{{1.5mm}}
  \hspace*{{0.4cm}}\textbf{{C.}} {opts5[2]}\par\vspace{{1.5mm}}
  \hspace*{{0.4cm}}\textbf{{D.}} {opts5[3]}
\end{{minipage}}%
\begin{{minipage}}[t]{{0.61\linewidth}}
  \vspace{{0pt}}\centering
  {q5['tikz']}
\end{{minipage}}

\vspace{{1.3mm}}

\cauTN{{6}}{{Người ta mở vòi nước chảy vào một bể không có nước. Sau $1$ giờ, vòi đã chảy được $\dfrac{{{n6}}}{{{d6}}}$ bể nước. Phân số chỉ phần bể chưa có nước là:}}{{{opts6[0]}}}{{{opts6[1]}}}{{{opts6[2]}}}{{{opts6[3]}}}

\vspace{{0.4mm}}
\noindent\textbf{{Câu 7.}} Đúng ghi \textbf{{Đ}}, sai ghi \textbf{{S}} vào ô trống:\par
\vspace{{1.2mm}}
\noindent\hspace*{{0.4cm}}%
\makebox[9.2cm][l]{{\textbf{{a)}} ${s7a}$\;\; \oTrong}}%
\textbf{{b)}} ${s7b}$\;\; \oTrong\par

\vspace{{1.6mm}}
\noindent\textbf{{Câu 8.}} Điền vào chỗ chấm:\par
\vspace{{0.5mm}}
\noindent
\begin{{minipage}}[t]{{0.63\linewidth}}
  \vspace{{0pt}}
  {q8['prompt']}\par\vspace{{1.0mm}}
  \noindent\makebox[4.8cm]{{\dotfill}}\,${q8['unit']}$.
\end{{minipage}}\hfill
\begin{{minipage}}[t]{{0.35\linewidth}}
  \vspace{{-1mm}}\centering
  {q8['tikz']}
\end{{minipage}}

\vspace{{1.4mm}}
\noindent\textbf{{\large II. TỰ LUẬN (6,0 điểm)}}\par
\vspace{{0.6mm}}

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

\khungBaiTap{{%
  \noindent
  \begin{{minipage}}[t]{{0.60\linewidth}}
    \vspace{{0pt}}
    \textbf{{Bài 2 (2,0 điểm).}} {b2_spec['intro']}\par\vspace{{0.4mm}}
    \textbf{{a)}} {b2_spec['prompt_a']}\par\vspace{{0.3mm}}
    \textbf{{b)}} {b2_spec['prompt_b']}\par
    \vspace{{0.5mm}}
    \noindent\textit{{Bài giải:}}
  \end{{minipage}}\hfill
  \begin{{minipage}}[t]{{0.38\linewidth}}
    \vspace{{0pt}}\centering
    {b2_spec['tikz']}
  \end{{minipage}}
  \vspace{{0.2mm}}
  \dongke{{{b2_spec['lines']}}}
}}

\vspace{{1.2mm}}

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

\khungBaiTap{{%
  \textbf{{Bài 4 (1,0 điểm). Tính bằng cách thuận tiện:}}\quad ${b4_tex}$\par\vspace{{0.3mm}}
  \noindent\textit{{Bài làm:}}
  \dongke{{8}}
}}
''')

        md_det.append(f"### MÃ ĐỀ {code}\n")
        md_det.append(f"- **Bài 1 (2,0đ):** a) `{vn_md(r1)}`; b) `{vn_md(r2)}`; c) `{vn_md(r3)}`; d) `{vn_md(r4)}`.\n")
        md_det.append(f"- **Bài 2 (2,0đ):** {b2_desc}\n")
        md_det.append(f"- **Bài 3 (1,0đ):** Thứ tự từ {b3_dir}: **{b3_ans}**.\n")
        md_det.append(f"- **Bài 4 (1,0đ):** Kết quả = **`{b4_ans}`**.\n\n")

    tex.append("\n\\end{document}\n")

    # Phụ lục đáp án Phiếu Bài Giảng
    md_det.append("## III. ĐÁP ÁN PHIẾU BÀI GIẢNG (`BAI_GIANG_BAI2_BAI4.pdf` — ĐỔI SỐ HOÀN TOÀN)\n\n")
    md_det.append("### A. Tổng hợp 6 dạng Bài 2 (Hình học thực tế)\n")
    for lb in LECTURE_B2:
        _, _, _, desc = calc_b2(lb)
        md_det.append(f"- **{lb['title']}:** {desc}\n")
    md_det.append("\n### B. Tổng hợp 6 câu Bài 4 (Tính bằng cách thuận tiện)\n")
    for label, expr, _, exp in LECTURE_B4:
        md_det.append(f"- **{label}** `${expr}$` = **`{vn_md(exp)}`**.\n")

    return "".join(tex), "".join(md) + "".join(md_det)


def build_lecture_tex():
    b = LECTURE_B2
    c = LECTURE_B4
    return r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.50cm, bottom=0.95cm, footskip=0.45cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage{fancyhdr}
\usetikzlibrary{calc,arrows.meta}
\DeclareUnicodeCharacter{00B2}{\ensuremath{^2}}
\DeclareUnicodeCharacter{00B3}{\ensuremath{^3}}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{3.5pt}
\setlength{\fboxrule}{0.55pt}
\renewcommand{\arraystretch}{1.05}

\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=17.2pt%
  \vspace{0.3mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!55}\dotfill}\par%
  }%
  \vspace{0.2mm}%
  \endgroup%
}
''' + PREAMBLE_COMMON_TIKZ + rf'''
\begin{{document}}
\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{PHIẾU BÀI GIẢNG TOÁN 5 - TUẦN 16 (BÀI 2 \& BÀI 4)}}}}
\fontsize{{9.8pt}}{{12.8pt}}\selectfont

% ==================== TRANG 1: 4 DẠNG BÀI 2 (HÌNH HỌC THỰC TẾ) ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\rule[-2.2mm]{{0pt}}{{7.2mm}}\textbf{{PHIẾU BÀI GIẢNG -- TỔNG HỢP BÀI 2 (HÌNH HỌC) \& BÀI 4 (TÍNH THUẬN TIỆN)}} & \textbf{{Trang 1/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.0mm}}

\noindent\fbox{{%
  \parbox{{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}}{{%
    \textbf{{Công thức trọng tâm:}}\;
    $S_{{\text{{HCN}}}} = a \times b$;\;
    $S_{{\text{{tam giác}}}} = \dfrac{{a \times h}}{{2}}$;\;
    $S_{{\text{{hình thang}}}} = \dfrac{{(a+b)\times h}}{{2}}$;\;
    $S_{{\text{{tròn}}}} = r \times r \times 3{{,}}14$.
  }}%
}}

\vspace{{1.2mm}}

% HÀNG 1: BÀI 1 & BÀI 2
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\vspace{{0.3mm}}
\textbf{{{b[0]['title']}.}} {b[0]['text']}\par\vspace{{0.8mm}}
\centering {b[0]['tikz']}\par\vspace{{0.3mm}}
\raggedright\textit{{Bài giải:}}\dongke{{{b[0]['lines']}}} &
\vspace{{0.3mm}}
\textbf{{{b[1]['title']}.}} {b[1]['text']}\par\vspace{{0.8mm}}
\centering {b[1]['tikz']}\par\vspace{{0.3mm}}
\raggedright\textit{{Bài giải:}}\dongke{{{b[1]['lines']}}} \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

% HÀNG 2: BÀI 3 & BÀI 4
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\vspace{{0.3mm}}
\textbf{{{b[2]['title']}.}} {b[2]['text']}\par\vspace{{0.8mm}}
\centering {b[2]['tikz']}\par\vspace{{0.3mm}}
\raggedright\textit{{Bài giải:}}\dongke{{{b[2]['lines']}}} &
\vspace{{0.3mm}}
\textbf{{{b[3]['title']}.}} {b[3]['text']}\par\vspace{{0.8mm}}
\centering {b[3]['tikz']}\par\vspace{{0.3mm}}
\raggedright\textit{{Bài giải:}}\dongke{{{b[3]['lines']}}} \tabularnewline
\hline
\end{{tabularx}}

\newpage

% ==================== TRANG 2: TIẾP 2 DẠNG BÀI 2 + 6 CÂU BÀI 4 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\rule[-2.2mm]{{0pt}}{{7.2mm}}\textbf{{PHIẾU BÀI GIẢNG -- TỔNG HỢP BÀI 2 (HÌNH HỌC) \& BÀI 4 (TÍNH THUẬN TIỆN)}} & \textbf{{Trang 2/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

% HÀNG 3: BÀI 5 & BÀI 6 (HÌNH HỌC)
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\vspace{{0.3mm}}
\textbf{{{b[4]['title']}.}} {b[4]['text']}\par\vspace{{0.8mm}}
\centering {b[4]['tikz']}\par\vspace{{0.3mm}}
\raggedright\textit{{Bài giải:}}\dongke{{{b[4]['lines']}}} &
\vspace{{0.3mm}}
\textbf{{{b[5]['title']}.}} {b[5]['text']}\par\vspace{{0.8mm}}
\centering {b[5]['tikz']}\par\vspace{{0.3mm}}
\raggedright\textit{{Bài giải:}}\dongke{{{b[5]['lines']}}} \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.6mm}}

\noindent\fbox{{%
  \parbox{{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}}{{%
    \textbf{{Mẹo tính nhanh Bài 4:}}\;
    $a : 0{{,}}5 = a \times 2$;\;
    $a : 0{{,}}25 = a \times 4$;\;
    $a : 0{{,}}2 = a \times 5$;\;
    $a : 0{{,}}1 = a \times 10$;\;
    $a : 0{{,}}125 = a \times 8$.
  }}%
}}

\vspace{{1.2mm}}

\noindent\textbf{{\normalsize TỔNG HỢP BÀI 4: TÍNH BẰNG CÁCH THUẬN TIỆN (6 DẠNG TRỌNG TÂM)}}\par\vspace{{0.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\vspace{{0.3mm}}\textbf{{{c[0][0]}}} ${c[0][1]}$\par\dongke{{5}} &
\vspace{{0.3mm}}\textbf{{{c[1][0]}}} ${c[1][1]}$\par\dongke{{5}} \tabularnewline
\hline
\vspace{{0.3mm}}\textbf{{{c[2][0]}}} ${c[2][1]}$\par\dongke{{5}} &
\vspace{{0.3mm}}\textbf{{{c[3][0]}}} ${c[3][1]}$\par\dongke{{5}} \tabularnewline
\hline
\vspace{{0.3mm}}\textbf{{{c[4][0]}}} ${c[4][1]}$\par\dongke{{5}} &
\vspace{{0.3mm}}\textbf{{{c[5][0]}}} ${c[5][1]}$\par\dongke{{5}} \tabularnewline
\hline
\end{{tabularx}}

\end{{document}}
'''


def compile_tex(filename, expected_pages, preview_prefix, preview_indices):
    tex_path = os.path.join(BASE_DIR, filename)
    pdf_path = tex_path[:-4] + ".pdf"
    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", filename],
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
    print(f"{filename[:-4]}.pdf => {n} pages (expected {expected_pages})")
    brain = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"
    for i in preview_indices:
        if i < n:
            d[i].get_pixmap(dpi=135).save(os.path.join(brain, f"{preview_prefix}_p{i+1}.png"))
    d.close()
    assert n == expected_pages, f"Expected {expected_pages} pages for {filename}, got {n}!"


if __name__ == "__main__":
    verify_all()
    tex_str, md_str = build_exam_and_md()
    open(os.path.join(BASE_DIR, "Phieu_Bai_Tap_Tuan_16_Toan5.tex"), "w", encoding="utf-8").write(tex_str)
    open(os.path.join(BASE_DIR, "DAP_AN_VA_THANG_DIEM.md"), "w", encoding="utf-8").write(md_str)
    open(os.path.join(BASE_DIR, "BAI_GIANG_BAI2_BAI4.tex"), "w", encoding="utf-8").write(build_lecture_tex())

    # Biên dịch & render preview các mã đề đa dạng + 2 trang phiếu bài giảng
    compile_tex("Phieu_Bai_Tap_Tuan_16_Toan5.tex", 14, "t16_lop5_div", [2, 3, 6, 7, 8, 9, 12, 13])
    compile_tex("BAI_GIANG_BAI2_BAI4.tex", 2, "t16_lop5_bg", [0, 1])
    print("ALL COMPILED AND PREVIEWED SUCCESSFULLY!")
