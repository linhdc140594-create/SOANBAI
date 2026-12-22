# -*- coding: utf-8 -*-
import os
import subprocess
import pymupdf
import numpy as np
from PIL import Image

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def build_bai_giang_4dangs_8y():
    tex = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=0.6cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage[dethi]{ex_test}

\setlength{\parskip}{0pt}

% Dòng kẻ chấm mờ chuẩn viết tay
\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.5pt%
  \vspace{0.8mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!60}\dotfill}\par%
  }%
  \vspace{0.4mm}%
  \endgroup%
}

% Định nghĩa ô bài tập tự luận trong bảng
\newcommand{\oBaiTap}[3][6]{%
  \vspace{0.8mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\begin{document}
\pagestyle{empty}

% =============================================================================
% TRANG 1/4: DẠNG 1: THỰC HIỆN PHÉP TÍNH (8 Ý - 4 HÀNG x 2 CỘT)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{PHIẾU BÀI GIẢNG \& RÈN LUYỆN TOÁN 6 -- TUẦN 13 -- BUỔI 1} & \textbf{Trang 1/4} \\
\hline
\end{tabularx}

\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.2mm}
\textbf{Họ và tên:} \dotfill\quad \textbf{Lớp:} \dots\dots\dots\quad \textbf{Ngày học:} \dots\dots/\dots\dots/2026\quad \textbf{Chủ đề:} \textit{Phép chia hết, Ước \& Bội trong $\mathbb{Z}$} \\
\hline
\end{tabularx}

\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.2mm}
\textbf{\large [BÍ KÍP CỐT LÕI \& BẪY SAI LẦM CẦN TRÁNH]}\par\vspace{0.2mm}
$\blacktriangleright$ \textbf{Dấu phép chia:} Cùng dấu ra dương: $(-) : (-) = (+)$; Khác dấu ra âm: $(-) : (+) = (-)$ và $(+) : (-) = (-)$.\par
$\blacktriangleright$ \textbf{Bẫy lũy thừa số âm:} $(-a)^{2n} > 0$ (mũ chẵn ra dương); $(-a)^{2n+1} < 0$ (mũ lẻ ra âm). Chú ý: $(-3)^2 = 9$ nhưng $-3^2 = -9$.\par
$\blacktriangleright$ \textbf{Thứ tự tính:} Ngoặc $(\,) \to [\,] \to \{\,\}$. Phép tính: Lũy thừa $\to$ Nhân / Chia $\to$ Cộng / Trừ. \\
\hline
\end{tabularx}

\vspace{1.0mm}
\noindent\textbf{\large I. DẠNG 1: THỰC HIỆN PHÉP TÍNH (TÍNH NHANH, TÍNH HỢP LÝ -- 8 Ý)}
\vspace{0.4mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\multicolumn{1}{|c|}{\textbf{Cột A: Thầy hướng dẫn mẫu (I Do)}} & \multicolumn{1}{c|}{\textbf{Cột B: Học sinh tự luyện (You Do)}} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 1.}}{$(-48) : 6 - (-15)$} & \oBaiTap[6]{\textbf{Luyện tập 1.}}{$(-63) : 7 - (-20)$} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 2.}}{$(-2)^4 + (-5)^2 - (-100) : (-5)$} & \oBaiTap[6]{\textbf{Luyện tập 2.}}{$(-3)^4 + (-2)^3 - (-120) : (-6)$} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 3.}}{$(-18) \cdot 35 + (-18) \cdot 65$} & \oBaiTap[6]{\textbf{Luyện tập 3.}}{$(-24) \cdot 47 + (-24) \cdot 53$} \\
\hline
\oBaiTap[5]{\textbf{Ví dụ 4.}}{$120 : [45 - (15 - 10)] + 25 \cdot (-4)$} & \oBaiTap[5]{\textbf{Luyện tập 4.}}{$160 : [50 - (20 - 10)] + 35 \cdot (-2)$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 2/4: DẠNG 2: ƯỚC VÀ BỘI CỦA SỐ NGUYÊN (8 Ý - 4 HÀNG x 2 CỘT)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{PHIẾU BÀI GIẢNG \& RÈN LUYỆN TOÁN 6 -- TUẦN 13 -- BUỔI 1} & \textbf{Trang 2/4} \\
\hline
\end{tabularx}

\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.2mm}
\textbf{\large [KIẾN THỨC CẦN NHỚ VỀ ƯỚC VÀ BỘI TRONG $\mathbb{Z}$]}\par\vspace{0.2mm}
$\blacktriangleright$ Cho $a, b \in \mathbb{Z}$ ($b \ne 0$). Nếu có số nguyên $q$ sao cho $a = b \cdot q$ thì $a$ là \textbf{bội} của $b$, và $b$ là \textbf{ước} của $a$.\par
$\blacktriangleright$ Nếu $b$ là ước của $a$ thì $-b$ cũng là ước của $a$. Ví dụ: $\text{Ư}(6) = \{\pm 1; \pm 2; \pm 3; \pm 6\}$ (gồm cả ước âm và ước dương!).\par
$\blacktriangleright$ Số $0$ là bội của mọi số nguyên khác $0$. Số $0$ không phải là ước của bất kỳ số nguyên nào. Các số $1$ và $-1$ là ước của mọi số nguyên. \\
\hline
\end{tabularx}

