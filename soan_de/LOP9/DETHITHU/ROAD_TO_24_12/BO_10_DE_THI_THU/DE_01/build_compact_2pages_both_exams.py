# -*- coding: utf-8 -*-
import os
import subprocess
import pymupdf
from PIL import Image

CUR_DIR = r"d:/GitHub/SOANBAI-main/LOP9/DETHITHU/ROAD_TO_24_12/BO_10_DE_THI_THU/DE_01"
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def get_tex_101():
    return r'''\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=1.1cm, bottom=1.2cm, left=1.3cm, right=1.3cm]{geometry}

\setlength{\parskip}{1.5pt}
\setlength{\parindent}{0pt}

\begin{document}

% Header tinh gon 2 dong
\noindent
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lr@{}}
\textbf{CHÙA HƯƠNG SƠN -- ÔN THI VÀO 10} & \textbf{ĐỀ THI THỬ VÀO LỚP 10 -- MÃ ĐỀ: 101} \\
\textit{Môn: TOÁN 9 (Thời gian: 90 phút -- Đề gồm 02 trang)} & \textit{Họ tên: \dotfill SBD: \dotfill} \\
\end{tabular*}

\vspace{0.8mm}\hrule\vspace{1.2mm}

\noindent
\textbf{\large I. TRẮC NGHIỆM KHÁCH QUAN (7,0 điểm)}

\vspace{0.6mm}
\noindent
\textbf{Phần 1. Trắc nghiệm nhiều lựa chọn (3,0 điểm).} \textit{Từ câu 1 đến 12, chọn đáp án đúng nhất ghi vào phiếu làm bài.}

\vspace{0.8mm}
\textbf{Câu 1.} Giá trị của biểu thức $3\sqrt{8} - \sqrt{50} + \sqrt{2}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $2\sqrt{2}$. & \textbf{B.} $-2\sqrt{2}$. & \textbf{C.} $4\sqrt{2}$. & \textbf{D.} $0$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 2.} Cho tam giác $MNP$ vuông tại $M$, góc nhọn $\widehat{P} = \beta$. Khẳng định nào sau đây là đúng?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $\sin \beta = \dfrac{MN}{NP}$. & \textbf{B.} $\cos \beta = \dfrac{MN}{NP}$. & \textbf{C.} $\tan \beta = \dfrac{MP}{MN}$. & \textbf{D.} $\cot \beta = \dfrac{MN}{MP}$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 3.} Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $2x^2 - 3 > 0$. & \textbf{B.} $0x + 5 \le 0$. & \textbf{C.} $-4x + 7 < 0$. & \textbf{D.} $\dfrac{2}{x} - 1 \ge 0$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 4.} Nếu $a < b$ thì bất đẳng thức nào sau đây luôn đúng?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $-3a < -3b$. & \textbf{B.} $2a + 1 < 2b + 1$. & \textbf{C.} $a - 5 > b - 5$. & \textbf{D.} $-a + 2 < -b + 2$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 5.} Căn bậc hai số học của số 81 là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $9$ và $-9$. & \textbf{B.} $9$. & \textbf{C.} $-9$. & \textbf{D.} $81$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 6.} Điều kiện xác định của căn thức $\sqrt{6 - 2x}$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $x \le 3$. & \textbf{B.} $x \ge 3$. & \textbf{C.} $x < 3$. & \textbf{D.} $x > 3$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 7.} Với mọi số thực $x \ge 5$, giá trị của biểu thức $\sqrt{(x - 5)^2} + 2$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $x - 3$. & \textbf{B.} $3 - x$. & \textbf{C.} $x + 7$. & \textbf{D.} $7 - x$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 8.} Giá trị của $\sqrt[3]{-125}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $5$. & \textbf{B.} $-5$. & \textbf{C.} $\pm 5$. & \textbf{D.} $-25$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 9.} Trong đường tròn $(O; R)$, công thức tính diện tích hình quạt tròn bán kính $R$, cung $n^\circ$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $S = \dfrac{\pi R n}{180}$. & \textbf{B.} $S = \dfrac{\pi R^2 n}{180}$. & \textbf{C.} $S = \dfrac{\pi R^2 n}{360}$. & \textbf{D.} $S = \dfrac{\pi R n}{360}$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 10.} Cho đường tròn $(O; 5\text{ cm})$ và đường thẳng $a$. Gọi $d$ là khoảng cách từ $O$ đến $a$. Đường thẳng $a$ cắt đường tròn $(O)$ khi\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $d < 5\text{ cm}$. & \textbf{B.} $d = 5\text{ cm}$. & \textbf{C.} $d > 5\text{ cm}$. & \textbf{D.} $d \ge 5\text{ cm}$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 11.} Cho hai đường tròn $(O; 8\text{ cm})$ và $(O'; 3\text{ cm})$ có $OO' = 5\text{ cm}$. Vị trí tương đối của hai đường tròn là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} Cắt nhau. & \textbf{B.} Tiếp xúc ngoài. & \textbf{C.} Tiếp xúc trong. & \textbf{D.} Ở ngoài nhau.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 12.} Trên đường tròn $(O)$, cho góc ở tâm $\widehat{AOB} = 70^\circ$. Số đo cung lớn $AB$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $70^\circ$. & \textbf{B.} $110^\circ$. & \textbf{C.} $140^\circ$. & \textbf{D.} $290^\circ$.
\end{tabularx}

\vspace{1.2mm}
\noindent
\textbf{Phần 2. Trắc nghiệm Đúng -- Sai (2,0 điểm).} \textit{Trong mỗi ý a), b), c), d) ở câu 13 và 14, thí sinh chọn Đúng hoặc Sai.}

\vspace{0.6mm}
\textbf{Câu 13.} Xét bài toán: ``Hai xưởng may được giao kế hoạch may tổng cộng $700$ bộ quần áo bảo hộ. Nhờ cải tiến kỹ thuật, xưởng 1 vượt mức $15\%$, xưởng 2 vượt mức $20\%$ nên cả hai xưởng may được $820$ bộ quần áo. Gọi số bộ xưởng 1 và xưởng 2 phải may theo kế hoạch lần lượt là $x$ và $y$ ($x, y \in \mathbb{N}^*, x, y < 700$).''\\
Xét tính đúng sai của các khẳng định sau:
\vspace{0.4mm}
\begin{center}
\renewcommand{\arraystretch}{0.92}
\begin{tabularx}{\linewidth}{|X|c|c|}
\hline
\textbf{Khẳng định} & \textbf{Đúng} & \textbf{Sai} \\
\hline
a) Theo kế hoạch, hai xưởng may $700$ bộ nên ta có phương trình: $x + y = 700$. & & \\
\hline
b) Số bộ quần áo xưởng 1 và xưởng 2 làm được trong thực tế lần lượt là $1{,}15x$ và $1{,}2y$. & & \\
\hline
c) Hệ phương trình biểu thị mối quan hệ giữa $x$ và $y$ là: $\begin{cases} x + y = 700 \\ 1{,}15x + 1{,}2y = 800 \end{cases}$. & & \\
\hline
d) Theo kế hoạch, xưởng 1 phải may $400$ bộ và xưởng 2 phải may $300$ bộ quần áo. & & \\
\hline
\end{tabularx}
\end{center}

\vspace{0.6mm}
\textbf{Câu 14.} Cho đường tròn $(O; 5\text{ cm})$ và điểm $M$ sao cho $OM = 13\text{ cm}$. Từ $M$ kẻ hai tiếp tuyến $MA, MB$ với $(O)$ ($A, B$ là tiếp điểm). Gọi $H$ là giao điểm của $OM$ và $AB$. Xét tính đúng sai của các khẳng định sau:
\vspace{0.4mm}
\begin{center}
\renewcommand{\arraystretch}{0.92}
\begin{tabularx}{\linewidth}{|X|c|c|}
\hline
\textbf{Khẳng định} & \textbf{Đúng} & \textbf{Sai} \\
\hline
a) Tam giác $MAO$ vuông tại $A$ và có độ dài đoạn thẳng $MA = 12\text{ cm}$. & & \\
\hline
b) Đoạn thẳng $OM$ vuông góc với dây cung $AB$ tại $H$. & & \\
\hline
c) Chu vi của hình tròn $(O)$ bằng $25\pi\text{ cm}$. & & \\
\hline
d) Độ dài dây cung $AB$ bằng $\dfrac{120}{13}\text{ cm}$. & & \\
\hline
\end{tabularx}
\end{center}

\vspace{1.2mm}
\noindent
\textbf{Phần 3. Trắc nghiệm trả lời ngắn (2,0 điểm).} \textit{Từ câu 15 đến 18, thí sinh ghi kết quả cuối cùng vào phiếu làm bài.}

\vspace{0.6mm}
\noindent
\begin{minipage}[t]{0.50\linewidth}
\textbf{Câu 15.} Nghiệm của bất phương trình:\\
$3(x + 2) - 5 > 2(2x - 1) + 1$ là $\dots\dots\dots$\par\vspace{1.0mm}
\textbf{Câu 16.} Giá trị của biểu thức\\
$N = \sqrt{(\sqrt{7} - 3)^2} + \sqrt{7}$ bằng $\dots\dots\dots$\par\vspace{1.0mm}
\textbf{Câu 18.} Một chiếc quạt giấy xòe ra tạo thành hình quạt tròn bán kính $R = 20\text{ cm}$, góc ở tâm $120^\circ$. Tính diện tích phần giấy làm bề mặt quạt (lấy $\pi \approx 3{,}14$, làm tròn đến hàng phần mười của $\text{cm}^2$).
\end{minipage}\hfill
\begin{minipage}[t]{0.46\linewidth}
\textbf{Câu 17.} Một tòa tháp có bóng trên mặt đất dài $15\text{ m}$. Góc tạo bởi tia nắng mặt trời với mặt đất là $55^\circ$. Tính chiều cao tòa tháp (làm tròn đến chữ số thập phân thứ hai của mét).\par
\centering
\vspace{1.0mm}
\includegraphics[width=2.5cm]{hinh_cau_17.png}
\end{minipage}

\vspace{1.5mm}
\noindent
\textbf{\large II. TỰ LUẬN (3,0 điểm).} \textit{Thí sinh trình bày lời giải chi tiết vào phiếu làm bài.}

\vspace{0.8mm}
\textbf{Câu 19 (1,0 điểm).}
\begin{itemize}
  \item[a)] \textit{(0,5 điểm)} Giải hệ phương trình: $\begin{cases} 3x - y = 7 \\ 2x + 3y = 1 \end{cases}$.
  \item[b)] \textit{(0,5 điểm)} Rút gọn biểu thức $A = \left( \dfrac{\sqrt{x}}{\sqrt{x} + 3} + \dfrac{2\sqrt{x}}{\sqrt{x} - 3} - \dfrac{3x + 9}{x - 9} \right) : \dfrac{\sqrt{x} - 1}{\sqrt{x} - 3}$ với $x > 0, x \ne 9, x \ne 1$.
\end{itemize}

\vspace{0.8mm}
\textbf{Câu 20 (1,5 điểm).} Cho đường tròn $(O; R)$, đường kính $AB$. Trên tiếp tuyến của $(O)$ tại $A$, lấy điểm $M$ ($M \ne A$). Từ $M$ vẽ tiếp tuyến thứ hai $MC$ với đường tròn $(O)$ ($C$ là tiếp điểm).
\begin{itemize}
  \item[a)] \textit{(0,75 điểm)} Chứng minh rằng bốn điểm $A, M, C, O$ cùng nằm trên một đường tròn.
  \item[b)] \textit{(0,75 điểm)} Kẻ $CH \perp AB$ tại $H$. Đoạn thẳng $MB$ cắt $(O)$ tại điểm thứ hai là $K$ và cắt $CH$ tại $N$. Chứng minh rằng: $MA^2 = MK \cdot MB$ và $N$ là trung điểm của đoạn thẳng $CH$.
\end{itemize}

\vspace{0.8mm}
\textbf{Câu 21 (0,5 điểm).}
\begin{itemize}
  \item[a)] \textit{(0,25 điểm)} Một hộ gia đình muốn xây dựng một bể chứa nước sinh hoạt ngầm không nắp dạng hình hộp chữ nhật có đáy là hình vuông, thể tích $V = 32\text{ m}^3$. Tìm kích thước đáy và chiều sâu để diện tích vật liệu xây dựng (đáy và 4 mặt bên) là nhỏ nhất.
  \item[b)] \textit{(0,25 điểm)} Cho $x, y, z > 0$ thỏa mãn $x + y + z \le 3$. Tìm giá trị nhỏ nhất của:
  $P = x^2 + y^2 + z^2 + \dfrac{2}{x} + \dfrac{2}{y} + \dfrac{2}{z}$.
\end{itemize}

\vspace{1.5mm}
\begin{center}
\textbf{---------- HẾT ----------} \quad \textit{(Cán bộ coi thi không giải thích gì thêm)}
\end{center}

\end{document}
'''

