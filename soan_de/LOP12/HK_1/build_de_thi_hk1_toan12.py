# -*- coding: utf-8 -*-
import os
import shutil
import subprocess
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

EXAM_PREAMBLE = r'''\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{tkz-tab}
\usepackage{xcolor}
\usepackage[top=1.15cm, bottom=1.25cm, left=1.35cm, right=1.35cm]{geometry}

\setlength{\parskip}{2pt}
\setlength{\parindent}{0pt}
\pagestyle{empty}

% Lệnh định dạng 4 phương án trên 1 dòng
\newcommand{\bonpa}[4]{%
  \par\vspace{0.5mm}\noindent
  \begin{tabularx}{\linewidth}{@{}XXXX@{}}
    \textbf{A.} #1 & \textbf{B.} #2 & \textbf{C.} #3 & \textbf{D.} #4
  \end{tabularx}\par\vspace{1.2mm}
}
% Lệnh định dạng 4 phương án trên 2 dòng
\newcommand{\haipa}[4]{%
  \par\vspace{0.5mm}\noindent
  \begin{tabularx}{\linewidth}{@{}XX@{}}
    \textbf{A.} #1 & \textbf{B.} #2 \\[1pt]
    \textbf{C.} #3 & \textbf{D.} #4
  \end{tabularx}\par\vspace{1.2mm}
}
% Lệnh tạo bảng Đúng/Sai 4 mệnh đề
\newcommand{\bangDS}[4]{%
  \par\vspace{1.0mm}\noindent
  {\renewcommand{\arraystretch}{1.14}
  \begin{tabularx}{\linewidth}{|X|c|c|}
    \hline
    \textbf{Mệnh đề} & \textbf{Đúng} & \textbf{Sai} \\
    \hline
    \textbf{a)} #1 & & \\
    \hline
    \textbf{b)} #2 & & \\
    \hline
    \textbf{c)} #3 & & \\
    \hline
    \textbf{d)} #4 & & \\
    \hline
  \end{tabularx}}\par\vspace{1.8mm}
}
% Khung điền đáp số Phần III
\newcommand{\oDapSo}{\hfill\textit{Đáp số:} \fbox{\rule[-1.4mm]{0pt}{5.6mm}\hspace{2.2cm}}}

\begin{document}
'''

def header_p1(code):
    return rf'''% ==================== MÃ ĐỀ {code} -- TRANG 1/4 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}X c@{{}}}}
\textbf{{TRUNG TÂM TOÁN THẦY LĨNH}} & \textbf{{ĐỀ KIỂM TRA CUỐI HỌC KÌ I -- NĂM HỌC 2026 -- 2027}} \\
\textit{{Ôn thi Tốt nghiệp THPT Quốc gia}} & \textbf{{MÔN: TOÁN -- LỚP 12}} \\
\textit{{(Đề thi gồm 04 trang)}} & \textit{{Thời gian làm bài: 90 phút (không kể thời gian phát đề)}} \\
\end{{tabularx}}
\vspace{{0.8mm}}\hrule\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}X r@{{}}}}
Họ và tên thí sinh: \dotfill \quad Số báo danh: \makebox[2.2cm]{{\dotfill}} & \fbox{{\textbf{{MÃ ĐỀ: {code}}}}}
\end{{tabularx}}

\vspace{{1.5mm}}
\noindent
{{\renewcommand{{\arraystretch}}{{1.08}}\footnotesize
\begin{{tabularx}}{{\linewidth}}{{|c|*{{12}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\textbf{{P.I}} & \textbf{{1}} & \textbf{{2}} & \textbf{{3}} & \textbf{{4}} & \textbf{{5}} & \textbf{{6}} & \textbf{{7}} & \textbf{{8}} & \textbf{{9}} & \textbf{{10}} & \textbf{{11}} & \textbf{{12}} \\
\hline
\rule[-1.0mm]{{0pt}}{{4.6mm}}\textbf{{Chọn}} & & & & & & & & & & & & \\
\hline
\end{{tabularx}}
\vspace{{0.8mm}}
\begin{{tabularx}}{{\linewidth}}{{|c|*{{4}}{{>{{\centering\arraybackslash}}X|}}|c|*{{4}}{{>{{\centering\arraybackslash}}X|}}|c|*{{6}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\textbf{{P.II}} & \textbf{{1a}} & \textbf{{1b}} & \textbf{{1c}} & \textbf{{1d}} & \textbf{{2}} & \textbf{{2a}} & \textbf{{2b}} & \textbf{{2c}} & \textbf{{2d}} & \textbf{{P.III}} & \textbf{{1}} & \textbf{{2}} & \textbf{{3}} & \textbf{{4}} & \textbf{{5}} & \textbf{{6}} \\
\hline
\rule[-1.0mm]{{0pt}}{{4.6mm}}\textbf{{Đ/S}} & & & & & \textbf{{3}} & \textbf{{3a}} & \textbf{{3b}} & \textbf{{3c}} & \textbf{{3d}} & \textbf{{Đ/S}} & & & & & & \\
\hline
\textbf{{4}} & \textbf{{4a}} & \textbf{{4b}} & \textbf{{4c}} & \textbf{{4d}} & \textbf{{Đ/S}} & & & & & \multicolumn{{7}}{{c|}}{{\textit{{Ghi kết quả Phần III vào ô phía trên}}}} \\
\hline
\end{{tabularx}}}}
'''

def answer_grid_p1(code):
    return rf'''% ==================== MÃ ĐỀ {code} -- TRANG 1/4 ====================
\noindent
\begin{{tabular*}}{{\linewidth}}{{@{{\extracolsep{{\fill}}}}cc@{{}}}}
\textbf{{TRUNG TÂM TOÁN THẦY LĨNH}} & \textbf{{ĐỀ KIỂM TRA CUỐI HỌC KÌ I -- NĂM HỌC 2026 -- 2027}} \\
\textit{{Luyện thi Tốt nghiệp THPT Quốc gia}} & \textbf{{MÔN: TOÁN -- LỚP 12}} \\
\textit{{(Đề thi gồm 04 trang)}} & \textit{{Thời gian làm bài: 90 phút (không kể thời gian phát đề)}} \\
\end{{tabular*}}
\vspace{{0.8mm}}\hrule\vspace{{1.4mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}X r@{{}}}}
Họ và tên thí sinh: \dotfill \quad Số báo danh: \makebox[2.3cm]{{\dotfill}} & \fbox{{\textbf{{MÃ ĐỀ: {code}}}}}
\end{{tabularx}}

\vspace{{1.5mm}}
\noindent
{{\renewcommand{{\arraystretch}}{{1.08}}\footnotesize
\begin{{tabularx}}{{\linewidth}}{{|c|*{{12}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\textbf{{Phần I}} & \textbf{{1}} & \textbf{{2}} & \textbf{{3}} & \textbf{{4}} & \textbf{{5}} & \textbf{{6}} & \textbf{{7}} & \textbf{{8}} & \textbf{{9}} & \textbf{{10}} & \textbf{{11}} & \textbf{{12}} \\
\hline
\rule[-1.2mm]{{0pt}}{{4.8mm}}\textbf{{Chọn}} & & & & & & & & & & & & \\
\hline
\end{{tabularx}}
\vspace{{0.6mm}}
\begin{{tabularx}}{{\linewidth}}{{|c|*{{8}}{{>{{\centering\arraybackslash}}X|}}|c|*{{8}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\textbf{{Phần II}} & \textbf{{1a}} & \textbf{{1b}} & \textbf{{1c}} & \textbf{{1d}} & \textbf{{2a}} & \textbf{{2b}} & \textbf{{2c}} & \textbf{{2d}} & \textbf{{Phần II}} & \textbf{{3a}} & \textbf{{3b}} & \textbf{{3c}} & \textbf{{3d}} & \textbf{{4a}} & \textbf{{4b}} & \textbf{{4c}} & \textbf{{4d}} \\
\hline
\rule[-1.2mm]{{0pt}}{{4.8mm}}\textbf{{Đ/S}} & & & & & & & & & \textbf{{Đ/S}} & & & & & & & & \\
\hline
\end{{tabularx}}
\vspace{{0.6mm}}
\begin{{tabularx}}{{\linewidth}}{{|c|*{{6}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\textbf{{Phần III}} & \textbf{{Câu 1}} & \textbf{{Câu 2}} & \textbf{{Câu 3}} & \textbf{{Câu 4}} & \textbf{{Câu 5}} & \textbf{{Câu 6}} \\
\hline
\rule[-1.2mm]{{0pt}}{{5.0mm}}\textbf{{Đáp số}} & & & & & & \\
\hline
\end{{tabularx}}}}
\vspace{{2.0mm}}
'''

def header_next(code, page_no):
    return rf'''\noindent
\begin{{tabular*}}{{\linewidth}}{{@{{\extracolsep{{\fill}}}}lr@{{}}}}
\textbf{{TOÁN 12 -- ĐỀ KIỂM TRA CUỐI HỌC KÌ I}} & \textbf{{Mã đề: {code} -- Trang {page_no}/4}} \\
\end{{tabular*}}
\vspace{{0.5mm}}\hrule\vspace{{2.0mm}}
'''

def footer_page(code, page_no):
    return rf'''\vfill
\begin{{center}}
\footnotesize \textit{{Trang {page_no}/4 -- Mã đề {code}}}
\end{{center}}
\newpage
'''

