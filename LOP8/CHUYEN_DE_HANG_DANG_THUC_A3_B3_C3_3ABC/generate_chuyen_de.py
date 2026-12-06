# -*- coding: utf-8 -*-
"""
Biên soạn Chuyên đề Toán 8 Nâng cao:
HẰNG ĐẲNG THỨC a^3 + b^3 + c^3 - 3abc VÀ CÁC BÀI TOÁN ỨNG DỤNG
Chuẩn hóa: Chính xác 4 trang A4 (2 tờ in 2 mặt), chia 2 cột luyện tập có dòng kẻ.
Đơn vị: Lớp Toán Thầy Lĩnh (loptoanthaylinh.vn)
"""
import os
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def build_tex(dk_p1=7, dk_p1_r2=8, dk_p2=8, dk_p3=6, dk_p3_r3=8, dk_p4=9, dk_p4_r2=10):
    tex = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage[top=0.6cm, bottom=0.6cm, left=0.8cm, right=0.8cm]{geometry}

% Hệ màu sắc nhận diện sư phạm cao cấp
\definecolor{mainblue}{RGB}{16, 68, 120}
\definecolor{subblue}{RGB}{242, 247, 254}
\definecolor{darkred}{RGB}{168, 32, 28}
\definecolor{softred}{RGB}{254, 244, 244}
\definecolor{deepgreen}{RGB}{22, 102, 62}
\definecolor{softgreen}{RGB}{242, 250, 245}

% Khung Kiến thức / Phương pháp trọng tâm
\newtcolorbox{khungpp}[1][]{
  colback=subblue, colframe=mainblue, coltitle=white,
  fonttitle=\bfseries\small\sffamily, title={#1},
  arc=1.2mm, boxrule=0.65pt,
  left=2.2mm, right=2.2mm, top=1.2mm, bottom=1.2mm
}

% Khung Ví dụ mẫu thực chiến
\newtcolorbox{vidubox}[1][]{
  colback=white, colframe=mainblue!80, coltitle=white,
  fonttitle=\bfseries\small\sffamily, title={#1},
  arc=1.2mm, boxrule=0.55pt,
  left=2.2mm, right=2.2mm, top=1.0mm, bottom=1.0mm
}

% Khung Lưu ý tránh bẫy
\newtcolorbox{khungluuy}[1][]{
  colback=softred, colframe=darkred, coltitle=white,
  fonttitle=\bfseries\small\sffamily, title={#1},
  arc=1.2mm, boxrule=0.65pt,
  left=2.2mm, right=2.2mm, top=1.0mm, bottom=1.0mm
}

% Dòng kẻ chấm mờ chuẩn viết tay học sinh
\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=17.5pt%
  \vspace{0.8mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!55}\dotfill}\par%
  }%
  \vspace{0.4mm}%
  \endgroup%
}