def get_tex_102():
    return r'''\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=1.1cm, bottom=1.2cm, left=1.3cm, right=1.3cm]{geometry}

\setlength{\parskip}{1.5pt}
\setlength{\parindent}{0pt}

\begin{document}

% Header tinh gon 2 dong
\noindent
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lr@{}}
\textbf{CHÙA HƯƠNG SƠN -- ÔN THI VÀO 10} & \textbf{ĐỀ THI THỬ VÀO LỚP 10 -- MÃ ĐỀ: 102} \\
\textit{Môn: TOÁN 9 (Thời gian: 90 phút -- Đề gồm 02 trang)} & \textit{Họ tên: \dotfill SBD: \dotfill} \\
\end{tabular*}

\vspace{0.8mm}\hrule\vspace{1.2mm}

\noindent
\textbf{\large I. TRẮC NGHIỆM KHÁCH QUAN (7,0 điểm)}

\vspace{0.6mm}
\noindent
\textbf{Phần 1. Trắc nghiệm nhiều lựa chọn (3,0 điểm).} \textit{Từ câu 1 đến 12, chọn đáp án đúng nhất ghi vào phiếu làm bài.}

\vspace{0.8mm}
\textbf{Câu 1.} Giá trị của biểu thức $3\sqrt{18} - \sqrt{72} + \sqrt{2}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $2\sqrt{2}$. & \textbf{B.} $10\sqrt{2}$. & \textbf{C.} $4\sqrt{2}$. & \textbf{D.} $8\sqrt{2}$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 2.} Cho tam giác $ABC$ vuông tại $A$, góc nhọn $\widehat{B}$. Khẳng định nào sau đây là đúng?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $\tan B = \dfrac{AC}{AB}$. & \textbf{B.} $\sin B = \dfrac{AC}{AB}$. & \textbf{C.} $\cos B = \dfrac{AC}{BC}$. & \textbf{D.} $\cot B = \dfrac{AB}{BC}$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 3.} Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $2x^2 - 3 < 0$. & \textbf{B.} $3x - 5 \ge 0$. & \textbf{C.} $\dfrac{1}{x} + 2 > 0$. & \textbf{D.} $0x + 3 > 0$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 4.} Cho $a < b$. Khẳng định nào sau đây luôn đúng?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $a + 3 > b + 3$. & \textbf{B.} $-2a < -2b$. & \textbf{C.} $a - 5 > b - 5$. & \textbf{D.} $4a < 4b$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 5.} Căn bậc hai số học của $100$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $\pm 10$. & \textbf{B.} $10$. & \textbf{C.} $-10$. & \textbf{D.} $50$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 6.} Điều kiện xác định của biểu thức $\sqrt{3x + 9}$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $x \ge 3$. & \textbf{B.} $x \le -3$. & \textbf{C.} $x > -3$. & \textbf{D.} $x \ge -3$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 7.} Với mọi số thực $x \ge 5$, giá trị của biểu thức $\sqrt{(x - 5)^2}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $x - 5$. & \textbf{B.} $x + 5$. & \textbf{C.} $5 - x$. & \textbf{D.} $-(x - 5)$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 8.} Giá trị của biểu thức $\sqrt[3]{-27}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $-3$. & \textbf{B.} $3$. & \textbf{C.} $-9$. & \textbf{D.} $9$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 9.} Trong đường tròn $(O; R)$, công thức tính độ dài cung tròn $n^\circ$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $l = \dfrac{\pi R^2 n}{360}$. & \textbf{B.} $l = \dfrac{\pi R n}{360}$. & \textbf{C.} $l = \dfrac{\pi R n}{180}$. & \textbf{D.} $l = \dfrac{\pi R^2 n}{180}$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 10.} Cho đường tròn $(O; R)$ và đường thẳng $a$. Gọi $d$ là khoảng cách từ $O$ đến $a$. Nếu $d = R$ thì\\
\begin{tabularx}{\linewidth}{XX}
\textbf{A.} đường thẳng $a$ và $(O)$ cắt nhau tại 2 điểm. & \textbf{B.} đường thẳng $a$ và $(O)$ không có điểm chung.\\
\textbf{C.} đường thẳng $a$ đi qua tâm $O$. & \textbf{D.} đường thẳng $a$ tiếp xúc với đường tròn $(O)$.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 11.} Cho hai đường tròn $(O; 6\text{ cm})$ và $(O'; 2\text{ cm})$ có đoạn nối tâm $OO' = 8\text{ cm}$. Vị trí tương đối của hai đường tròn là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} Cắt nhau. & \textbf{B.} Tiếp xúc ngoài. & \textbf{C.} Tiếp xúc trong. & \textbf{D.} Ở ngoài nhau.
\end{tabularx}

\vspace{0.6mm}
\textbf{Câu 12.} Cho đường tròn $(O)$ có góc ở tâm $\widehat{AOB} = 80^\circ$. Số đo của cung nhỏ $AB$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $40^\circ$. & \textbf{B.} $160^\circ$. & \textbf{C.} $80^\circ$. & \textbf{D.} $100^\circ$.
\end{tabularx}

\vspace{1.2mm}
\noindent
\textbf{Phần 2. Trắc nghiệm Đúng -- Sai (2,0 điểm).} \textit{Trong mỗi ý a), b), c), d) ở câu 13 và 14, thí sinh chọn Đúng hoặc Sai.}

\vspace{0.6mm}
\textbf{Câu 13.} Hai tổ công nhân được giao may tổng cộng $600$ bộ quần áo theo kế hoạch. Nhờ cải tiến kỹ thuật, tổ I vượt mức $18\%$, tổ II vượt mức $21\%$ nên cả hai tổ may được $720$ bộ quần áo. Gọi số bộ tổ I và tổ II phải may theo kế hoạch lần lượt là $x$ và $y$ ($x, y \in \mathbb{N}^*, x, y < 600$).\\
Xét tính đúng sai của các khẳng định sau:
\vspace{0.4mm}
\begin{center}
\renewcommand{\arraystretch}{0.92}
\begin{tabularx}{\linewidth}{|X|c|c|}
\hline
\textbf{Khẳng định} & \textbf{Đúng} & \textbf{Sai} \\
\hline
a) Hệ phương trình biểu thị bài toán là: $\begin{cases} x + y = 600 \\ 1{,}18x + 1{,}21y = 720 \end{cases}$. & & \\
\hline
b) Theo kế hoạch, tổ I phải may $300$ bộ quần áo. & & \\
\hline
c) Trong thực tế, tổ II may được $484$ bộ quần áo. & & \\
\hline
d) Trong thực tế, tổ II may vượt mức kế hoạch $84$ bộ quần áo. & & \\
\hline
\end{tabularx}
\end{center}

\vspace{0.6mm}
\textbf{Câu 14.} Cho đường tròn $(O; R)$ với $R = 3\text{ cm}$ và điểm $A$ nằm ngoài đường tròn sao cho $OA = 5\text{ cm}$. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ với $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$. Xét tính đúng sai của các khẳng định sau:
\vspace{0.4mm}
\begin{center}
\renewcommand{\arraystretch}{0.92}
\begin{tabularx}{\linewidth}{|X|c|c|}
\hline
\textbf{Khẳng định} & \textbf{Đúng} & \textbf{Sai} \\
\hline
a) Tam giác $ABO$ vuông tại $B$ và có độ dài đoạn thẳng $AB = 4\text{ cm}$. & & \\
\hline
b) Độ dài đoạn thẳng $OH = 2\text{ cm}$. & & \\
\hline
c) Độ dài dây cung $BC = 4{,}8\text{ cm}$. & & \\
\hline
d) Diện tích tứ giác $ABOC$ bằng $24\text{ cm}^2$. & & \\
\hline
\end{tabularx}
\end{center}

\vspace{1.2mm}
\noindent
\textbf{Phần 3. Trắc nghiệm trả lời ngắn (2,0 điểm).} \textit{Từ câu 15 đến 18, thí sinh ghi kết quả cuối cùng vào phiếu làm bài.}

\vspace{0.6mm}
\noindent
\begin{minipage}[t]{0.50\linewidth}
\textbf{Câu 15.} Tìm số nguyên dương nhỏ nhất là nghiệm của bất phương trình:\\
$4(x - 1) + 3 > 2(x + 5) - 1$.\par\vspace{1.0mm}
\textbf{Câu 16.} Giá trị của biểu thức\\
$A = \sqrt{(\sqrt{7} - 3)^2} + \sqrt{7}$ bằng $\dots\dots\dots$\par\vspace{1.0mm}
\textbf{Câu 18.} Một chiếc quạt giấy khi xòe ra tạo thành hình quạt tròn bán kính $R = 30\text{ cm}$, góc ở tâm $120^\circ$. Tính diện tích phần giấy làm bề mặt quạt (lấy $\pi \approx 3{,}14$, làm tròn đến hàng đơn vị của $\text{cm}^2$).
\end{minipage}\hfill
\begin{minipage}[t]{0.46\linewidth}
\textbf{Câu 17.} Một tòa tháp có bóng trên mặt đất dài $12\text{ m}$. Góc tạo bởi tia nắng mặt trời với mặt đất là $50^\circ$. Tính chiều cao tòa tháp (làm tròn đến chữ số thập phân thứ nhất của mét).\par
\centering
\vspace{1.0mm}
\includegraphics[width=2.5cm]{hinh_cau_17.png}
\end{minipage}

\vspace{1.5mm}
\noindent
\textbf{\large II. TỰ LUẬN (3,0 điểm).} \textit{Thí sinh trình bày lời giải chi tiết vào phiếu làm bài.}

\vspace{0.8mm}
\textbf{Câu 19 (1,0 điểm).}
\begin{itemize}
  \item[a)] \textit{(0,5 điểm)} Giải hệ phương trình: $\begin{cases} 2x + 3y = 1 \\ x - y = 3 \end{cases}$.
  \item[b)] \textit{(0,5 điểm)} Rút gọn biểu thức $B = \left( \dfrac{\sqrt{x}}{\sqrt{x} - 2} - \dfrac{2\sqrt{x}}{\sqrt{x} + 2} - \dfrac{8}{x - 4} \right) : \dfrac{\sqrt{x} + 1}{\sqrt{x} + 2}$ với $x > 0, x \ne 4$.
\end{itemize}

\vspace{0.8mm}
\textbf{Câu 20 (1,5 điểm).} Cho đường tròn $(O; R)$, đường kính $AB$. Trên tiếp tuyến của đường tròn $(O)$ tại $B$, lấy điểm $M$ ($M$ khác $B$). Từ $M$ vẽ tiếp tuyến thứ hai $MC$ với đường tròn $(O)$ ($C$ là tiếp điểm).
\begin{itemize}
  \item[a)] \textit{(0,75 điểm)} Chứng minh rằng bốn điểm $B, M, C, O$ cùng nằm trên một đường tròn.
  \item[b)] \textit{(0,75 điểm)} Kẻ $CH \perp AB$ tại $H$. Đoạn thẳng $MA$ cắt $(O)$ tại điểm thứ hai là $K$ và cắt $CH$ tại $N$. Chứng minh rằng: $MB^2 = MK \cdot MA$ và $N$ là trung điểm của đoạn thẳng $CH$.
\end{itemize}

\vspace{0.8mm}
\textbf{Câu 21 (0,5 điểm).}
\begin{itemize}
  \item[a)] \textit{(0,25 điểm)} Một hộ gia đình muốn xây dựng một bể chứa nước sinh hoạt ngầm không nắp dạng hình hộp chữ nhật có đáy là hình vuông, thể tích $V = 108\text{ m}^3$. Tìm kích thước đáy và chiều sâu để diện tích vật liệu xây dựng (đáy và 4 mặt bên) là nhỏ nhất.
  \item[b)] \textit{(0,25 điểm)} Cho ba số thực dương $a, b, c$ thỏa mãn $a + b + c \le 3$. Tìm giá trị nhỏ nhất của:
  $Q = a^2 + b^2 + c^2 + \dfrac{4}{a} + \dfrac{4}{b} + \dfrac{4}{c}$.
\end{itemize}

\vspace{1.5mm}
\begin{center}
\textbf{---------- HẾT ----------} \quad \textit{(Cán bộ coi thi không giải thích gì thêm)}
\end{center}

\end{document}
'''

