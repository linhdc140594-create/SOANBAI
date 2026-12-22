# -*- coding: utf-8 -*-
import os
import subprocess
import pymupdf
import numpy as np
from PIL import Image

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

def create_tex():
    tex = r'''\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{array}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage[top=0.55cm, bottom=0.55cm, left=0.75cm, right=0.75cm]{geometry}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{3pt}
\setlength{\fboxrule}{0.5pt}

% Dòng kẻ chấm mờ cự ly chuẩn viết tay học sinh THPT (18.5pt)
\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.5pt%
  \vspace{0.7mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!55}\dotfill}\par%
  }%
  \vspace{0.2mm}%
  \endgroup%
}

% Ô bài tập có dòng kẻ
\newcommand{\oBaiTap}[3][5]{%
  \vspace{0.5mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

% Khung ghi nhớ / phương pháp nổi bật đầu trang
\newcommand{\khungGhiNho}[2]{%
  \noindent\fbox{%
    \parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}{%
      \textbf{\color{blue!80!black}#1: }#2%
    }%
  }%
  \vspace{0.8mm}%
}

\begin{document}
\pagestyle{empty}

% =============================================================================
% TRANG 1: CÔNG THỨC NGUYÊN HÀM TỪNG PHẦN & ĐA THỨC x HÀM MŨ
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 1/8} \\
\textit{Trung tâm Toán Thầy Lĩnh -- Chuyên đề Lớp 12 GDPT 2018} & \textit{Tập 5: Từng phần cơ bản} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\noindent
\begin{tabularx}{\linewidth}{|X|p{3.2cm}|p{3.2cm}|}
\hline
\rule[-1.2mm]{0pt}{6.0mm}\textbf{Họ và tên:} \dotfill & \textbf{Lớp:} \dotfill & \textbf{Điểm số:} \dotfill \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{CÔNG THỨC NGUYÊN HÀM TỪNG PHẦN \& THỨ TỰ CHỌN $u$}{%
$\displaystyle\int u \, dv = u \cdot v - \int v \, du$. \quad \textit{Khẩu quyết chọn $u$:} \textbf{``Nhất Lô -- Nhì Đa -- Tam Lượng -- Tứ Mũ''} ($\ln \to P(x) \to \sin/\cos \to e^{ax+b}$).\\
$\bullet$ Dạng $\displaystyle\int P(x)e^{ax+b}\,dx$: Đặt $u = P(x) \implies du = P'(x)dx$; \quad $dv = e^{ax+b}dx \implies v = \dfrac{1}{a}e^{ax+b}$.
}

\noindent\textbf{Bài 1 (4,0 điểm). Tính các nguyên hàm dạng $x \cdot e^{ax+b}$ cơ bản sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[6]{a)}{$\displaystyle\int x e^x \, dx$} & 
\oBaiTap[6]{b)}{$\displaystyle\int x e^{2x} \, dx$} \\
\hline
\oBaiTap[6]{c)}{$\displaystyle\int x e^{-x} \, dx$} & 
\oBaiTap[6]{d)}{$\displaystyle\int x e^{3x + 1} \, dx$} \\
\hline
\end{tabularx}

\vspace{6.5mm}

\noindent\textbf{Bài 2 (4,0 điểm). Tính các nguyên hàm dạng đa thức bậc nhất $(ax+b)e^{cx+d}$ sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int (x + 2)e^x \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int (2x - 1)e^x \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int (2x + 3)e^{2x} \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int (3x - 2)e^{-x} \, dx$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 2: ĐA THỨC BẬC NHẤT x LƯỢNG GIÁC (sin, cos)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 2/8} \\
\textit{Chuyên đề: Từng phần Đa thức bậc nhất $\times$ Lượng giác ($\sin, \cos$)} & \textit{Lớp Toán Thầy Lĩnh} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{PHƯƠNG PHÁP \& CẢNH BÁO SAI DẤU LƯỢNG GIÁC}{%
$\bullet$ Theo quy tắc \textbf{``Nhì Đa -- Tam Lượng''}: Đặt $u = P(x)$, $dv = \sin(ax+b)dx$ hoặc $dv = \cos(ax+b)dx$.\\
$\bullet$ \textbf{Cảnh báo sai dấu:} $\displaystyle\int \sin(ax+b)\,dx = -\frac{1}{a}\cos(ax+b) + C$ \textit{(có dấu trừ)}; \quad $\displaystyle\int \cos(ax+b)\,dx = \frac{1}{a}\sin(ax+b) + C$.
}

\noindent\textbf{Bài 3 (4,0 điểm). Tính các nguyên hàm tích $x$ với $\sin$, $\cos$ cơ bản sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int x \sin x \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int x \cos x \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int x \sin 2x \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int x \cos 3x \, dx$} \\
\hline
\end{tabularx}

\vspace{5.0mm}

\noindent\textbf{Bài 4 (4,0 điểm). Tính các nguyên hàm đa thức bậc nhất nhân lượng giác góc $ax+b$ sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int (x + 1)\sin x \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int (2x - 1)\cos x \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int (2x + 1)\sin 2x \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int (x - 1)\cos(2x + 1) \, dx$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 3: HÀM SỐ LOGARIT (ln x VÀ ln(ax+b))
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 3/8} \\
\textit{Chuyên đề: Nguyên hàm từng phần chứa Logarit ($\ln x$ và $\ln(ax+b)$)} & \textit{Lớp Toán Thầy Lĩnh} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{QUY TẮC ``NHẤT LÔ'' \& MẸO CHỌN HẰNG SỐ $v$ TRIỆT TIÊU MẪU}{%
$\bullet$ Hễ biểu thức chứa $\ln$: Luôn ưu tiên số 1 đặt $u = \ln(\dots)$, phần còn lại là $dv = P(x)\,dx$.\\
$\bullet$ \textit{Mẹo chọn $v$:} Với $\displaystyle\int \ln(ax+b)\,dx$, đặt $u = \ln(ax+b)$, chọn $v = x + \dfrac{b}{a}$ để $v\,du = \dfrac{ax+b}{a}\cdot\dfrac{a}{ax+b}dx = dx$ rút gọn ngay!
}

\noindent\textbf{Bài 5 (4,0 điểm). Tính các nguyên hàm chứa $\ln x$ cơ bản sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int \ln x \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int x \ln x \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int x^2 \ln x \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int (2x + 1)\ln x \, dx$} \\
\hline
\end{tabularx}

\vspace{2.5mm}

\noindent\textbf{Bài 6 (4,0 điểm). Tính các nguyên hàm chứa $\ln(ax+b)$ và mẫu lũy thừa sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int \ln(x + 1) \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int \ln(2x + 3) \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int \frac{\ln x}{x^2} \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int x \ln(x + 1) \, dx$ \;\textit{\footnotesize(Gợi ý: chọn $v = \frac{x^2-1}{2}$)}} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 4: TỪNG PHẦN BẬC HAI & KỸ THUẬT "MÚA CỘT" (SƠ ĐỒ ĐƯỜNG CHÉO)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 4/8} \\
\textit{Chuyên đề: Từng phần bậc hai \& Sơ đồ đường chéo (Kỹ thuật ``Múa cột'')} & \textit{Lớp Toán Thầy Lĩnh} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{KỸ THUẬT SƠ ĐỒ ĐƯỜNG CHÉO (``MÚA CỘT'') CHO ĐA THỨC BẬC CAO}{%
$\bullet$ Khi gặp $P(x)$ bậc $2$ (hoặc $3$) nhân với $e^{ax}, \sin x, \cos x$: Từng phần 2 lần liên tiếp hoặc lập \textbf{Bảng múa cột}:\\
\phantom{$\bullet$} \textbf{Cột trái ($u$):} lấy \textit{đạo hàm} liên tiếp đến $0$; \quad \textbf{Cột phải ($dv$):} lấy \textit{nguyên hàm} liên tiếp; \quad Nhân chéo xuống và \textbf{đan dấu $+, -, +, \dots$}
}

\noindent\textbf{Bài 7 (4,0 điểm). Tính các nguyên hàm đa thức bậc hai nhân hàm số mũ sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int x^2 e^x \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int x^2 e^{-x} \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int (x^2 + 2x)e^x \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int (x^2 - 1)e^{2x} \, dx$} \\
\hline
\end{tabularx}

\vspace{5.5mm}

\noindent\textbf{Bài 8 (4,0 điểm). Tính các nguyên hàm đa thức bậc hai nhân lượng giác \& $\ln^2 x$ sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int x^2 \sin x \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int x^2 \cos x \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int (x^2 + 1)\sin x \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int \ln^2 x \, dx$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 5: LƯỢNG GIÁC ĐẶC BIỆT (1/cos^2, 1/sin^2) & HẠ BẬC KẾT HỢP
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 5/8} \\
\textit{Chuyên đề: Lượng giác đặc biệt $\frac{1}{\cos^2 x}, \frac{1}{\sin^2 x}$ \& Hạ bậc kết hợp} & \textit{Lớp Toán Thầy Lĩnh} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{BỘ CÔNG THỨC LƯỢNG GIÁC CẦN NHỚ KHI TỪNG PHẦN}{%
$\bullet$ $\displaystyle\int \frac{dx}{\cos^2 x} = \tan x + C$; \quad $\displaystyle\int \frac{dx}{\sin^2 x} = -\cot x + C$; \quad $\displaystyle\int \tan x\,dx = -\ln|\cos x| + C$; \quad $\displaystyle\int \cot x\,dx = \ln|\sin x| + C$.\\
$\bullet$ Gặp $x\sin^2 x, x\cos^2 x, x\sin x\cos x$: Dùng \textbf{hạ bậc / nhân đôi} ($\sin^2 x = \frac{1-\cos 2x}{2}$, $\cos^2 x = \frac{1+\cos 2x}{2}$) trước rồi mới từng phần!
}

\noindent\textbf{Bài 9 (4,0 điểm). Tính các nguyên hàm dạng $\dfrac{P(x)}{\cos^2(ax)}$ và $\dfrac{P(x)}{\sin^2(ax)}$ sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int \frac{x}{\cos^2 x} \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int \frac{x}{\sin^2 x} \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int \frac{2x + 1}{\cos^2 x} \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int \frac{x}{\cos^2 2x} \, dx$} \\
\hline
\end{tabularx}

\vspace{6.0mm}

\noindent\textbf{Bài 10 (4,0 điểm). Biến đổi lượng giác (nhân đôi, hạ bậc) kết hợp từng phần:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[6]{a)}{$\displaystyle\int x \sin x \cos x \, dx$} & 
\oBaiTap[6]{b)}{$\displaystyle\int x \cos^2 x \, dx$} \\
\hline
\oBaiTap[6]{c)}{$\displaystyle\int x \sin^2 x \, dx$} & 
\oBaiTap[6]{d)}{$\displaystyle\int x \tan^2 x \, dx$ \;\textit{\footnotesize(Gợi ý: $\tan^2 x = \frac{1}{\cos^2 x} - 1$)}} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 6: TỪNG PHẦN XOAY VÒNG & KẾT HỢP ĐỔI BIẾN ĐƠN GIẢN
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 6/8} \\
\textit{Chuyên đề: Nguyên hàm từng phần Xoay vòng \& Kết hợp Đổi biến nhẹ} & \textit{Lớp Toán Thầy Lĩnh} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{KỸ THUẬT TỪNG PHẦN XOAY VÒNG \& PHỐI HỢP ĐỔI BIẾN}{%
$\bullet$ \textbf{Dạng xoay vòng ($\int e^{ax}\sin bx\,dx$, $\int e^{ax}\cos bx\,dx$):} Từng phần \textbf{2 lần liên tiếp} (giữ thống nhất 1 loại hàm làm $u$ ở cả 2 lần) để xuất hiện lại $I$, sau đó chuyển vế tìm $I$.\\
$\bullet$ \textbf{Đổi biến nhẹ + từng phần:} Gặp $e^{\sqrt{x}}, \cos\sqrt{x}, x^3 e^{x^2}$ $\implies$ Đặt ẩn phụ $t = \sqrt{x}$ hoặc $t = x^2$ trước để về từng phần cơ bản.
}

\noindent\textbf{Bài 11 (4,0 điểm). Tính các nguyên hàm từng phần xoay vòng cơ bản sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int e^x \sin x \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int e^x \cos x \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int e^{2x} \sin x \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int e^{-x} \cos 2x \, dx$} \\
\hline
\end{tabularx}

\vspace{1.5mm}

\noindent\textbf{Bài 12 (4,0 điểm). Tính các nguyên hàm kết hợp đổi biến nhẹ và từng phần sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[7]{a)}{$\displaystyle\int e^{\sqrt{x}} \, dx$} & 
\oBaiTap[7]{b)}{$\displaystyle\int \cos\sqrt{x} \, dx$} \\
\hline
\oBaiTap[7]{c)}{$\displaystyle\int x^3 e^{x^2} \, dx$} & 
\oBaiTap[7]{d)}{$\displaystyle\int \frac{\ln(\ln x)}{x} \, dx$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 7: MÚA CỘT SIÊU TỐC & BÀI TOÁN HÀM ẨN TỪNG PHẦN (MỨC 8+)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 7/8} \\
\textit{Chuyên đề: Múa cột siêu tốc trắc nghiệm \& Bài toán hàm ẩn 8+} & \textit{Lớp Toán Thầy Lĩnh} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{4 KẾT QUẢ TỪNG PHẦN NHẨM NHANH \& CÔNG THỨC HÀM ẨN}{%
1) $\displaystyle\int x e^x dx = (x - 1)e^x + C$; \qquad\quad 2) $\displaystyle\int \ln x\,dx = x\ln x - x + C$;\\
3) $\displaystyle\int x\sin x\,dx = -x\cos x + \sin x + C$; \quad 4) $\displaystyle\int x\cos x\,dx = x\sin x + \cos x + C$.\\
$\bullet$ \textbf{Từng phần hàm ẩn:} $\displaystyle\int u(x)f'(x)\,dx = u(x)f(x) - \int u'(x)f(x)\,dx$.
}

\noindent\textbf{Bài 13 (4,0 điểm). Tính nhanh bằng kỹ thuật bảng múa cột (đan dấu $+, -, +, \dots$):}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[4]{a)}{$\displaystyle\int (x - 3)e^x \, dx =$} & 
\oBaiTap[4]{b)}{$\displaystyle\int (4x + 1)e^{2x} \, dx =$} \\
\hline
\oBaiTap[4]{c)}{$\displaystyle\int (2x + 3)\cos x \, dx =$} & 
\oBaiTap[4]{d)}{$\displaystyle\int x^3 e^x \, dx =$} \\
\hline
\end{tabularx}

\vspace{1.0mm}

\noindent\textbf{Bài 14 (4,0 điểm). Giải các bài toán hàm ẩn ứng dụng nguyên hàm từng phần (8+) sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.3mm}
\textbf{a) (2,0 điểm)} Biết $F(x) = x^2 e^x$ là một nguyên hàm của hàm số $f(x)$ trên $\mathbb{R}$. Hãy tính nguyên hàm $\displaystyle\int x f'(x) \, dx$ (biểu diễn kết quả tường minh theo $x$).
\par\vspace{0.2mm}
\noindent\textit{Bài giải:}\dongke{8}
\\ \hline
\vspace{0.3mm}
\textbf{b) (2,0 điểm)} Biết $F(x) = x e^x$ là một nguyên hàm của hàm số $f(x)$ trên $\mathbb{R}$. Hãy tìm họ nguyên hàm của hàm số $g(x) = (x + 1)f'(x)$ và xác định nguyên hàm $G(x)$ của $g(x)$ thỏa mãn $G(0) = 2$.
\par\vspace{0.2mm}
\noindent\textit{Bài giải:}\dongke{9}
\\ \hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 8: TÌM HẰNG SỐ C & BÀI TOÁN THỰC TẾ LIÊN MÔN
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|c|}
\hline
\textbf{PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN} & \textbf{Trang 8/8} \\
\textit{Chuyên đề: Tìm nguyên hàm $F(x)$ thỏa mãn $F(x_0)=y_0$ \& Toán thực tế} & \textit{Lớp Toán Thầy Lĩnh} \\
\hline
\end{tabularx}

\vspace{0.8mm}

\khungGhiNho{ỨNG DỤNG NGUYÊN HÀM TỪNG PHẦN TRONG BÀI TOÁN THỰC TẾ}{%
$\bullet$ Tìm họ nguyên hàm $F(x) + C$ bằng phương pháp từng phần, sau đó thay điểm $F(x_0) = y_0$ để tìm $C$.\\
$\bullet$ Vật lý chuyển động tắt dần: $s(t) = \displaystyle\int v(t)\,dt$; \quad Dược động học hấp thu thuốc: $Q(t) = \displaystyle\int Q'(t)\,dt$.
}

\noindent\textbf{Bài 15 (4,0 điểm). Tìm nguyên hàm $F(x)$ thỏa mãn điều kiện ban đầu:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\oBaiTap[9]{a)}{Tìm $F(x)$ của $f(x) = (2x + 1)e^x$, biết rằng $F(0) = 5$.} & 
\oBaiTap[9]{b)}{Tìm $F(x)$ của $f(x) = x\ln x$ ($x > 0$), biết đồ thị đi qua $M(1; 2)$.} \\
\hline
\end{tabularx}

\vspace{1.0mm}

\noindent\textbf{Bài 16 (4,0 điểm). Giải quyết các bài toán thực tế liên môn (Vật lý \& Y học) sau:}
\vspace{0.3mm}

\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.4mm}
\textbf{a) (2,0 điểm) [Vật lý -- Chuyển động chịu lực cản tắt dần]} Một xe thử nghiệm chạy trên đường ray thẳng có vận tốc tức thời sau $t$ giây ($t \ge 0$) được mô tả bởi công thức $v(t) = 20 t e^{-0{,}5t}\text{ (m/s)}$. Biết tại thời điểm ban đầu $t = 0$, xe ở vị trí xuất phát $s(0) = 0\text{ m}$.\par
\textit{1)} Thiết lập hàm quãng đường $s(t)$ của xe theo thời gian $t$.\par
\textit{2)} Tính quãng đường xe đi được sau $4$ giây đầu tiên (làm tròn kết quả đến hàng phần chục).
\par\vspace{0.2mm}
\noindent\textit{Bài giải:}\dongke{8}
\\ \hline
\vspace{0.4mm}
\textbf{b) (2,0 điểm) [Y học -- Tốc độ hấp thu dược chất]} Trong một thí nghiệm dược động học, tốc độ hấp thu dược chất vào mô sau $t$ giờ ($t \ge 0$) được mô tả bởi hàm số $Q'(t) = 10\ln(t + 1)\text{ (mg/giờ)}$. Biết tại thời điểm bắt đầu ($t = 0$), lượng dược chất hấp thu bằng $0$ ($Q(0) = 0$).\par
\textit{1)} Xác định hàm số tổng lượng dược chất hấp thu $Q(t)$ theo thời gian $t$.\par
\textit{2)} Tính tổng lượng dược chất hấp thu sau $3$ giờ (làm tròn kết quả đến $2$ chữ số thập phân).
\par\vspace{0.2mm}
\noindent\textit{Bài giải:}\dongke{8}
\\ \hline
\end{tabularx}

\end{document}
'''
    return tex