% Ô bài tập trong bảng 2 cột kèm dòng kẻ và đáp số nhanh
\newcommand{\oBaiTapDS}[4][6]{%
  \vspace{1.0mm}%
  \noindent\textbf{\color{mainblue}#2} #3\par%
  \dongke{#1}%
  \noindent\hfill{\scriptsize\color{gray!80!black}\textit{ĐS: #4}}\par\vspace{0.5mm}%
}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}

\begin{document}
\pagestyle{empty}

% =============================================================================
% TRANG 1/4: LÝ THUYẾT CỐT LÕI, CHỨNG MINH & DẠNG 1: PHÂN TÍCH ĐA THỨC
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{\color{mainblue}CHUYÊN ĐỀ TOÁN 8: HẰNG ĐẲNG THỨC $a^3 + b^3 + c^3 - 3abc$} & \textbf{\color{darkred}LỚP TOÁN THẦY LĨNH} \\
\textit{Tài liệu bồi dưỡng HSG Toán 8 \& Luyện tư duy phân hóa 9+ Vào Lớp 10} & \textbf{Trang 1/4} \\
\hline
\end{tabularx}

\vspace{1.5mm}

\begin{khungpp}[I. HẰNG ĐẲNG THỨC VÀNG, CHỨNG MINH NHANH \& HAI HỆ QUẢ CỐT LÕI]
\textbf{1. Công thức tổng quát (Bắt buộc nhớ):} Với mọi số thực $a, b, c$:
\begin{align*}
\mathbf{a^3 + b^3 + c^3 - 3abc} &= \mathbf{(a + b + c)\big(a^2 + b^2 + c^2 - ab - bc - ca\big)} \\
&= \mathbf{\dfrac{1}{2}(a + b + c)\Big[(a - b)^2 + (b - c)^2 + (c - a)^2\Big]}
\end{align*}
\textbf{2. Cách chứng minh nhanh} \textit{(dùng hằng đẳng thức phụ $A^3 + B^3 = (A + B)^3 - 3AB(A + B)$)}:
\begin{align*}
a^3 + b^3 + c^3 - 3abc &= \big[(a + b)^3 - 3ab(a + b)\big] + c^3 - 3abc = \big[(a + b)^3 + c^3\big] - 3ab(a + b + c) \\
&= (a + b + c)^3 - 3(a + b)c(a + b + c) - 3ab(a + b + c) \\
&= (a + b + c)\big[(a + b + c)^2 - 3ac - 3bc - 3ab\big] = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).
\end{align*}
\textbf{3. Hai hệ quả ``kim cương'' (Chìa khóa mở mọi bài toán):}
\begin{itemize}[leftmargin=*, itemsep=0.5pt, topsep=0.5pt]
  \item \textbf{\color{darkred}Hệ quả 1 (Chiều thuận):} Nếu $\mathbf{a + b + c = 0}$ thì $\mathbf{a^3 + b^3 + c^3 = 3abc}$.
  \item \textbf{\color{darkred}Hệ quả 2 (Chiều đảo):} Nếu $\mathbf{a^3 + b^3 + c^3 = 3abc}$ thì \textbf{hoặc $\mathbf{a + b + c = 0}$}, \textbf{hoặc $\mathbf{a = b = c}$}.
\end{itemize}
\end{khungpp}

\vspace{1.8mm}

\noindent\textbf{\color{mainblue}II. DẠNG 1: PHÂN TÍCH ĐA THỨC THÀNH NHÂN TỬ}
\vspace{1.0mm}

\begin{vidubox}[Ví dụ 1 (Mẫu chuẩn): Phân tích đa thức thành nhân tử $P = (x - y)^3 + (y - z)^3 + (z - x)^3$]
\textbf{Lời giải:} Đặt $a = x - y$, $b = y - z$, $c = z - x$. Ta thấy: $a + b + c = (x - y) + (y - z) + (z - x) = 0$.\\
Áp dụng Hệ quả 1 ($a + b + c = 0 \Rightarrow a^3 + b^3 + c^3 = 3abc$), ta được:
\[P = a^3 + b^3 + c^3 = 3abc = 3(x - y)(y - z)(z - x).\]
\end{vidubox}

\vspace{1.2mm}
\noindent\textbf{Luyện tập Dạng 1 — Phân tích các đa thức sau thành nhân tử:}
\vspace{0.8mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTapDS[""" + str(dk_p1) + r"""]{Bài 1.}{$A = x^3 + y^3 + 1 - 3xy$}{$(x+y+1)(x^2+y^2+1-xy-x-y)$} &
\oBaiTapDS[""" + str(dk_p1) + r"""]{Bài 2.}{$B = 8x^3 + y^3 - 27 + 18xy$}{$(2x+y-3)(4x^2+y^2+9-2xy+6x+3y)$} \\
\hline
\oBaiTapDS[""" + str(dk_p1_r2) + r"""]{Bài 3.}{$C = (a + b - 2c)^3 + (b + c - 2a)^3 + (c + a - 2b)^3$}{$3(a+b-2c)(b+c-2a)(c+a-2b)$} &
\oBaiTapDS[""" + str(dk_p1_r2) + r"""]{Bài 4.}{$D = (x^2 - y^2)^3 + (y^2 - z^2)^3 + (z^2 - x^2)^3$}{$3(x-y)(x+y)(y-z)(y+z)(z-x)(z+x)$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 2/4: DẠNG 2: TÍNH GIÁ TRỊ BIỂU THỨC (GỒM BÀI MẪU TRONG ẢNH)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{\color{mainblue}HẰNG ĐẲNG THỨC $a^3 + b^3 + c^3 - 3abc$ \;|\; DẠNG 2: TÍNH GIÁ TRỊ BIỂU THỨC} & \textbf{Trang 2/4} \\
\hline
\end{tabularx}

\vspace{1.5mm}

\begin{khungluuy}[CẢNH BÁO TRÁNH BẪY MẤT ĐIỂM Ở DẠNG 2]
\begin{itemize}[leftmargin=*, itemsep=0.5pt, topsep=0pt]
  \item Khi đề bài cho $x^3 + y^3 + z^3 = 3xyz$ mà \textbf{KHÔNG} cho thêm $x + y + z \ne 0$ (hoặc $x, y, z > 0$), học sinh \textbf{BẮT BUỘC phải chia đủ 2 trường hợp}: \textbf{TH1:} $x + y + z = 0$ và \textbf{TH2:} $x = y = z$. Thiếu một trường hợp sẽ bị mất nửa số điểm!
  \item Khi gặp giả thiết nghịch đảo $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 0$, hãy đặt $x = \dfrac{1}{a}, y = \dfrac{1}{b}, z = \dfrac{1}{c}$ để đưa về $x + y + z = 0 \Rightarrow x^3 + y^3 + z^3 = 3xyz$.
\end{itemize}
\end{khungluuy}

\vspace{1.5mm}

\begin{vidubox}[Ví dụ 2 (Bài mẫu kinh điển): Cho $x, y, z \ne 0$ và $x^3 + y^3 + z^3 = 3xyz$. Tính $A = \left(1 + \dfrac{x}{y}\right)\left(1 + \dfrac{y}{z}\right)\left(1 + \dfrac{z}{x}\right)$]
\textbf{Lời giải:} Quy đồng biểu thức cần tính: $A = \dfrac{x + y}{y} \cdot \dfrac{y + z}{z} \cdot \dfrac{z + x}{x} = \dfrac{(x + y)(y + z)(z + x)}{xyz}$.\\
Từ giả thiết $x^3 + y^3 + z^3 = 3xyz \iff (x + y + z)\cdot\dfrac{1}{2}\big[(x - y)^2 + (y - z)^2 + (z - x)^2\big] = 0$. Ta xét 2 trường hợp:
\begin{itemize}[leftmargin=*, itemsep=0.4pt, topsep=0.4pt]
  \item \textbf{Trường hợp 1:} $x + y + z = 0 \implies x + y = -z;\; y + z = -x;\; z + x = -y$. Khi đó: $A = \dfrac{(-z)(-x)(-y)}{xyz} = \dfrac{-xyz}{xyz} = -1$.
  \item \textbf{Trường hợp 2:} $(x - y)^2 + (y - z)^2 + (z - x)^2 = 0 \iff x = y = z \ne 0$. Khi đó: $A = (1 + 1)(1 + 1)(1 + 1) = 8$.
\end{itemize}
\textbf{Kết luận:} Vậy $A = -1$ (nếu $x + y + z = 0$) hoặc $A = 8$ (nếu $x = y = z$).
\end{vidubox}

\vspace{1.5mm}
\noindent\textbf{Luyện tập Dạng 2 — Tính giá trị biểu thức từ điều kiện lập phương:}
\vspace{0.8mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTapDS[""" + str(dk_p2) + r"""]{Bài 5.}{Cho $a, b, c \ne 0$ thỏa mãn $a^3 + b^3 + c^3 = 3abc$ và $a + b + c \ne 0$. Tính $M = \dfrac{a^2 + b^2 + c^2}{(a + b + c)^2}$.}{$M = \frac{1}{3}$} &
\oBaiTapDS[""" + str(dk_p2) + r"""]{Bài 6.}{Cho $x, y, z \ne 0$ thỏa mãn $x + y + z = 0$. Tính giá trị $N = \dfrac{xy + yz + zx}{x^2 + y^2 + z^2}$ và $K = \dfrac{x^3 + y^3 + z^3}{xyz}$.}{$N = -\frac{1}{2};\; K = 3$} \\
\hline
\oBaiTapDS[""" + str(dk_p2) + r"""]{Bài 7.}{Cho $a, b, c \ne 0$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 0$. Tính giá trị biểu thức $P = \dfrac{bc}{a^2} + \dfrac{ca}{b^2} + \dfrac{ab}{c^2}$.}{$P = 3$} &
\oBaiTapDS[""" + str(dk_p2) + r"""]{Bài 8.}{Cho $x, y, z \ne 0$ thỏa mãn $x^3 + y^3 + z^3 = 3xyz$ và $x+y, y+z, z+x \ne 0$.\par\vspace{1.0mm}Tính $R = \dfrac{x}{y+z} + \dfrac{y}{z+x} + \dfrac{z}{x+y}$.}{$R = -3$ hoặc $R = \frac{3}{2}$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 3/4: DẠNG 3: GIẢI PHƯƠNG TRÌNH BẬC 3 ĐẶC BIỆT
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{\color{mainblue}HẰNG ĐẲNG THỨC $a^3 + b^3 + c^3 - 3abc$ \;|\; DẠNG 3: GIẢI PHƯƠNG TRÌNH BẬC 3} & \textbf{Trang 3/4} \\
\hline
\end{tabularx}

\vspace{1.5mm}

\begin{khungpp}[PHƯƠNG PHÁP GIẢI PHƯƠNG TRÌNH BẬC 3 BẰNG HẰNG ĐẲNG THỨC]
\begin{itemize}[leftmargin=*, itemsep=0.5pt, topsep=0pt]
  \item \textbf{Dạng 3.1 ($A^3 + B^3 + C^3 = 0$ với $A + B + C = 0$):} Biến đổi ngay về phương trình tích $3ABC = 0 \iff A = 0$ hoặc $B = 0$ hoặc $C = 0$.
  \item \textbf{Dạng 3.2 ($A^3 + B^3 = (A + B)^3$):} Chuyển vế $A^3 + B^3 + (-A - B)^3 = 0 \iff -3AB(A + B) = 0 \iff A = 0$ hoặc $B = 0$ hoặc $A + B = 0$.
  \item \textbf{Dạng 3.3 ($A^3 + B^3 + C^3 = 3ABC$):} Đưa về 2 trường hợp $A + B + C = 0$ hoặc $A = B = C$ (kiểm tra kỹ xem hệ $A = B = C$ có nghiệm chung hay vô nghiệm).
\end{itemize}
\end{khungpp}

\vspace{1.2mm}

\begin{vidubox}[Ví dụ 3 (Mẫu chuẩn): Giải phương trình $(x - 2)^3 + (2x - 3)^3 + (5 - 3x)^3 = 0$]
\textbf{Lời giải:} Đặt $A = x - 2,\; B = 2x - 3,\; C = 5 - 3x$. Nhận xét: $A + B + C = (x - 2) + (2x - 3) + (5 - 3x) = 0$.\\
Áp dụng Hệ quả 1, phương trình trở thành: $3(x - 2)(2x - 3)(5 - 3x) = 0 \iff x - 2 = 0$ hoặc $2x - 3 = 0$ hoặc $5 - 3x = 0$.\\
Giải ra $x \in \left\{2;\; \dfrac{3}{2};\; \dfrac{5}{3}\right\}$. Vậy tập nghiệm của phương trình là $S = \left\{2;\; \dfrac{3}{2};\; \dfrac{5}{3}\right\}$.
\end{vidubox}

\vspace{1.2mm}
\noindent\textbf{Luyện tập Dạng 3 — Giải các phương trình sau:}
\vspace{0.8mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTapDS[""" + str(dk_p3) + r"""]{Bài 9.}{$(x - 1)^3 + (x - 5)^3 + (6 - 2x)^3 = 0$}{$S = \{1;\; 3;\; 5\}$} &
\oBaiTapDS[""" + str(dk_p3) + r"""]{Bài 10.}{$(2x - 1)^3 + (x + 3)^3 = (3x + 2)^3$}{$S = \{-3;\; -\frac{2}{3};\; \frac{1}{2}\}$} \\
\hline
\oBaiTapDS[""" + str(dk_p3) + r"""]{Bài 11.}{$(x^2 - 3x)^3 + (2x - 2)^3 + (2 + x - x^2)^3 = 0$}{$S = \{-1;\; 0;\; 1;\; 2;\; 3\}$} &
\oBaiTapDS[""" + str(dk_p3) + r"""]{Bài 12.}{$(x - 3)^3 + (x - 5)^3 = (2x - 8)^3$}{$S = \{3;\; 4;\; 5\}$} \\
\hline
\oBaiTapDS[""" + str(dk_p3_r3) + r"""]{Bài 13.}{$x^3 + 8 + (x - 2)^3 = 6x(x - 2)$}{$S = \{0\}$} &
\oBaiTapDS[""" + str(dk_p3_r3) + r"""]{Bài 14.}{$(x + 1)^3 + (2x - 1)^3 + (5 - x)^3$\par$= 3(x + 1)(2x - 1)(5 - x)$}{$S = \{-\frac{5}{2};\; 2\}$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 4/4: DẠNG 4: CHỨNG MINH ĐẲNG THỨC, CHIA HẾT & BẤT ĐẲNG THỨC / CỰC TRỊ
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{\color{mainblue}HẰNG ĐẲNG THỨC $a^3 + b^3 + c^3 - 3abc$ \;|\; DẠNG 4: NÂNG CAO HSG 9+} & \textbf{Trang 4/4} \\
\hline
\end{tabularx}

\vspace{1.5mm}

\begin{khungpp}[PHƯƠNG PHÁP TƯ DUY DẠNG 4 (CHỨNG MINH, SỐ HỌC \& CỰC TRỊ)]
\begin{itemize}[leftmargin=*, itemsep=0.5pt, topsep=0pt]
  \item \textbf{Bất đẳng thức hệ quả (cực quan trọng cho lớp 8 – 9):} Với mọi số thực không âm $a, b, c \ge 0$ (hoặc $a + b + c \ge 0$), từ $a^3 + b^3 + c^3 - 3abc = \dfrac{1}{2}(a + b + c)\big[(a - b)^2 + (b - c)^2 + (c - a)^2\big] \ge 0$, suy ra:
  \[\mathbf{a^3 + b^3 + c^3 \ge 3abc} \qquad \text{(dấu ``='' xảy ra khi và chỉ khi } a = b = c \text{ hoặc } a + b + c = 0\text{).}\]
  \item \textbf{Ứng dụng Số học (Chia hết):} Tách $a^3 + b^3 + c^3 = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) + 3abc$, rồi xét tính chẵn lẻ của $a, b, c$ để chứng minh $3abc \;\vdots\; 6$.
  \item \textbf{Ứng dụng Cực trị:} Kết hợp $x^3 + y^3 + z^3 \ge 3xyz$ với hằng đẳng thức bình phương $t + \dfrac{1}{t} - 2 = \dfrac{(t - 1)^2}{t} \ge 0$ ($t > 0$) để tìm GTNN mà không cần vượt chương trình lớp 8.
\end{itemize}
\end{khungpp}

\vspace{1.5mm}
\noindent\textbf{Luyện tập Dạng 4 — Các bài toán chọn lọc HSG Toán 8 \& Câu điểm 9–10:}
\vspace{0.8mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTapDS[""" + str(dk_p4) + r"""]{Bài 15 (Đẳng thức).}{Cho ba số thực $a, b, c$ thỏa mãn $a^3 + b^3 + c^3 = 3abc$ và $a + b + c \ne 0$. Chứng minh rằng:
\[\left(\dfrac{a + b + c}{3}\right)^3 = \dfrac{a^3 + b^3 + c^3}{3}.\]}{Chỉ ra $a = b = c$} &
\oBaiTapDS[""" + str(dk_p4) + r"""]{Bài 16 (Chia hết).}{Chứng minh rằng với mọi số nguyên $a, b, c$, nếu $a + b + c$ chia hết cho $6$ thì $a^3 + b^3 + c^3$ cũng chia hết cho $6$.}{Chứng minh $3abc \;\vdots\; 6$} \\
\hline
\oBaiTapDS[""" + str(dk_p4_r2) + r"""]{Bài 17 (Bất đẳng thức).}{Cho các số thực dương $a, b, c > 0$. Chứng minh rằng:
\[a^3 + b^3 + c^3 \ge 3abc,\]
từ đó suy ra $\dfrac{a^2}{bc} + \dfrac{b^2}{ca} + \dfrac{c^2}{ab} \ge 3$.}{Dấu ``='' $\Leftrightarrow a = b = c$} &
\oBaiTapDS[""" + str(dk_p4_r2) + r"""]{Bài 18 (Cực trị — 10đ).}{Cho ba số thực dương $x, y, z > 0$. Tìm giá trị nhỏ nhất của biểu thức:
\[T = x^3 + y^3 + z^3 + \dfrac{3}{xyz}.\]}{$\min T = 6 \Leftrightarrow x = y = z = 1$} \\
\hline
\end{tabularx}

\end{document}
"""
    return tex

def check_margins(pdf_path):
    doc = pymupdf.open(pdf_path)
    margins = []
    for page in doc:
        pix = page.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        gray = np.mean(img, axis=2) if pix.n >= 3 else img[:, :, 0]
        non_white = np.where(gray < 250)
        if len(non_white[0]) > 0:
            last_y = np.max(non_white[0])
            m = ((pix.h - last_y) / 150.0) * 25.4
            margins.append(m)
        else:
            margins.append(0.0)
    doc.close()
    return margins

def compile_once(tex_content, base_name):
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"],
        cwd=CUR_DIR, capture_output=True, text=True, errors="replace", timeout=30
    )
    if not os.path.exists(pdf_path):
        print("PDFLATEX ERROR:\n", res.stdout[-1500:])
        return 0, []
    reader = pypdf.PdfReader(pdf_path)
    return len(reader.pages), check_margins(pdf_path)

def main():
    base_name = "Chuyen_De_Hang_Dang_Thuc_a3_b3_c3_3abc_BanChinh"
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")

    cfg = {"dk_p1": 7, "dk_p1_r2": 8, "dk_p2": 8, "dk_p3": 6, "dk_p3_r3": 8, "dk_p4": 9, "dk_p4_r2": 10}
    print(f"Compiling with config: {cfg}")
    compile_once(build_tex(**cfg), base_name)
    pages, margins = compile_once(build_tex(**cfg), base_name)
    print(f"Total pages: {pages} (Target: 4)")
    for i, m in enumerate(margins, 1):
        status = "OK" if 9.0 <= m <= 17.5 else "WARN"
        print(f"  Page {i}/4 bottom margin: {m:.2f} mm [{status}]")

    # Try syncing main filename if not locked by PDF viewer
    orig_pdf = os.path.join(CUR_DIR, "Chuyen_De_Hang_Dang_Thuc_a3_b3_c3_3abc.pdf")
    try:
        shutil.copy2(pdf_path, orig_pdf)
        print(f"Synced to {orig_pdf}")
    except PermissionError:
        print(f"Note: {orig_pdf} is currently open in a viewer; polished PDF is at {pdf_path}")

    doc = pymupdf.open(pdf_path)
    for i in range(len(doc)):
        out_png = os.path.join(CUR_DIR, f"page_{i+1}.png")
        doc[i].get_pixmap(dpi=150).save(out_png)
        print(f"Saved {out_png}")
        if os.path.exists(BRAIN_DIR):
            shutil.copy2(out_png, os.path.join(BRAIN_DIR, f"lop8_chuyen_de_a3b3c3_p{i+1}.png"))
    doc.close()

if __name__ == "__main__":
    main()