# ============================ MÃ ĐỀ 101 ============================
MA_101_TEX = answer_grid_p1("101") + r'''
\noindent\textbf{\large PHẦN I. Câu trắc nghiệm nhiều phương án lựa chọn (3,0 điểm).}
\textit{Thí sinh trả lời từ câu 1 đến câu 12. Mỗi câu hỏi thí sinh chỉ chọn một phương án.}

\vspace{1.5mm}
\noindent
\begin{minipage}[c]{0.63\linewidth}
\textbf{Câu 1.} Cho hàm số $y = f(x)$ có đồ thị như hình vẽ bên. Hàm số đã cho đạt cực đại tại điểm nào dưới đây?
\vspace{1.5mm}
\begin{tabularx}{\linewidth}{@{}XX@{}}
  \textbf{A.} $x = 1$. & \textbf{B.} $x = 2$. \\[2pt]
  \textbf{C.} $x = -1$. & \textbf{D.} $x = 0$.
\end{tabularx}
\end{minipage}\hfill
\begin{minipage}[c]{0.35\linewidth}
\centering
\begin{tikzpicture}[scale=0.66, font=\footnotesize, >=stealth]
  \draw[->] (-2.4,0) -- (2.4,0) node[below] {$x$};
  \draw[->] (0,-2.6) -- (0,2.7) node[left] {$y$};
  \node[above right=0.5pt] at (0,0) {$O$};
  \draw[dashed] (-1,0) node[below] {$-1$} -- (-1,2) -- (0,2) node[right] {$2$};
  \draw[dashed] (1,0) node[above] {$1$} -- (1,-2) -- (0,-2) node[left] {$-2$};
  \draw[thick, blue!80!black, smooth, samples=80, domain=-1.88:1.88] plot (\x, {(\x)^3 - 3*(\x)});
  \filldraw[blue!80!black] (-1,2) circle (1.6pt) (1,-2) circle (1.6pt);
\end{tikzpicture}
\end{minipage}

\vspace{1.5mm}
\textbf{Câu 2.} Cho hàm số $y = f(x)$ có bảng biến thiên như sau:
\vspace{0.5mm}
\begin{center}
\begin{tikzpicture}[scale=0.78, font=\footnotesize]
  \tkzTabInit[lgt=1.1, espcl=2.2]{$x$/0.65, $y'$/0.65, $y$/1.5}{$-\infty$, $0$, $1$, $+\infty$}
  \tkzTabLine{, -, d, -, $0$, +, }
  \tkzTabVar{+/$+\infty$, -D+/$-\infty$/$+\infty$, -/$-2$, +/$+\infty$}
\end{tikzpicture}
\end{center}
\vspace{-1.0mm}
Khẳng định nào sau đây \textbf{sai}?
\haipa{Hàm số đồng biến trên khoảng $(1; +\infty)$.}{Hàm số nghịch biến trên khoảng $(0; 1)$.}{Hàm số nghịch biến trên khoảng $(-\infty; 0)$.}{Hàm số nghịch biến trên khoảng $(-\infty; 1)$.}

\textbf{Câu 3.} Cho mẫu số liệu ghép nhóm có tứ phân vị thứ nhất $Q_1 = 4$ và tứ phân vị thứ ba $Q_3 = 9$. Khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu đó là
\bonpa{$\Delta_Q = 5$.}{$\Delta_Q = 13$.}{$\Delta_Q = 4$.}{$\Delta_Q = 9$.}

\textbf{Câu 4.} Cho hình lập phương $ABCD.A'B'C'D'$. Có bao nhiêu vectơ khác vectơ-không có điểm đầu và điểm cuối là các đỉnh của hình lập phương và bằng vectơ $\overrightarrow{AB}$?
\bonpa{$1$.}{$2$.}{$3$.}{$4$.}

\textbf{Câu 5.} Trong không gian $Oxyz$, cho điểm $M(1; 2; -3)$. Điểm đối xứng của $M$ qua mặt phẳng $(Oyz)$ có tọa độ là
\bonpa{$(1; -2; 3)$.}{$(-1; 2; -3)$.}{$(-1; -2; 3)$.}{$(1; 2; 3)$.}

\textbf{Câu 6.} Tọa độ tâm đối xứng $I$ của đồ thị hàm số $y = \dfrac{x + 2}{x + 1}$ là
\bonpa{$I(-1; 1)$.}{$I(1; 1)$.}{$I(1; -1)$.}{$I(-2; 1)$.}
''' + footer_page("101", 1) + header_next("101", 2) + r'''
\textbf{Câu 7.} Phương trình đường tiệm cận xiên của đồ thị hàm số $y = \dfrac{x^2 + 2x - 3}{x - 2}$ là
\bonpa{$y = x + 2$.}{$y = x + 4$.}{$y = x - 4$.}{$y = 2x + 1$.}

\textbf{Câu 8.} Trong không gian $Oxyz$, cho hai vectơ $\vec{u} = (1; a; 2)$ và $\vec{v} = (-3; 9; b)$ cùng phương với nhau. Giá trị của biểu thức $a + b$ bằng
\bonpa{$9$.}{$-3$.}{$-6$.}{$-9$.}

\textbf{Câu 9.} Giá trị lớn nhất của hàm số $y = x + e^{2x}$ trên đoạn $[0; 1]$ bằng
\bonpa{$1$.}{$e^2$.}{$1 + e^2$.}{$2 + e^2$.}

\textbf{Câu 10.} Trong không gian $Oxyz$, cho ba điểm $M(1; 1; 1)$, $N(2; 3; 4)$, $P(7; 7; 5)$. Tọa độ điểm $Q$ để tứ giác $MNPQ$ là hình bình hành là
\bonpa{$Q(6; 5; 2)$.}{$Q(6; -5; 2)$.}{$Q(-6; 5; 2)$.}{$Q(8; 9; 8)$.}

\textbf{Câu 11.} Khảo sát chiều cao (đơn vị: mét) của $135$ cây ăn quả trong một nông trại, ta thu được bảng tần số ghép nhóm sau:\par
\vspace{0.8mm}\noindent
{\renewcommand{\arraystretch}{1.12}
\begin{tabularx}{\linewidth}{|l|*{5}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Chiều cao (m)} & $[2; 2{,}4)$ & $[2{,}4; 2{,}8)$ & $[2{,}8; 3{,}2)$ & $[3{,}2; 3{,}6)$ & $[3{,}6; 4)$ \\
\hline
\textbf{Số cây} & $10$ & $25$ & $47$ & $33$ & $20$ \\
\hline
\end{tabularx}}\par\vspace{0.8mm}
Khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu ghép nhóm trên (làm tròn đến hàng phần trăm) là
\bonpa{$0{,}58$.}{$0{,}65$.}{$0{,}55$.}{$0{,}72$.}

\textbf{Câu 12.} Số lượng vi khuẩn của một mẻ nuôi cấy sau $t$ phút ($0 \le t \le 30$) được xác định bởi hàm số $N(t) = -t^3 + 30t^2 + 1000$. Sau bao nhiêu phút kể từ lúc bắt đầu nuôi cấy thì số lượng vi khuẩn đạt giá trị lớn nhất?
\bonpa{$10\text{ phút}$.}{$15\text{ phút}$.}{$30\text{ phút}$.}{$20\text{ phút}$.}

\vspace{2.5mm}
\noindent\textbf{\large PHẦN II. Câu trắc nghiệm đúng sai (4,0 điểm).}
\textit{Thí sinh trả lời từ câu 1 đến câu 4. Trong mỗi ý a), b), c), d) ở mỗi câu, thí sinh chọn đúng hoặc sai.}

\vspace{1.5mm}
\noindent
\begin{minipage}[c]{0.60\linewidth}
\textbf{Câu 1.} Cho hàm số $y = \dfrac{ax + 2}{cx + b}$ ($a, b, c \in \mathbb{R}, c \ne 0$) có đồ thị như hình vẽ bên. Xét tính đúng sai của các mệnh đề sau:
\vspace{1.2mm}
{\renewcommand{\arraystretch}{1.15}
\begin{tabularx}{\linewidth}{|X|c|c|}
  \hline
  \textbf{Mệnh đề} & \textbf{Đ} & \textbf{S} \\
  \hline
  \textbf{a)} Các hệ số thỏa mãn $ab > 0$. & & \\
  \hline
  \textbf{b)} Các hệ số thỏa mãn $ac > 0$. & & \\
  \hline
  \textbf{c)} Các hệ số thỏa mãn $bc > 0$. & & \\
  \hline
  \textbf{d)} Tổng các hệ số $a + b + c = 0$. & & \\
  \hline
\end{tabularx}}
\end{minipage}\hfill
\begin{minipage}[c]{0.38\linewidth}
\centering
\begin{tikzpicture}[scale=0.56, font=\footnotesize, >=stealth]
  \draw[->] (-3.4,0) -- (4.6,0) node[below] {$x$};
  \draw[->] (0,-2.8) -- (0,4.2) node[left] {$y$};
  \node[below left] at (0,0) {$O$};
  \draw[dashed] (2,-2.8) -- (2,4.2);
  \draw[dashed] (-3.4,1) -- (4.6,1);
  \node[below right] at (2,0) {$2$};
  \node[above left] at (0,1) {$1$};
  \node[below left] at (-2,0) {$-2$};
  \node[left] at (0,-1) {$-1$};
  \draw[thick, blue!80!black, smooth, samples=80, domain=-3.3:0.95] plot (\x, {((\x) + 2)/((\x) - 2)});
  \draw[thick, blue!80!black, smooth, samples=80, domain=3.25:4.5] plot (\x, {((\x) + 2)/((\x) - 2)});
  \filldraw[blue!80!black] (-2,0) circle (1.7pt) (0,-1) circle (1.7pt);
\end{tikzpicture}
\end{minipage}

\vspace{2.5mm}
\textbf{Câu 2.} Cho hàm số $f(x) = \dfrac{x^2 - x + 1}{x - 1}$. Xét tính đúng sai của các mệnh đề sau:
\bangDS
{Đạo hàm của hàm số là $f'(x) = \dfrac{x^2 - 2x}{(x - 1)^2}$ với mọi $x \ne 1$.}
{Đồ thị hàm số đã cho có tất cả $3$ đường tiệm cận.}
{Không tồn tại giá trị lớn nhất của hàm số trên khoảng $(1; +\infty)$.}
{Giá trị nhỏ nhất của hàm số trên khoảng $(1; +\infty)$ bằng $3$.}
''' + footer_page("101", 2) + header_next("101", 3) + r'''
\textbf{Câu 3.} Trong không gian $Oxyz$, cho ba điểm $A(-2; 3; 1)$, $B(2; 1; 0)$ và $C(-3; -1; 1)$. Xét tính đúng sai của các mệnh đề sau:
\bangDS
{Tọa độ trọng tâm của tam giác $ABC$ là $G\left(-1; 1; \dfrac{2}{3}\right)$.}
{Hình chiếu vuông góc của điểm $A$ lên mặt phẳng $(Oxy)$ là $A'(-2; 3; 0)$.}
{Tọa độ điểm $M$ thuộc trục $Oz$ cách đều hai điểm $B$ và $C$ là $M\left(0; 0; \dfrac{1}{2}\right)$.}
{Điểm $D(m; n; p)$ thỏa mãn tứ giác $ABCD$ là hình thang có đáy $AD$ và diện tích bằng $3$ lần diện tích tam giác $ABC$ có $m + n + p = -10$.}

\vspace{1.5mm}
\textbf{Câu 4.} Trong không gian $Oxyz$ (đơn vị trên mỗi trục tọa độ là ki-lô-mét), trạm kiểm soát không lưu đặt tại gốc tọa độ $O(0; 0; 0)$, mặt phẳng $(Oxy)$ trùng với mặt đất. Tại thời điểm $8\text{ giờ}$, một máy bay đang ở vị trí $A(50; 120; 4)$ và bay thẳng đều với vectơ vận tốc $\vec{v} = (300; 400; 3)$ ($\text{km/h}$). Xét tính đúng sai của các mệnh đề sau:
\bangDS
{Tại thời điểm $8\text{ giờ}$, khoảng cách từ máy bay đến trạm không lưu $O$ (làm tròn đến hàng đơn vị) bằng $130\text{ km}$.}
{Tại thời điểm $9\text{ giờ}$, độ cao của máy bay so với mặt đất bằng $8\text{ km}$.}
{Tại thời điểm $10\text{ giờ}$, khoảng cách từ máy bay đến tháp truyền hình $F(1250; 1020; 0)$ bằng $700\text{ km}$.}
{Ngay khi đạt độ cao $10\text{ km}$, máy bay chuyển hướng bay thẳng đều với vectơ vận tốc mới $\vec{v}_2 = (400; 300; -5)$ ($\text{km/h}$) và đáp xuống sân bay tại vị trí $B(1450; 1520; 0)$.}

\vspace{3.0mm}
\noindent\textbf{\large PHẦN III. Câu trắc nghiệm trả lời ngắn (3,0 điểm).}
\textit{Thí sinh trả lời từ câu 1 đến câu 6. Mỗi câu trả lời đúng được 0,5 điểm.}

\vspace{2.0mm}
\textbf{Câu 1.} Khảo sát năng suất lúa (đơn vị: tấn/ha) của $25$ thửa ruộng tại một hợp tác xã, ta thu được bảng tần số ghép nhóm như sau:\par
\vspace{1.0mm}\noindent
{\renewcommand{\arraystretch}{1.15}
\begin{tabularx}{\linewidth}{|l|*{6}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Năng suất (tấn/ha)} & $[5{,}0; 5{,}2)$ & $[5{,}2; 5{,}4)$ & $[5{,}4; 5{,}6)$ & $[5{,}6; 5{,}8)$ & $[5{,}8; 6{,}0)$ & $[6{,}0; 6{,}2)$ \\
\hline
\textbf{Số thửa ruộng} & $3$ & $4$ & $6$ & $5$ & $5$ & $2$ \\
\hline
\end{tabularx}}\par\vspace{1.2mm}
Tính độ lệch chuẩn $s$ của mẫu số liệu ghép nhóm trên (làm tròn kết quả đến hàng phần trăm).\par\vspace{1.5mm}
\oDapSo

\vspace{4.0mm}
\textbf{Câu 2.} Có bao nhiêu giá trị nguyên không âm của tham số $m$ để hàm số
\[
f(x) = \dfrac{x^2 + 5x + m + 6}{x + 2}
\]
đồng biến trên khoảng $(1; +\infty)$?\par\vspace{1.5mm}
\oDapSo
''' + footer_page("101", 3) + header_next("101", 4) + r'''
\noindent
\begin{minipage}[c]{0.58\linewidth}
\textbf{Câu 3.} Một phòng triển lãm có dạng hình hộp chữ nhật kích thước $4\text{ m} \times 7\text{ m} \times 4\text{ m}$ được gắn hệ trục tọa độ $Oxyz$ như hình vẽ bên (đơn vị trên mỗi trục là mét). Người ta lắp camera thứ nhất tại tâm trần nhà $M(2; 3{,}5; 4)$ và camera thứ hai tại trung điểm mép góc tường $N(0; 0; 2)$. Tính khoảng cách $MN$ giữa hai chiếc camera đó (đơn vị: mét).
\end{minipage}\hfill
\begin{minipage}[c]{0.40\linewidth}
\centering
\begin{tikzpicture}[scale=0.62, font=\footnotesize, >=stealth]
  \draw[->] (0,0) -- (-2.3,-1.5) node[below left] {$x$};
  \draw[->] (0,0) -- (5.5,0) node[below] {$y$};
  \draw[->] (0,0) -- (0,4.2) node[left] {$z$};
  \node[below left] at (0,0) {$O$};
  \coordinate (O) at (0,0);
  \coordinate (X) at (-1.7,-1.1);
  \coordinate (Y) at (4.3,0);
  \coordinate (XY) at (2.6,-1.1);
  \coordinate (Z) at (0,3.2);
  \coordinate (XZ) at (-1.7,2.1);
  \coordinate (YZ) at (4.3,3.2);
  \coordinate (XYZ) at (2.6,2.1);
  \draw[thick] (X) -- (XY) -- (Y);
  \draw[thick] (XZ) -- (XYZ) -- (YZ) -- (Z) -- cycle;
  \draw[thick] (X) -- (XZ) (XY) -- (XYZ) (Y) -- (YZ);
  \draw[dashed] (O) -- (X) (O) -- (Y) (O) -- (Z);
  \coordinate (M) at (1.3, 2.65);
  \coordinate (N) at (0, 1.6);
  \filldraw[red!80!black] (M) circle (2pt) node[above] {$M$};
  \filldraw[blue!80!black] (N) circle (2pt) node[left] {$N$};
  \draw[thick, ->, red!80!black] (M) -- (N);
  \node[left] at (-1.0,-0.45) {\scriptsize $4$};
  \node[below] at (2.2,0) {\scriptsize $7$};
  \node[right] at (4.3,1.6) {\scriptsize $4$};
\end{tikzpicture}
\end{minipage}\par\vspace{1.2mm}
\oDapSo

\vspace{4.0mm}
\textbf{Câu 4.} Trong không gian $Oxyz$, cho ba điểm $A(4; 3; 6)$, $B(2; 5; 2)$ và $C(-1; 2; 2)$. Gọi $M$ là điểm di động trên mặt phẳng $(Oxy)$. Giá trị nhỏ nhất của biểu thức
\[
P = MA^2 + MB^2 + 2MC^2
\]
bằng bao nhiêu?\par\vspace{1.5mm}
\oDapSo

\vspace{4.0mm}
\textbf{Câu 5.} Một doanh nghiệp dự định bán một dòng xe máy với giá ban đầu $30\text{ triệu đồng/chiếc}$ (chi phí sản xuất là $26\text{ triệu đồng/chiếc}$), dự kiến bán được $600\text{ chiếc/năm}$. Khảo sát thị trường cho thấy cứ giảm giá bán $1\text{ triệu đồng/chiếc}$ thì số lượng xe bán được trong năm tăng thêm $200\text{ chiếc}$. Để tổng lợi nhuận hằng năm thu được lớn nhất, doanh nghiệp nên bán mỗi chiếc xe với giá bao nhiêu triệu đồng?\par\vspace{1.5mm}
\oDapSo

\vspace{4.0mm}
\noindent
\begin{minipage}[c]{0.60\linewidth}
\textbf{Câu 6.} Một cây sào thẳng dài $l$ (bỏ qua độ dày) được khiêng theo phương nằm ngang qua một hành lang vuông góc có bề rộng hai nhánh lần lượt là $24\text{ m}$ và $3\text{ m}$ (xem hình vẽ minh họa). Chiều dài lớn nhất của cây sào để có thể đi lọt qua khúc cua đó là bao nhiêu mét (làm tròn kết quả đến hàng phần mười)?
\end{minipage}\hfill
\begin{minipage}[c]{0.38\linewidth}
\centering
\begin{tikzpicture}[scale=0.62, font=\footnotesize, >=stealth]
  % Hành lang chữ L
  \fill[gray!18] (0,0) rectangle (4.6,1.1);
  \fill[gray!18] (0,1.1) rectangle (1.9,3.5);
  \draw[thick] (0,3.5) -- (0,0) -- (4.6,0);
  \draw[thick] (1.9,3.5) -- (1.9,1.1) -- (4.6,1.1);
  % Cây sào tiếp xúc góc cua (1.9, 1.1)
  \draw[very thick, red!80!black] (0,2.7) -- (4.1,0);
  \filldraw[black] (1.9,1.1) circle (1.5pt);
  \draw[dashed] (0,1.1) -- (1.9,1.1);
  \draw[<->] (0,3.2) -- (1.9,3.2) node[midway, above] {\scriptsize $24\text{ m}$};
  \draw[<->] (4.35,0) -- (4.35,1.1) node[midway, right] {\scriptsize $3\text{ m}$};
  \node[above right, red!80!black] at (2.4,0.85) {$l$};
\end{tikzpicture}
\end{minipage}\par\vspace{1.5mm}
\oDapSo

\vfill
\begin{center}
\textbf{---------- HẾT ----------}\\[1mm]
\footnotesize\textit{(Thí sinh không được sử dụng tài liệu. Cán bộ coi thi không giải thích gì thêm.)}\\[1mm]
\footnotesize\textit{Trang 4/4 -- Mã đề 101}
\end{center}
'''