def main():
    # 1. Build De 101
    with open(os.path.join(CUR_DIR, "De_Thi_Thu_Toan_9_De_01.tex"), "w", encoding="utf-8") as f:
        f.write(get_tex_101())
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "De_Thi_Thu_Toan_9_De_01.tex"], cwd=CUR_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    doc1 = pymupdf.open(os.path.join(CUR_DIR, "De_Thi_Thu_Toan_9_De_01.pdf"))
    print("De 101 total pages:", len(doc1))
    for i in range(len(doc1)):
        pix = doc1[i].get_pixmap(dpi=150)
        p_name = f"de_101_compact_p{i+1}.png"
        pix.save(os.path.join(CUR_DIR, p_name))
        pix.save(os.path.join(BRAIN_DIR, p_name))
    doc1.close()

    # 2. Build De 102
    with open(os.path.join(CUR_DIR, "De_Thi_Thu_Toan_9_De_01_Ma_102.tex"), "w", encoding="utf-8") as f:
        f.write(get_tex_102())
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "De_Thi_Thu_Toan_9_De_01_Ma_102.tex"], cwd=CUR_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    doc2 = pymupdf.open(os.path.join(CUR_DIR, "De_Thi_Thu_Toan_9_De_01_Ma_102.pdf"))
    print("De 102 total pages:", len(doc2))
    for i in range(len(doc2)):
        pix = doc2[i].get_pixmap(dpi=150)
        p_name = f"de_102_compact_p{i+1}.png"
        pix.save(os.path.join(CUR_DIR, p_name))
        pix.save(os.path.join(BRAIN_DIR, p_name))
    doc2.close()

if __name__ == "__main__":
    main()