\vspace{1.0mm}
\noindent\textbf{\large II. DẠNG 2: ƯỚC VÀ BỘI CỦA SỐ NGUYÊN (8 Ý)}
\vspace{0.4mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\multicolumn{1}{|c|}{\textbf{Cột A: Thầy hướng dẫn mẫu (I Do)}} & \multicolumn{1}{c|}{\textbf{Cột B: Học sinh tự luyện (You Do)}} \\
\hline
\oBaiTap[7]{\textbf{Ví dụ 1.} Tìm tất cả các ước nguyên:}{Số $-12$} & \oBaiTap[7]{\textbf{Luyện tập 1.} Tìm tất cả các ước nguyên:}{Số $-18$} \\
\hline
\oBaiTap[7]{\textbf{Ví dụ 2.} Liệt kê các ước nguyên dương:}{Số $-20$} & \oBaiTap[7]{\textbf{Luyện tập 2.} Liệt kê các ước nguyên âm:}{Số $24$} \\
\hline
\oBaiTap[5]{\textbf{Ví dụ 3.} Tìm $x \in \text{B}(4)$ thỏa mãn:}{$-12 \le x < 8$} & \oBaiTap[5]{\textbf{Luyện tập 3.} Tìm $x \in \text{B}(5)$ thỏa mãn:}{$-15 < x \le 10$} \\
\hline
\oBaiTap[5]{\textbf{Ví dụ 4.} Tìm $x \in \text{Ư}(15)$ thỏa mãn:}{$-3 < x \le 5$} & \oBaiTap[5]{\textbf{Luyện tập 4.} Tìm $x \in \text{Ư}(16)$ thỏa mãn:}{$-4 \le x < 8$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 3/4: DẠNG 3: BÀI TOÁN TÌM SỐ NGUYÊN X (8 Ý - 4 HÀNG x 2 CỘT)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{PHIẾU BÀI GIẢNG \& RÈN LUYỆN TOÁN 6 -- TUẦN 13 -- BUỔI 1} & \textbf{Trang 3/4} \\
\hline
\end{tabularx}

\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.2mm}
\textbf{\large [QUY TẮC VÀNG KHI GIẢI BÀI TOÁN TÌM $X$ TRONG $\mathbb{Z}$]}\par\vspace{0.2mm}
$\blacktriangleright$ \textbf{Quy tắc chuyển vế:} Chuyển một số hạng sang vế kia phải \textbf{đổi dấu}: $(+)$ đổi thành $(-)$, $(-)$ đổi thành $(+)$.\par
$\blacktriangleright$ \textbf{Tìm thừa số / số chia:} $a \cdot x = b \Rightarrow x = b : a$. Chú ý quy tắc chia số nguyên cùng dấu / khác dấu.\par
$\blacktriangleright$ \textbf{Tích bằng 0:} $A \cdot B = 0 \iff A = 0$ hoặc $B = 0$. (Chia 2 trường hợp rõ ràng, không được bỏ sót nghiệm!). \\
\hline
\end{tabularx}

\vspace{1.0mm}
\noindent\textbf{\large III. DẠNG 3: BÀI TOÁN TÌM SỐ NGUYÊN $X$ (8 Ý)}
\vspace{0.4mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\multicolumn{1}{|c|}{\textbf{Cột A: Thầy hướng dẫn mẫu (I Do)}} & \multicolumn{1}{c|}{\textbf{Cột B: Học sinh tự luyện (You Do)}} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 1.}}{$(-4) \cdot x = 36$} & \oBaiTap[6]{\textbf{Luyện tập 1.}}{$(-7) \cdot x = -49$} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 2.}}{$3x - 12 = -27$} & \oBaiTap[6]{\textbf{Luyện tập 2.}}{$5x + 35 = -15$} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 3.}}{$25 - (x + 8) = -14$} & \oBaiTap[6]{\textbf{Luyện tập 3.}}{$40 - (2x - 6) = 18$} \\
\hline
\oBaiTap[8]{\textbf{Ví dụ 4.}}{$(x - 3)(x + 5) = 0$} & \oBaiTap[8]{\textbf{Luyện tập 4.}}{$(2x - 8)(x + 6) = 0$} \\
\hline
\end{tabularx}

\newpage

% =============================================================================
% TRANG 4/4: DẠNG 4: TOÁN THỰC TẾ & CHUYÊN ĐỀ ĐIỂM 10 (8 Ý - 4 HÀNG x 2 CỘT)
% =============================================================================
\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{PHIẾU BÀI GIẢNG \& RÈN LUYỆN TOÁN 6 -- TUẦN 13 -- BUỔI 1} & \textbf{Trang 4/4} \\
\hline
\end{tabularx}