# ============================ MÃ ĐỀ 102 ============================
MA_102_TEX = r'\newpage' + '\n' + answer_grid_p1("102") + r'''
\noindent\textbf{\large PHẦN I. Câu trắc nghiệm nhiều phương án lựa chọn (3,0 điểm).}
\textit{Thí sinh trả lời từ câu 1 đến câu 12. Mỗi câu hỏi thí sinh chỉ chọn một phương án.}

\vspace{1.5mm}
\noindent
\begin{minipage}[c]{0.63\linewidth}
\textbf{Câu 1.} Cho hàm số $y = f(x)$ có đồ thị như hình vẽ bên. Giá trị cực đại của hàm số đã cho là
\vspace{1.5mm}
\begin{tabularx}{\linewidth}{@{}XX@{}}
  \textbf{A.} $-2$. & \textbf{B.} $2$. \\[2pt]
  \textbf{C.} $1$. & \textbf{D.} $-1$.
\end{tabularx}
\end{minipage}\hfill
\begin{minipage}[c]{0.35\linewidth}
\centering
\begin{tikzpicture}[scale=0.66, font=\footnotesize, >=stealth]
  \draw[->] (-2.4,0) -- (2.4,0) node[below] {$x$};
  \draw[->] (0,-2.6) -- (0,2.7) node[left] {$y$};
  \node[below right=0.5pt] at (0,0) {$O$};
  \draw[dashed] (-1,0) node[above] {$-1$} -- (-1,-2) -- (0,-2) node[right] {$-2$};
  \draw[dashed] (1,0) node[below] {$1$} -- (1,2) -- (0,2) node[left] {$2$};
  \draw[thick, blue!80!black, smooth, samples=80, domain=-1.88:1.88] plot (\x, {-(\x)^3 + 3*(\x)});
  \filldraw[blue!80!black] (-1,-2) circle (1.6pt) (1,2) circle (1.6pt);
\end{tikzpicture}
\end{minipage}

\vspace{1.5mm}
\textbf{Câu 2.} Cho hàm số $y = f(x)$ có bảng biến thiên như sau:
\vspace{0.5mm}
\begin{center}
\begin{tikzpicture}[scale=0.78, font=\footnotesize]
  \tkzTabInit[lgt=1.1, espcl=2.2]{$x$/0.65, $y'$/0.65, $y$/1.5}{$-\infty$, $-1$, $1$, $+\infty$}
  \tkzTabLine{, -, $0$, +, $0$, -, }
  \tkzTabVar{+/$+\infty$, -/$-2$, +/$2$, -/$-\infty$}
\end{tikzpicture}
\end{center}
\vspace{-1.0mm}
Khẳng định nào sau đây \textbf{đúng}?
\haipa{Hàm số nghịch biến trên khoảng $(1; +\infty)$.}{Hàm số nghịch biến trên khoảng $(-\infty; 1)$.}{Hàm số đồng biến trên khoảng $(-1; +\infty)$.}{Hàm số nghịch biến trên khoảng $(-1; 3)$.}

\textbf{Câu 3.} Cho mẫu số liệu ghép nhóm về năng suất có tứ phân vị thứ nhất $Q_1 = 120$ và tứ phân vị thứ ba $Q_3 = 140$. Khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu đó bằng
\bonpa{$260$.}{$10$.}{$130$.}{$20$.}

\textbf{Câu 4.} Với hai vectơ $\vec{u}, \vec{v}$ khác vectơ-không tùy ý trong không gian, tích vô hướng $\vec{u} \cdot \vec{v}$ bằng
\haipa{$-|\vec{u}| \cdot |\vec{v}| \cdot \cos(\vec{u}, \vec{v})$.}{$|\vec{u}| \cdot |\vec{v}| \cdot \cos(\vec{u}, \vec{v})$.}{$|\vec{u}| \cdot |\vec{v}| \cdot \sin(\vec{u}, \vec{v})$.}{$-|\vec{u}| \cdot |\vec{v}| \cdot \sin(\vec{u}, \vec{v})$.}

\textbf{Câu 5.} Trong không gian $Oxyz$, tọa độ hình chiếu vuông góc của điểm $A(8; 3; -13)$ lên mặt phẳng $(Oxy)$ là
\bonpa{$(0; 0; -13)$.}{$(8; 0; -13)$.}{$(8; 3; 0)$.}{$(0; 3; -13)$.}

\textbf{Câu 6.} Đường tiệm cận ngang của đồ thị hàm số $y = \dfrac{4x - 1}{2x + 3}$ có phương trình là
\bonpa{$y = 4$.}{$y = -\dfrac{3}{2}$.}{$y = -\dfrac{1}{3}$.}{$y = 2$.}
''' + footer_page("102", 1) + header_next("102", 2) + r'''
\textbf{Câu 7.} Phương trình đường tiệm cận xiên của đồ thị hàm số $y = \dfrac{x^2 - 3x + 5}{x - 1}$ là
\bonpa{$y = x - 2$.}{$y = x + 2$.}{$y = x - 3$.}{$y = x + 1$.}

\textbf{Câu 8.} Trong không gian $Oxyz$, cho hai vectơ $\vec{u} = (-3; 0; 1)$ và $\vec{v} = (2; 1; 0)$. Tích vô hướng $\vec{u} \cdot \vec{v}$ bằng
\bonpa{$6$.}{$0$.}{$-6$.}{$8$.}

\textbf{Câu 9.} Giá trị lớn nhất của hàm số $y = x + e^{3x}$ trên đoạn $[0; 1]$ bằng
\bonpa{$e^3$.}{$1 + e^3$.}{$1$.}{$3 + e^3$.}

\textbf{Câu 10.} Trong không gian $Oxyz$, cho ba điểm $A(1; 0; 2)$, $B(3; 2; 1)$, $C(5; 1; 4)$. Tọa độ điểm $D$ để tứ giác $ABCD$ là hình bình hành là
\bonpa{$D(7; 3; 3)$.}{$D(3; 1; 5)$.}{$D(-3; 1; -5)$.}{$D(3; -1; 5)$.}

\textbf{Câu 11.} Thống kê cân nặng (đơn vị: kg) của $40$ học sinh một lớp 12, ta thu được bảng tần số ghép nhóm như sau:\par
\vspace{0.8mm}\noindent
{\renewcommand{\arraystretch}{1.12}
\begin{tabularx}{\linewidth}{|l|*{5}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Cân nặng (kg)} & $[30; 40)$ & $[40; 50)$ & $[50; 60)$ & $[60; 70)$ & $[70; 80)$ \\
\hline
\textbf{Số học sinh} & $2$ & $10$ & $16$ & $8$ & $4$ \\
\hline
\end{tabularx}}\par\vspace{0.8mm}
Khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu ghép nhóm trên bằng
\bonpa{$12{,}5$.}{$13{,}5$.}{$14{,}5$.}{$15{,}5$.}

\textbf{Câu 12.} Một vật chuyển động theo phương trình $S(t) = t^3 + 4t^2$ ($t$ tính bằng giây, $S$ tính bằng mét). Gia tốc tức thời của vật tại thời điểm vận tốc bằng $11\text{ m/s}$ là
\bonpa{$14\text{ m/s}^2$.}{$12\text{ m/s}^2$.}{$13\text{ m/s}^2$.}{$11\text{ m/s}^2$.}

\vspace{2.5mm}
\noindent\textbf{\large PHẦN II. Câu trắc nghiệm đúng sai (4,0 điểm).}
\textit{Thí sinh trả lời từ câu 1 đến câu 4. Trong mỗi ý a), b), c), d) ở mỗi câu, thí sinh chọn đúng hoặc sai.}

\vspace{1.5mm}
\noindent
\begin{minipage}[c]{0.60\linewidth}
\textbf{Câu 1.} Cho hàm số $y = \dfrac{ax - 2}{cx + b}$ ($a, b, c \in \mathbb{R}, c \ne 0$) có đồ thị như hình vẽ bên. Xét tính đúng sai của các mệnh đề sau:
\vspace{1.2mm}
{\renewcommand{\arraystretch}{1.15}
\begin{tabularx}{\linewidth}{|X|c|c|}
  \hline
  \textbf{Mệnh đề} & \textbf{Đ} & \textbf{S} \\
  \hline
  \textbf{a)} Các hệ số thỏa mãn $ab > 0$. & & \\
  \hline
  \textbf{b)} Các hệ số thỏa mãn $ac < 0$. & & \\
  \hline
  \textbf{c)} Các hệ số thỏa mãn $b + c = 2$. & & \\
  \hline
  \textbf{d)} Các hệ số thỏa mãn $a - b - c = 0$. & & \\
  \hline
\end{tabularx}}
\end{minipage}\hfill
\begin{minipage}[c]{0.38\linewidth}
\centering
\begin{tikzpicture}[scale=0.56, font=\footnotesize, >=stealth]
  \draw[->] (-4.2,0) -- (3.8,0) node[below] {$x$};
  \draw[->] (0,-2.8) -- (0,4.8) node[left] {$y$};
  \node[below left] at (0,0) {$O$};
  \draw[dashed] (-1,-2.8) -- (-1,4.8);
  \draw[dashed] (-4.2,2) -- (3.8,2);
  \node[below left] at (-1,0) {$-1$};
  \node[above right] at (0,2) {$2$};
  \node[below right] at (1,0) {$1$};
  \node[right] at (0,-2) {$-2$};
  \draw[thick, blue!80!black, smooth, samples=80, domain=-4.0:-2.4] plot (\x, {(2*(\x) - 2)/((\x) + 1)});
  \draw[thick, blue!80!black, smooth, samples=80, domain=-0.12:3.6] plot (\x, {(2*(\x) - 2)/((\x) + 1)});
  \filldraw[blue!80!black] (1,0) circle (1.7pt) (0,-2) circle (1.7pt);
\end{tikzpicture}
\end{minipage}

\vspace{2.5mm}
\textbf{Câu 2.} Cho hàm số $f(x) = \dfrac{x^2 + 4x + 5}{x + 2}$. Xét tính đúng sai của các mệnh đề sau:
\bangDS
{Đạo hàm của hàm số là $f'(x) = \dfrac{x^2 + 4x + 3}{(x + 2)^2}$ với mọi $x \ne -2$.}
{Đồ thị hàm số có đường tiệm cận xiên là $y = x - 2$.}
{Hàm số đạt cực tiểu tại $x = -1$ và giá trị cực tiểu bằng $2$.}
{Giá trị lớn nhất của hàm số trên khoảng $(-\infty; -2)$ bằng $-2$.}
''' + footer_page("102", 2) + header_next("102", 3) + r'''
\textbf{Câu 3.} Trong không gian $Oxyz$, cho ba điểm $A(-1; 2; 3)$, $B(3; 0; 2)$ và $C(-2; -2; 3)$. Xét tính đúng sai của các mệnh đề sau:
\bangDS
{Tọa độ trọng tâm của tam giác $ABC$ là $G\left(0; 0; \dfrac{8}{3}\right)$.}
{Hình chiếu vuông góc của điểm $A$ lên mặt phẳng $(Oxy)$ là $A'(-1; 2; 0)$.}
{Tọa độ điểm $M$ thuộc trục $Oz$ cách đều hai điểm $B$ và $C$ là $M(0; 0; 1)$.}
{Điểm $D(m; n; p)$ thỏa mãn tứ giác $ABCD$ là hình thang có đáy $AD$ và diện tích bằng $3$ lần diện tích tam giác $ABC$ có $m + n + p = -8$.}

\vspace{1.5mm}
\textbf{Câu 4.} Trong không gian $Oxyz$ (đơn vị trên mỗi trục tọa độ là ki-lô-mét), trạm kiểm soát không lưu đặt tại gốc tọa độ $O(0; 0; 0)$, mặt phẳng $(Oxy)$ trùng với mặt đất. Tại thời điểm $9\text{ giờ}$, một máy bay đang ở vị trí $A(60; 80; 5)$ và bay thẳng đều với vectơ vận tốc $\vec{v} = (200; 300; 2)$ ($\text{km/h}$). Xét tính đúng sai của các mệnh đề sau:
\bangDS
{Tại thời điểm $9\text{ giờ}$, khoảng cách từ máy bay đến trạm không lưu $O$ (làm tròn đến hàng đơn vị) bằng $100\text{ km}$.}
{Tại thời điểm $10\text{ giờ}$, độ cao của máy bay so với mặt đất bằng $8\text{ km}$.}
{Tại thời điểm $11\text{ giờ}$, khoảng cách từ máy bay đến tháp truyền hình $F(860; 980; 0)$ (làm tròn đến hàng đơn vị) bằng $500\text{ km}$.}
{Ngay khi đạt độ cao $9\text{ km}$, máy bay chuyển hướng bay thẳng đều với vectơ vận tốc mới $\vec{v}_2 = (350; 250; -3)$ ($\text{km/h}$) và đáp xuống sân bay tại vị trí $B(1510; 1430; 0)$.}

\vspace{3.0mm}
\noindent\textbf{\large PHẦN III. Câu trắc nghiệm trả lời ngắn (3,0 điểm).}
\textit{Thí sinh trả lời từ câu 1 đến câu 6. Mỗi câu trả lời đúng được 0,5 điểm.}

\vspace{2.0mm}
\textbf{Câu 1.} Khảo sát thời gian sử dụng pin (đơn vị: giờ) của $30$ chiếc máy tính xách tay cùng loại, ta thu được bảng tần số ghép nhóm như sau:\par
\vspace{1.0mm}\noindent
{\renewcommand{\arraystretch}{1.15}
\begin{tabularx}{\linewidth}{|l|*{5}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Thời gian (giờ)} & $[7{,}2; 7{,}4)$ & $[7{,}4; 7{,}6)$ & $[7{,}6; 7{,}8)$ & $[7{,}8; 8{,}0)$ & $[8{,}0; 8{,}2)$ \\
\hline
\textbf{Số máy tính} & $2$ & $6$ & $10$ & $8$ & $4$ \\
\hline
\end{tabularx}}\par\vspace{1.2mm}
Tính độ lệch chuẩn $s$ của mẫu số liệu ghép nhóm trên (làm tròn kết quả đến hàng phần trăm).\par\vspace{1.5mm}
\oDapSo

\vspace{4.0mm}
\textbf{Câu 2.} Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số
\[
f(x) = \dfrac{x^2 + 7x + m + 12}{x + 3}
\]
đồng biến trên khoảng $(1; +\infty)$?\par\vspace{1.5mm}
\oDapSo
''' + footer_page("102", 3) + header_next("102", 4) + r'''
\noindent
\begin{minipage}[c]{0.58\linewidth}
\textbf{Câu 3.} Một phòng triển lãm có dạng hình hộp chữ nhật kích thước $6\text{ m} \times 8\text{ m} \times 4\text{ m}$ được gắn hệ trục tọa độ $Oxyz$ như hình vẽ bên (đơn vị trên mỗi trục là mét). Người ta lắp camera thứ nhất tại tâm trần nhà $M(3; 4; 4)$ và camera thứ hai tại trung điểm mép góc tường $N(0; 0; 2)$. Tính khoảng cách $MN$ giữa hai chiếc camera đó (làm tròn đến hàng phần trăm, đơn vị: mét).
\end{minipage}\hfill
\begin{minipage}[c]{0.40\linewidth}
\centering
\begin{tikzpicture}[scale=0.62, font=\footnotesize, >=stealth]
  \draw[->] (0,0) -- (-2.3,-1.5) node[below left] {$x$};
  \draw[->] (0,0) -- (5.5,0) node[below] {$y$};
  \draw[->] (0,0) -- (0,4.2) node[left] {$z$};
  \node[below left] at (0,0) {$O$};
  \coordinate (O) at (0,0);
  \coordinate (X) at (-1.7,-1.1);
  \coordinate (Y) at (4.3,0);
  \coordinate (XY) at (2.6,-1.1);
  \coordinate (Z) at (0,3.2);
  \coordinate (XZ) at (-1.7,2.1);
  \coordinate (YZ) at (4.3,3.2);
  \coordinate (XYZ) at (2.6,2.1);
  \draw[thick] (X) -- (XY) -- (Y);
  \draw[thick] (XZ) -- (XYZ) -- (YZ) -- (Z) -- cycle;
  \draw[thick] (X) -- (XZ) (XY) -- (XYZ) (Y) -- (YZ);
  \draw[dashed] (O) -- (X) (O) -- (Y) (O) -- (Z);
  \coordinate (M) at (1.3, 2.65);
  \coordinate (N) at (0, 1.6);
  \filldraw[red!80!black] (M) circle (2pt) node[above] {$M$};
  \filldraw[blue!80!black] (N) circle (2pt) node[left] {$N$};
  \draw[thick, ->, red!80!black] (M) -- (N);
  \node[left] at (-1.0,-0.45) {\scriptsize $6$};
  \node[below] at (2.2,0) {\scriptsize $8$};
  \node[right] at (4.3,1.6) {\scriptsize $4$};
\end{tikzpicture}
\end{minipage}\par\vspace{1.2mm}
\oDapSo

\vspace{4.0mm}
\textbf{Câu 4.} Trong không gian $Oxyz$, cho ba điểm $A(4; 1; 2)$, $B(4; -1; 6)$ và $C(0; -2; 4)$. Gọi $M$ là điểm di động trên mặt phẳng $(Oxy)$. Giá trị nhỏ nhất của biểu thức
\[
P = MA^2 + MB^2 + 2MC^2
\]
bằng bao nhiêu?\par\vspace{1.5mm}
\oDapSo

\vspace{4.0mm}
\textbf{Câu 5.} Một cửa hàng bán bưởi với giá nhập vào là $30\text{ nghìn đồng/quả}$. Nếu bán với giá $50\text{ nghìn đồng/quả}$ thì trung bình mỗi ngày cửa hàng bán được $40\text{ quả}$. Khảo sát cho thấy cứ giảm giá bán $1\text{ nghìn đồng/quả}$ thì số bưởi bán được mỗi ngày tăng thêm $5\text{ quả}$. Để tổng lợi nhuận thu được mỗi ngày lớn nhất, cửa hàng nên bán mỗi quả bưởi với giá bao nhiêu nghìn đồng?\par\vspace{1.5mm}
\oDapSo

\vspace{4.0mm}
\noindent
\begin{minipage}[c]{0.60\linewidth}
\textbf{Câu 6.} Một cây sào thẳng dài $l$ (bỏ qua độ dày) được khiêng theo phương nằm ngang qua một hành lang vuông góc có bề rộng hai nhánh lần lượt là $16\text{ m}$ và $2\text{ m}$ (xem hình vẽ minh họa). Chiều dài lớn nhất của cây sào để có thể đi lọt qua khúc cua đó là bao nhiêu mét (làm tròn kết quả đến hàng phần mười)?
\end{minipage}\hfill
\begin{minipage}[c]{0.38\linewidth}
\centering
\begin{tikzpicture}[scale=0.62, font=\footnotesize, >=stealth]
  \fill[gray!18] (0,0) rectangle (4.6,1.1);
  \fill[gray!18] (0,1.1) rectangle (1.9,3.5);
  \draw[thick] (0,3.5) -- (0,0) -- (4.6,0);
  \draw[thick] (1.9,3.5) -- (1.9,1.1) -- (4.6,1.1);
  \draw[very thick, red!80!black] (0,2.7) -- (4.1,0);
  \filldraw[black] (1.9,1.1) circle (1.5pt);
  \draw[dashed] (0,1.1) -- (1.9,1.1);
  \draw[<->] (0,3.2) -- (1.9,3.2) node[midway, above] {\scriptsize $16\text{ m}$};
  \draw[<->] (4.35,0) -- (4.35,1.1) node[midway, right] {\scriptsize $2\text{ m}$};
  \node[above right, red!80!black] at (2.4,0.85) {$l$};
\end{tikzpicture}
\end{minipage}\par\vspace{1.5mm}
\oDapSo

\vfill
\begin{center}
\textbf{---------- HẾT ----------}\\[1mm]
\footnotesize\textit{(Thí sinh không được sử dụng tài liệu. Cán bộ coi thi không giải thích gì thêm.)}\\[1mm]
\footnotesize\textit{Trang 4/4 -- Mã đề 102}
\end{center}
\end{document}
'''