def check_margins(pdf_path):
    doc = pymupdf.open(pdf_path)
    print(f"Total pages: {len(doc)}")
    
    margins = []
    for page_idx in range(len(doc)):
        pix = doc[page_idx].get_pixmap(dpi=150)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples).convert("L")
        arr = np.array(img)
        h, w = arr.shape
        non_white = np.where(arr < 250)[0]
        if len(non_white) > 0:
            last_row = non_white[-1]
            margin_bottom_px = h - last_row
            margin_bottom_mm = (margin_bottom_px / 150) * 25.4
            print(f"Page {page_idx+1} bottom margin: {margin_bottom_mm:.2f} mm")
            margins.append(margin_bottom_mm)
        else:
            print(f"Page {page_idx+1}: empty!")
            margins.append(0.0)

        # Export preview PNGs for pages 1..4 (and 5..8 if needed)
        if page_idx < 4:
            p_path = os.path.join(CUR_DIR, f"page_buoi05_{page_idx+1}.png")
            pix.save(p_path)
    doc.close()
    return margins

def main():
    tex_content = create_tex()
    tex_path = os.path.join(CUR_DIR, "Phieu_Luyen_Tap_Nguyen_Ham_Buoi_05.tex")
    pdf_path = os.path.join(CUR_DIR, "Phieu_Luyen_Tap_Nguyen_Ham_Buoi_05.pdf")
    
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print("Generated TeX file:", tex_path)
    
    cmd = ["pdflatex", "-interaction=nonstopmode", "Phieu_Luyen_Tap_Nguyen_Ham_Buoi_05.tex"]
    res = subprocess.run(cmd, cwd=CUR_DIR, capture_output=True, text=True, errors="replace")
    if res.returncode == 0:
        print("Compiled PDF successfully with return code 0!")
    else:
        print(f"Compilation warning/code: {res.returncode}")
        for line in res.stdout.splitlines():
            if "!" in line or "Error" in line:
                print(line)
        
    if os.path.exists(pdf_path):
        margins = check_margins(pdf_path)
        print("Margins check completed:", [round(m, 2) for m in margins])

if __name__ == "__main__":
    main()