\vspace{0.8mm}
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.2mm}
\textbf{\large [PHƯƠNG PHÁP TÁCH PHẦN NGUYÊN -- CHINH PHỤC CÂU ĐIỂM 10]}\par\vspace{0.2mm}
$\blacktriangleright$ \textbf{Dạng mẫu số nguyên:} $\dfrac{k}{n - a} \in \mathbb{Z} \iff (n - a) \in \text{Ư}(k)$. Lập bảng giá trị ước của $k$ để tìm $n$.\par
$\blacktriangleright$ \textbf{Dạng tử chứa $n$:} $\dfrac{an + b}{n + c} = \dfrac{a(n + c) + (b - ac)}{n + c} = a + \dfrac{r}{n + c} \in \mathbb{Z} \iff (n + c) \in \text{Ư}(r)$. \\
\hline
\end{tabularx}

\vspace{1.0mm}
\noindent\textbf{\large IV. DẠNG 4: TOÁN THỰC TẾ \& CHUYÊN ĐỀ ĐIỂM 10 (8 Ý)}
\vspace{0.4mm}

\noindent
\begin{tabularx}{\linewidth}{|X|X|}
\hline
\multicolumn{1}{|c|}{\textbf{Cột A: Thầy hướng dẫn mẫu (I Do)}} & \multicolumn{1}{c|}{\textbf{Cột B: Học sinh tự luyện (You Do)}} \\
\hline
\oBaiTap[5]{\textbf{Ví dụ 1 (Chia đều tài chính).}}{Một nhóm 4 bạn kinh doanh. Tháng 1 lỗ $120$ nghìn ($-120$), tháng 2 thu lãi $40$ nghìn. Hỏi sau 2 tháng chia đều mỗi bạn bù bao nhiêu nghìn?} & \oBaiTap[5]{\textbf{Luyện tập 1 (Lợi nhuận áo).}}{Cửa hàng nhập 100 áo, bán 70 áo lãi 40 nghìn/áo ($+40$), bán 30 áo chịu lỗ 20 nghìn/áo ($-20$). Tính tổng lợi nhuận cả 2 đợt?} \\
\hline
\oBaiTap[5]{\textbf{Ví dụ 2 (Nhiệt độ kho lạnh).}}{Nhiệt độ kho đông ban đầu là $-4^\circ\text{C}$, giảm đều $3^\circ\text{C}$/giờ trong 5 giờ liên tục. Tính nhiệt độ kho lạnh sau 5 giờ?} & \oBaiTap[5]{\textbf{Luyện tập 2 (Độ cao tàu ngầm).}}{Một tàu ngầm đang ở độ sâu $-25\text{ m}$, lặn sâu thêm $4\text{ m}$/phút trong 8 phút. Tính độ cao của tàu ngầm lúc này?} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 3 (Phân số nguyên).}}{Tìm $n \in \mathbb{Z}$ để phân số sau nhận giá trị nguyên: $A = \dfrac{5}{n - 2}$.} & \oBaiTap[6]{\textbf{Luyện tập 3 (Phân số nguyên).}}{Tìm $n \in \mathbb{Z}$ để phân số sau nhận giá trị nguyên: $B = \dfrac{7}{n + 3}$.} \\
\hline
\oBaiTap[6]{\textbf{Ví dụ 4 (Điểm 10 nâng cao).}}{Tìm $n \in \mathbb{Z}$ để phân số sau nhận giá trị nguyên: $C = \dfrac{2n + 5}{n + 1}$.} & \oBaiTap[6]{\textbf{Luyện tập 4 (Điểm 10 nâng cao).}}{Tìm $n \in \mathbb{Z}$ để phân số sau nhận giá trị nguyên: $D = \dfrac{3n + 8}{n + 2}$.} \\
\hline
\end{tabularx}

\end{document}
'''
    tex_path = os.path.join(CUR_DIR, 'Bai_Giang_Tuan_13_Buoi_01.tex')
    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(tex)
    print(f'Saved {tex_path}')
    
    cmd = ['pdflatex', '-interaction=nonstopmode', 'Bai_Giang_Tuan_13_Buoi_01.tex']
    subprocess.run(cmd, cwd=CUR_DIR, capture_output=True)
    subprocess.run(cmd, cwd=CUR_DIR, capture_output=True)
    
    pdf_path = os.path.join(CUR_DIR, 'Bai_Giang_Tuan_13_Buoi_01.pdf')
    if not os.path.exists(pdf_path):
        print('Error compiling PDF!')
        return
        
    doc = pymupdf.open(pdf_path)
    print('TOTAL PAGES:', len(doc))
    for i in range(len(doc)):
        page = doc[i]
        blocks = page.get_text('blocks')
        content_blocks = [b for b in blocks if b[4].strip()]
        max_y1 = max(b[3] for b in content_blocks)
        margin_bottom_mm = (842 - max_y1) * 25.4 / 72
        print(f'Page {i+1}: bottom margin = {margin_bottom_mm:.2f} mm')
        pix = page.get_pixmap(dpi=150)
        img_name = f'page_bg_{i+1}.png'
        pix.save(os.path.join(CUR_DIR, img_name))
        pix.save(os.path.join(BRAIN_DIR, img_name))
        print(f'Rendered {img_name}')
    doc.close()

if __name__ == '__main__':
    build_bai_giang_4dangs_8y()