# ============================ ĐÁP ÁN & LỜI GIẢI CHI TIẾT ============================
ANS_TEX = r'''\documentclass[10.5pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage[top=1.0cm, bottom=1.1cm, left=1.25cm, right=1.25cm]{geometry}

\setlength{\parskip}{1.8pt}
\setlength{\parindent}{0pt}
\pagestyle{empty}
\setlist[itemize]{leftmargin=1.6em, itemsep=1.2pt, topsep=1.2pt, parsep=0pt}

\begin{document}
% ==================== ĐÁP ÁN MÃ ĐỀ 101 ====================
\noindent
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lr@{}}
\textbf{TRUNG TÂM TOÁN THẦY LĨNH} & \textbf{ĐÁP ÁN \& LỜI GIẢI CHI TIẾT -- MÃ ĐỀ: 101} \\
\textit{Đề kiểm tra cuối Học kì I -- Toán 12 (2026 -- 2027)} & \textit{(Bản giáo viên)} \\
\end{tabular*}
\vspace{0.6mm}\hrule\vspace{2.0mm}

\noindent\textbf{\large A. BẢNG ĐÁP ÁN NHANH -- MÃ ĐỀ 101}\par\vspace{1.2mm}
\noindent\textbf{Phần I (3,0 điểm -- 0,25đ/câu):}\par\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|c|*{12}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Câu} & \textbf{1} & \textbf{2} & \textbf{3} & \textbf{4} & \textbf{5} & \textbf{6} & \textbf{7} & \textbf{8} & \textbf{9} & \textbf{10} & \textbf{11} & \textbf{12} \\
\hline
\textbf{Đáp án} & \textbf{C} & \textbf{D} & \textbf{A} & \textbf{C} & \textbf{B} & \textbf{A} & \textbf{B} & \textbf{D} & \textbf{C} & \textbf{A} & \textbf{B} & \textbf{D} \\
\hline
\end{tabularx}

\vspace{1.5mm}
\noindent\textbf{Phần II (4,0 điểm -- 1,0đ/câu) \& Phần III (3,0 điểm -- 0,5đ/câu):}\par\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|c|*{4}{c|}|c|*{6}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Phần II} & \textbf{Câu 1} & \textbf{Câu 2} & \textbf{Câu 3} & \textbf{Câu 4} & \textbf{Phần III} & \textbf{C1} & \textbf{C2} & \textbf{C3} & \textbf{C4} & \textbf{C5} & \textbf{C6} \\
\hline
\textbf{Đáp án} & \textbf{S-Đ-S-Đ} & \textbf{Đ-S-Đ-Đ} & \textbf{Đ-Đ-S-Đ} & \textbf{Đ-S-S-Đ} & \textbf{Đáp số} & \textbf{0,29} & \textbf{10} & \textbf{4,5} & \textbf{72} & \textbf{29,5} & \textbf{33,5} \\
\hline
\end{tabularx}

\vspace{2.5mm}
\noindent\textbf{\large B. HƯỚNG DẪN GIẢI CHI TIẾT -- MÃ ĐỀ 101}

\vspace{1.0mm}
\textbf{Phần I (Trắc nghiệm nhiều phương án lựa chọn):}
\begin{itemize}
  \item \textbf{Câu 1 (C):} Dựa vào đồ thị, hàm số đạt cực đại tại điểm $x = -1$ ($y_{\text{CĐ}} = 2$).
  \item \textbf{Câu 2 (D):} Hàm số không xác định tại $x = 0$ nên không thể kết luận nghịch biến trên $(-\infty; 1)$.
  \item \textbf{Câu 3 (A):} $\Delta_Q = Q_3 - Q_1 = 9 - 4 = 5$.
  \item \textbf{Câu 4 (C):} Các vectơ khác $\vec{0}$ bằng $\overrightarrow{AB}$ là $\overrightarrow{DC}, \overrightarrow{A'B'}, \overrightarrow{D'C'}$ (có $3$ vectơ).
  \item \textbf{Câu 5 (B):} Đối xứng qua $(Oyz)$ đổi dấu hoành độ: $M'(-1; 2; -3)$.
  \item \textbf{Câu 6 (A):} TCĐ $x = -1$, TCN $y = 1 \Rightarrow$ tâm đối xứng $I(-1; 1)$.
  \item \textbf{Câu 7 (B):} $y = \dfrac{(x - 2)(x + 4) + 5}{x - 2} = x + 4 + \dfrac{5}{x - 2} \Rightarrow$ TCX: $y = x + 4$.
  \item \textbf{Câu 8 (D):} Cùng phương $\Leftrightarrow \dfrac{-3}{1} = \dfrac{9}{a} = \dfrac{b}{2} = -3 \Rightarrow a = -3, b = -6 \Rightarrow a + b = -9$.
  \item \textbf{Câu 9 (C):} $y' = 1 + 2e^{2x} > 0\ (\forall x \in [0; 1]) \Rightarrow \max_{[0; 1]} y = y(1) = 1 + e^2$.
  \item \textbf{Câu 10 (A):} $\overrightarrow{MN} = \overrightarrow{QP} \Leftrightarrow (1; 2; 3) = (7 - x_Q; 7 - y_Q; 5 - z_Q) \Leftrightarrow Q(6; 5; 2)$.
  \item \textbf{Câu 11 (B):} $n = 135$: $Q_1 = 2{,}4 + \dfrac{33{,}75 - 10}{25}\cdot 0{,}4 = 2{,}78$; $Q_3 = 3{,}2 + \dfrac{101{,}25 - 82}{33}\cdot 0{,}4 \approx 3{,}4333 \Rightarrow \Delta_Q \approx 0{,}65$.
  \item \textbf{Câu 12 (D):} $N'(t) = -3t^2 + 60t = 0 \Leftrightarrow t = 0$ hoặc $t = 20$. Có $N(0) = 1000, N(20) = 5000, N(30) = 1000 \Rightarrow$ đạt GTLN sau $20\text{ phút}$.
\end{itemize}

\textbf{Phần II (Trắc nghiệm Đúng -- Sai):}
\begin{itemize}
  \item \textbf{Câu 1 (S-Đ-S-Đ):} Đồ thị qua $(-2; 0) \Rightarrow -2a + 2 = 0 \Rightarrow a = 1$; TCN $y = \frac{a}{c} = 1 \Rightarrow c = 1$; TCĐ $x = -\frac{b}{c} = 2 \Rightarrow b = -2$. Do đó $ab = -2 < 0$ (S); $ac = 1 > 0$ (Đ); $bc = -2 < 0$ (S); $a + b + c = 0$ (Đ).
  \item \textbf{Câu 2 (Đ-S-Đ-Đ):} $f(x) = x + \frac{1}{x - 1} \Rightarrow f'(x) = 1 - \frac{1}{(x-1)^2} = \frac{x^2 - 2x}{(x-1)^2}$ (Đ). Chỉ có 2 TC là $x=1$ và $y=x$ (S). $\lim_{x\to+\infty} f(x) = +\infty$ nên không có GTLN trên $(1;+\infty)$ (Đ). Trên $(1;+\infty)$, $f'(x)=0 \Leftrightarrow x=2 \Rightarrow \min_{(1;+\infty)} f = f(2) = 3$ (Đ).
  \item \textbf{Câu 3 (Đ-Đ-S-Đ):} a) $G\left(-1; 1; \frac{2}{3}\right)$ (Đ); b) $A'(-2; 3; 0)$ (Đ); c) $M(0;0;z)$: $MB^2 = MC^2 \Leftrightarrow 5 + z^2 = 10 + (z-1)^2 \Leftrightarrow z = 3 \ne \frac{1}{2}$ (S); d) $S_{ABCD} = 3S_{ABC} \Rightarrow \overrightarrow{AD} = 2\overrightarrow{BC} = (-10; -4; 2) \Rightarrow D(-12; -1; 3) \Rightarrow m + n + p = -10$ (Đ).
  \item \textbf{Câu 4 (Đ-S-S-Đ):} a) $OA = \sqrt{50^2 + 120^2 + 4^2} = \sqrt{16916} \approx 130\text{ km}$ (Đ); b) $9\text{h}$: $z = 4 + 3 = 7\text{ km} \ne 8\text{ km}$ (S); c) $10\text{h}$: $P(650; 920; 10) \Rightarrow PF = \sqrt{600^2 + 100^2 + 10^2} \approx 608{,}4\text{ km} \ne 700\text{ km}$ (S); d) Đạt $z = 10$ lúc $10\text{h}$ tại $(650; 920; 10)$, sau đó đáp xuống sau $t_2 = \frac{10}{5} = 2\text{h}$ tại $(650+800; 920+600; 0) = (1450; 1520; 0)$ (Đ).
\end{itemize}

\textbf{Phần III (Trắc nghiệm trả lời ngắn):}
\begin{itemize}
  \item \textbf{Câu 1 (0,29):} $n = 25$, giá trị đại diện $5{,}1; 5{,}3; 5{,}5; 5{,}7; 5{,}9; 6{,}1$. Số trung bình $\bar{x} = \frac{139{,}7}{25} = 5{,}588$; phương sai $s^2 = 0{,}086656 \Rightarrow s = \sqrt{s^2} \approx 0{,}2944 \approx \mathbf{0{,}29}$.
  \item \textbf{Câu 2 (10):} $f(x) = x + 3 + \frac{m}{x+2} \Rightarrow f'(x) = 1 - \frac{m}{(x+2)^2} \ge 0\ (\forall x > 1) \Leftrightarrow m \le (x+2)^2\ (\forall x > 1) \Leftrightarrow m \le 9$. Với $m \in \mathbb{N} \Rightarrow m \in \{0; 1; \dots; 9\}$ (có \textbf{10} giá trị).
  \item \textbf{Câu 3 (4,5):} $MN = \sqrt{(0-2)^2 + (0-3{,}5)^2 + (2-4)^2} = \sqrt{4 + 12{,}25 + 4} = \sqrt{20{,}25} = \mathbf{4{,}5}\text{ m}$.
  \item \textbf{Câu 4 (72):} Gọi $I$ thỏa mãn $\overrightarrow{IA} + \overrightarrow{IB} + 2\overrightarrow{IC} = \vec{0} \Rightarrow I = \frac{A+B+2C}{4} = (1; 3; 3)$. Khi đó $P = 4MI^2 + IA^2 + IB^2 + 2IC^2 = 4MI^2 + 18 + 6 + 12 = 4MI^2 + 36$. Với $M \in (Oxy)$, $MI_{\min} = d(I, (Oxy)) = 3$ tại $M(1; 3; 0) \Rightarrow P_{\min} = 4 \cdot 9 + 36 = \mathbf{72}$.
  \item \textbf{Câu 5 (29,5):} Gọi mức giảm giá là $x$ (triệu đồng, $0 \le x \le 4$). Lợi nhuận $L(x) = (4 - x)(600 + 200x) = -200x^2 + 200x + 2400$ đạt cực đại tại $x = 0{,}5 \Rightarrow$ giá bán tối ưu $30 - 0{,}5 = \mathbf{29{,}5}$ triệu đồng.
  \item \textbf{Câu 6 (33,5):} Xét góc nghiêng $\alpha \in (0; \frac{\pi}{2})$, độ dài đoạn thẳng đi qua góc cua là $l(\alpha) = \frac{24}{\cos\alpha} + \frac{3}{\sin\alpha}$. Đạo hàm $l'(\alpha) = 0 \Leftrightarrow \tan^3\alpha = \frac{3}{24} = \frac{1}{8} \Leftrightarrow \tan\alpha = \frac{1}{2}$. Khi đó $l_{\min} = (24^{2/3} + 3^{2/3})^{3/2} = 15\sqrt{5} \approx 33{,}54 \approx \mathbf{33{,}5}\text{ m}$.
\end{itemize}

\newpage
% ==================== ĐÁP ÁN MÃ ĐỀ 102 ====================
\noindent
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lr@{}}
\textbf{TRUNG TÂM TOÁN THẦY LĨNH} & \textbf{ĐÁP ÁN \& LỜI GIẢI CHI TIẾT -- MÃ ĐỀ: 102} \\
\textit{Đề kiểm tra cuối Học kì I -- Toán 12 (2026 -- 2027)} & \textit{(Bản giáo viên)} \\
\end{tabular*}
\vspace{0.6mm}\hrule\vspace{2.0mm}

\noindent\textbf{\large A. BẢNG ĐÁP ÁN NHANH -- MÃ ĐỀ 102}\par\vspace{1.2mm}
\noindent\textbf{Phần I (3,0 điểm -- 0,25đ/câu):}\par\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|c|*{12}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Câu} & \textbf{1} & \textbf{2} & \textbf{3} & \textbf{4} & \textbf{5} & \textbf{6} & \textbf{7} & \textbf{8} & \textbf{9} & \textbf{10} & \textbf{11} & \textbf{12} \\
\hline
\textbf{Đáp án} & \textbf{B} & \textbf{A} & \textbf{D} & \textbf{B} & \textbf{C} & \textbf{D} & \textbf{A} & \textbf{C} & \textbf{B} & \textbf{D} & \textbf{C} & \textbf{A} \\
\hline
\end{tabularx}

\vspace{1.5mm}
\noindent\textbf{Phần II (4,0 điểm -- 1,0đ/câu) \& Phần III (3,0 điểm -- 0,5đ/câu):}\par\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|c|*{4}{c|}|c|*{6}{>{\centering\arraybackslash}X|}}
\hline
\textbf{Phần II} & \textbf{Câu 1} & \textbf{Câu 2} & \textbf{Câu 3} & \textbf{Câu 4} & \textbf{Phần III} & \textbf{C1} & \textbf{C2} & \textbf{C3} & \textbf{C4} & \textbf{C5} & \textbf{C6} \\
\hline
\textbf{Đáp án} & \textbf{Đ-S-Đ-Đ} & \textbf{Đ-S-Đ-Đ} & \textbf{Đ-Đ-S-Đ} & \textbf{Đ-S-Đ-Đ} & \textbf{Đáp số} & \textbf{0,22} & \textbf{16} & \textbf{5,39} & \textbf{94} & \textbf{44} & \textbf{22,4} \\
\hline
\end{tabularx}

\vspace{2.5mm}
\noindent\textbf{\large B. HƯỚNG DẪN GIẢI CHI TIẾT -- MÃ ĐỀ 102}

\vspace{1.0mm}
\textbf{Phần I (Trắc nghiệm nhiều phương án lựa chọn):}
\begin{itemize}
  \item \textbf{Câu 1 (B):} Dựa vào đồ thị, hàm số đạt cực đại tại $x = 1$ với giá trị cực đại $y_{\text{CĐ}} = 2$.
  \item \textbf{Câu 2 (A):} Dựa vào bảng biến thiên, $y' < 0$ trên $(-\infty; -1)$ và $(1; +\infty)$ nên hàm số nghịch biến trên $(1; +\infty)$.
  \item \textbf{Câu 3 (D):} $\Delta_Q = Q_3 - Q_1 = 140 - 120 = 20$.
  \item \textbf{Câu 4 (B):} Theo định nghĩa tích vô hướng: $\vec{u} \cdot \vec{v} = |\vec{u}| \cdot |\vec{v}| \cdot \cos(\vec{u}, \vec{v})$.
  \item \textbf{Câu 5 (C):} Hình chiếu vuông góc lên $(Oxy)$ giữ nguyên $x, y$ và cho $z = 0$: $(8; 3; 0)$.
  \item \textbf{Câu 6 (D):} TCN: $y = \frac{4}{2} = 2$.
  \item \textbf{Câu 7 (A):} $y = \dfrac{(x - 1)(x - 2) + 3}{x - 1} = x - 2 + \dfrac{3}{x - 1} \Rightarrow$ TCX: $y = x - 2$.
  \item \textbf{Câu 8 (C):} $\vec{u} \cdot \vec{v} = (-3)(2) + 0(1) + 1(0) = -6$.
  \item \textbf{Câu 9 (B):} $y' = 1 + 3e^{3x} > 0\ (\forall x \in [0; 1]) \Rightarrow \max_{[0; 1]} y = y(1) = 1 + e^3$.
  \item \textbf{Câu 10 (D):} $\overrightarrow{AB} = \overrightarrow{DC} \Leftrightarrow (2; 2; -1) = (5 - x_D; 1 - y_D; 4 - z_D) \Leftrightarrow D(3; -1; 5)$.
  \item \textbf{Câu 11 (C):} $n = 40$: $Q_1 = 40 + \dfrac{10 - 2}{10}\cdot 10 = 48$; $Q_3 = 60 + \dfrac{30 - 28}{8}\cdot 10 = 62{,}5 \Rightarrow \Delta_Q = 62{,}5 - 48 = 14{,}5$.
  \item \textbf{Câu 12 (A):} $v(t) = S'(t) = 3t^2 + 8t = 11 \Leftrightarrow t = 1\text{ s}$ (do $t > 0$). Gia tốc $a(t) = 6t + 8 \Rightarrow a(1) = 14\text{ m/s}^2$.
\end{itemize}

\textbf{Phần II (Trắc nghiệm Đúng -- Sai):}
\begin{itemize}
  \item \textbf{Câu 1 (Đ-S-Đ-Đ):} Đồ thị qua $(1; 0) \Rightarrow a - 2 = 0 \Rightarrow a = 2$; TCN $y = \frac{a}{c} = 2 \Rightarrow c = 1$; TCĐ $x = -\frac{b}{c} = -1 \Rightarrow b = 1$. Khi đó $ab = 2 > 0$ (Đ); $ac = 2 > 0$ nên $ac < 0$ (S); $b + c = 2$ (Đ); $a - b - c = 0$ (Đ).
  \item \textbf{Câu 2 (Đ-S-Đ-Đ):} $f(x) = x + 2 + \frac{1}{x+2} \Rightarrow f'(x) = 1 - \frac{1}{(x+2)^2} = \frac{x^2 + 4x + 3}{(x+2)^2}$ (Đ). TCX là $y = x + 2$ (S). $f'(x)=0 \Leftrightarrow x = -1$ hoặc $x = -3$; tại $x = -1$ hàm số đạt CT $f(-1) = 2$ (Đ); trên $(-\infty; -2)$ đạt GTLN tại $x = -3$ bằng $f(-3) = -2$ (Đ).
  \item \textbf{Câu 3 (Đ-Đ-S-Đ):} a) $G\left(0; 0; \frac{8}{3}\right)$ (Đ); b) $A'(-1; 2; 0)$ (Đ); c) $M(0;0;z)$: $MB^2 = MC^2 \Leftrightarrow 9 + (z-2)^2 = 8 + (z-3)^2 \Leftrightarrow z = 2 \ne 1$ (S); d) $\overrightarrow{AD} = 2\overrightarrow{BC} = (-10; -4; 2) \Rightarrow D(-11; -2; 5) \Rightarrow m + n + p = -8$ (Đ).
  \item \textbf{Câu 4 (Đ-S-Đ-Đ):} a) $OA = \sqrt{60^2 + 80^2 + 5^2} = \sqrt{10025} \approx 100\text{ km}$ (Đ); b) $10\text{h}$: $z = 5 + 2 = 7\text{ km} \ne 8\text{ km}$ (S); c) $11\text{h}$: $P(460; 680; 9) \Rightarrow PF = \sqrt{400^2 + 300^2 + 9^2} = \sqrt{250081} \approx 500\text{ km}$ (Đ); d) Đạt $z = 9$ lúc $11\text{h}$ tại $(460; 680; 9)$, đáp xuống sau $t_2 = \frac{9}{3} = 3\text{h}$ tại $(460+1050; 680+750; 0) = (1510; 1430; 0)$ (Đ).
\end{itemize}

\textbf{Phần III (Trắc nghiệm trả lời ngắn):}
\begin{itemize}
  \item \textbf{Câu 1 (0,22):} $n = 30$, giá trị đại diện $7{,}3; 7{,}5; 7{,}7; 7{,}9; 8{,}1$. Số trung bình $\bar{x} = \frac{232{,}2}{30} = 7{,}74$; phương sai $s^2 \approx 0{,}049067 \Rightarrow s \approx 0{,}2215 \approx \mathbf{0{,}22}$.
  \item \textbf{Câu 2 (16):} $f(x) = x + 4 + \frac{m}{x+3} \Rightarrow f'(x) = 1 - \frac{m}{(x+3)^2} \ge 0\ (\forall x > 1) \Leftrightarrow m \le (x+3)^2\ (\forall x > 1) \Leftrightarrow m \le 16$. Với $m \in \mathbb{N}^* \Rightarrow m \in \{1; 2; \dots; 16\}$ (có \textbf{16} giá trị).
  \item \textbf{Câu 3 (5,39):} $MN = \sqrt{(0-3)^2 + (0-4)^2 + (2-4)^2} = \sqrt{9 + 16 + 4} = \sqrt{29} \approx 5{,}385 \approx \mathbf{5{,}39}\text{ m}$.
  \item \textbf{Câu 4 (94):} Gọi $I$ thỏa mãn $\overrightarrow{IA} + \overrightarrow{IB} + 2\overrightarrow{IC} = \vec{0} \Rightarrow I = \frac{A+B+2C}{4} = (2; -1; 4)$. Khi đó $P = 4MI^2 + IA^2 + IB^2 + 2IC^2 = 4MI^2 + 12 + 8 + 10 = 4MI^2 + 30$. Với $M \in (Oxy)$, $MI_{\min} = d(I, (Oxy)) = 4$ tại $M(2; -1; 0) \Rightarrow P_{\min} = 4 \cdot 16 + 30 = \mathbf{94}$.
  \item \textbf{Câu 5 (44):} Gọi mức giảm giá là $x$ (nghìn đồng, $0 \le x \le 20$). Lợi nhuận $L(x) = (20 - x)(40 + 5x) = -5x^2 + 60x + 800$ đạt cực đại tại $x = \frac{60}{10} = 6 \Rightarrow$ giá bán tối ưu $50 - 6 = \mathbf{44}$ nghìn đồng.
  \item \textbf{Câu 6 (22,4):} Xét góc nghiêng $\alpha \in (0; \frac{\pi}{2})$, $l(\alpha) = \frac{16}{\cos\alpha} + \frac{2}{\sin\alpha}$. Đạo hàm $l'(\alpha) = 0 \Leftrightarrow \tan^3\alpha = \frac{2}{16} = \frac{1}{8} \Leftrightarrow \tan\alpha = \frac{1}{2}$. Khi đó $l_{\min} = (16^{2/3} + 2^{2/3})^{3/2} = 10\sqrt{5} \approx 22{,}36 \approx \mathbf{22{,}4}\text{ m}$.
\end{itemize}

\end{document}
'''

def compile_pdf(tex_name, job_name):
    for pass_no in (1, 2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", f"-jobname={job_name}", tex_name],
            cwd=CUR_DIR, capture_output=True, text=True, errors="replace"
        )
    if res.returncode != 0:
        print(f"ERROR compiling {tex_name}:", res.stdout[-1500:])
    return res.returncode

def inspect_pdf(pdf_path, prefix, export_pages):
    doc = pymupdf.open(pdf_path)
    print(f"=== {os.path.basename(pdf_path)}: {len(doc)} pages ===")
    for idx, pg in enumerate(doc):
        pix = pg.get_pixmap(dpi=140)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        ys = np.where(np.mean(img, axis=2) < 250)[0]
        m = ((pix.h - ys[-1]) / 140.0) * 25.4 if len(ys) else 0
        print(f"  Page {idx+1}: bottom margin = {m:.2f} mm")
    for pno in export_pages:
        if pno <= len(doc):
            out = os.path.join(BRAIN_DIR, f"{prefix}_p{pno}.png")
            doc[pno - 1].get_pixmap(dpi=140).save(out)
    doc.close()

def main():
    exam_tex = os.path.join(CUR_DIR, "De_Thi_HK1_Toan_12.tex")
    ans_tex = os.path.join(CUR_DIR, "Dap_An_De_Thi_HK1_Toan_12.tex")

    with open(exam_tex, "w", encoding="utf-8") as f:
        f.write(EXAM_PREAMBLE + MA_101_TEX + MA_102_TEX)
    with open(ans_tex, "w", encoding="utf-8") as f:
        f.write(ANS_TEX)

    compile_pdf("De_Thi_HK1_Toan_12.tex", "De_Thi_HK1_Toan_12")
    compile_pdf("Dap_An_De_Thi_HK1_Toan_12.tex", "Dap_An_De_Thi_HK1_Toan_12")

    inspect_pdf(os.path.join(CUR_DIR, "De_Thi_HK1_Toan_12.pdf"), "lop12_hk1_de", [1, 2, 3, 4, 5, 6, 7, 8])
    inspect_pdf(os.path.join(CUR_DIR, "Dap_An_De_Thi_HK1_Toan_12.pdf"), "lop12_hk1_da", [1, 2])

if __name__ == "__main__":
    main()
