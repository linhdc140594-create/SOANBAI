# -*- coding: utf-8 -*-
import os
import subprocess
import pymupdf

BASE_DIR = r"d:/GitHub/SOANBAI-main/LOP9/DETHITHU/ROAD_TO_24_12/BO_10_DE_THI_THU/DE_01"

tex_de_102 = r'''\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage{fancyhdr}
\usepackage[top=1.8cm, bottom=2.0cm, left=1.8cm, right=1.8cm]{geometry}

\setlength{\parskip}{3pt}
\setlength{\parindent}{0pt}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.4pt}
\lhead{\footnotesize \textbf{CHÙA HƯƠNG SƠN -- ÔN THI VÀO 10}}
\rhead{\footnotesize \textbf{ĐỀ THI THỬ SỐ 01 -- MÃ ĐỀ 102}}
\cfoot{\thepage}

\begin{document}

\noindent
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}cc@{}}
\textbf{SỞ GIÁO DỤC VÀ ĐÀO TẠO} & \textbf{ĐỀ KIỂM TRA CUỐI HỌC KỲ I} \\
\textbf{CHÙA HƯƠNG SƠN} & \textbf{NĂM HỌC 2026 -- 2027} \\
\textbf{ĐỀ THI THỬ SỐ 01 -- MÃ ĐỀ 102} & \textbf{MÔN: TOÁN -- LỚP 9} \\
\textit{(Đề thi gồm 03 trang)} & \textit{Thời gian làm bài: 90 phút (không kể thời gian phát đề)} \\
\end{tabular*}

\vspace{2mm}
\noindent
\rule{\linewidth}{0.8pt}

\vspace{1mm}
\noindent
Họ và tên thí sinh: \dotfill Số báo danh: \dotfill \quad \textbf{Mã đề: 102}

\vspace{2mm}
\noindent
\textbf{\large I. TRẮC NGHIỆM KHÁCH QUAN (7,0 điểm)}

\vspace{1mm}
\noindent
\textbf{Phần 1. Trắc nghiệm nhiều lựa chọn (3,0 điểm).} \textit{Từ câu 1 đến câu 12, thí sinh chọn đáp án đúng nhất trong 4 đáp án A, B, C, D rồi ghi vào phiếu làm bài.}

\vspace{1.5mm}
\textbf{Câu 1.} Giá trị của biểu thức $3\sqrt{18} - \sqrt{72} + \sqrt{2}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $2\sqrt{2}$. & \textbf{B.} $10\sqrt{2}$. & \textbf{C.} $4\sqrt{2}$. & \textbf{D.} $8\sqrt{2}$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 2.} Cho tam giác $ABC$ vuông tại $A$, góc nhọn $\widehat{B}$. Khẳng định nào sau đây là đúng?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $\tan B = \dfrac{AC}{AB}$. & \textbf{B.} $\sin B = \dfrac{AC}{AB}$. & \textbf{C.} $\cos B = \dfrac{AC}{BC}$. & \textbf{D.} $\cot B = \dfrac{AB}{BC}$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 3.} Bất phương trình nào sau đây là bất phương trình bậc nhất một ẩn?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $2x^2 - 3 < 0$. & \textbf{B.} $3x - 5 \ge 0$. & \textbf{C.} $\dfrac{1}{x} + 2 > 0$. & \textbf{D.} $0x + 3 > 0$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 4.} Cho $a < b$. Khẳng định nào sau đây luôn đúng?\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $a + 3 > b + 3$. & \textbf{B.} $-2a < -2b$. & \textbf{C.} $a - 5 > b - 5$. & \textbf{D.} $4a < 4b$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 5.} Căn bậc hai số học của $100$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $\pm 10$. & \textbf{B.} $10$. & \textbf{C.} $-10$. & \textbf{D.} $50$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 6.} Điều kiện xác định của biểu thức $\sqrt{3x + 9}$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $x \ge 3$. & \textbf{B.} $x \le -3$. & \textbf{C.} $x > -3$. & \textbf{D.} $x \ge -3$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 7.} Với mọi số thực $x \ge 5$, giá trị của biểu thức $\sqrt{(x - 5)^2}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $x - 5$. & \textbf{B.} $x + 5$. & \textbf{C.} $5 - x$. & \textbf{D.} $-(x - 5)$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 8.} Giá trị của biểu thức $\sqrt[3]{-27}$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $-3$. & \textbf{B.} $3$. & \textbf{C.} $-9$. & \textbf{D.} $9$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 9.} Trong đường tròn $(O; R)$, công thức tính độ dài cung tròn $n^\circ$ là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $l = \dfrac{\pi R^2 n}{360}$. & \textbf{B.} $l = \dfrac{\pi R n}{360}$. & \textbf{C.} $l = \dfrac{\pi R n}{180}$. & \textbf{D.} $l = \dfrac{\pi R^2 n}{180}$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 10.} Cho đường tròn $(O; R)$ và đường thẳng $a$. Gọi $d$ là khoảng cách từ $O$ đến $a$. Nếu $d = R$ thì\\
\begin{tabularx}{\linewidth}{XX}
\textbf{A.} đường thẳng $a$ và $(O)$ cắt nhau tại 2 điểm. & \textbf{B.} đường thẳng $a$ và $(O)$ không có điểm chung.\\
\textbf{C.} đường thẳng $a$ đi qua tâm $O$. & \textbf{D.} đường thẳng $a$ tiếp xúc với đường tròn $(O)$.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 11.} Cho hai đường tròn $(O; 6\text{ cm})$ và $(O'; 2\text{ cm})$ có đoạn nối tâm $OO' = 8\text{ cm}$. Vị trí tương đối của hai đường tròn là\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} Cắt nhau. & \textbf{B.} Tiếp xúc ngoài. & \textbf{C.} Tiếp xúc trong. & \textbf{D.} Ở ngoài nhau.
\end{tabularx}

\vspace{1.5mm}
\textbf{Câu 12.} Cho đường tròn $(O)$ có góc ở tâm $\widehat{AOB} = 80^\circ$. Số đo của cung nhỏ $AB$ bằng\\
\begin{tabularx}{\linewidth}{XXXX}
\textbf{A.} $40^\circ$. & \textbf{B.} $160^\circ$. & \textbf{C.} $80^\circ$. & \textbf{D.} $100^\circ$.
\end{tabularx}

\vspace{3mm}
\noindent
\textbf{Phần 2. Trắc nghiệm Đúng -- Sai (2,0 điểm).} \textit{Thí sinh trả lời câu 13 và câu 14. Trong mỗi ý a), b), c), d), thí sinh chọn Đúng hoặc Sai.}

\vspace{2mm}
\textbf{Câu 13.} Hai tổ công nhân được giao may tổng cộng $600$ bộ quần áo theo kế hoạch. Nhờ cải tiến kỹ thuật, tổ I đã vượt mức $18\%$, tổ II vượt mức $21\%$ so với kế hoạch, do đó cả hai tổ may được tổng cộng $720$ bộ quần áo. Gọi số bộ quần áo tổ I và tổ II phải may theo kế hoạch lần lượt là $x$ và $y$ ($x, y \in \mathbb{N}^*, x, y < 600$).\\
Xét tính đúng sai của các khẳng định sau:
\begin{center}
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

\vspace{2mm}
\textbf{Câu 14.} Cho đường tròn $(O; R)$ với $R = 3\text{ cm}$ và điểm $A$ nằm ngoài đường tròn sao cho $OA = 5\text{ cm}$. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ với $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$.\\
Xét tính đúng sai của các khẳng định sau:
\begin{center}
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

\vspace{3mm}
\noindent
\textbf{Phần 3. Trắc nghiệm trả lời ngắn (2,0 điểm).} \textit{Từ câu 15 đến câu 18, thí sinh chỉ ghi kết quả cuối cùng vào phiếu làm bài.}

\vspace{1.5mm}
\textbf{Câu 15.} Tìm số nguyên dương nhỏ nhất là nghiệm của bất phương trình:
\[ 4(x - 1) + 3 > 2(x + 5) - 1. \]

\vspace{1.5mm}
\textbf{Câu 16.} Giá trị của biểu thức $A = \sqrt{(\sqrt{7} - 3)^2} + \sqrt{7}$ bằng $\dots\dots\dots$

\vspace{1.5mm}
\noindent
\begin{minipage}[c]{0.65\linewidth}
\textbf{Câu 17.} Một tòa tháp có bóng trên mặt đất dài $12\text{ m}$. Biết rằng góc tạo bởi tia nắng mặt trời với mặt đất tại thời điểm đo là $50^\circ$ (xem hình vẽ bên). Tính chiều cao của tòa tháp (lấy kết quả làm tròn đến chữ số thập phân thứ nhất, đơn vị: mét).
\end{minipage}\hfill
\begin{minipage}[c]{0.32\linewidth}
\centering
\includegraphics[width=3.6cm]{hinh_cau_17.png}
\end{minipage}

\vspace{1.5mm}
\textbf{Câu 18.} Một chiếc quạt giấy khi xòe ra tạo thành một hình quạt tròn có bán kính $R = 30\text{ cm}$ và góc ở tâm tương ứng là $120^\circ$. Tính diện tích phần giấy làm bề mặt quạt (lấy $\pi \approx 3{,}14$, làm tròn kết quả đến hàng đơn vị, đơn vị: $\text{cm}^2$).

\vspace{4mm}
\noindent
\textbf{\large II. TỰ LUẬN (3,0 điểm).} \textit{Thí sinh trình bày lời giải chi tiết vào phiếu làm bài.}

\vspace{2mm}
\textbf{Câu 19 (1,0 điểm).}
\begin{itemize}
  \item[a)] \textit{(0,5 điểm)} Giải hệ phương trình: $\begin{cases} 2x + 3y = 1 \\ x - y = 3 \end{cases}$.
  \item[b)] \textit{(0,5 điểm)} Cho biểu thức $B = \left( \dfrac{\sqrt{x}}{\sqrt{x} - 2} - \dfrac{2\sqrt{x}}{\sqrt{x} + 2} - \dfrac{8}{x - 4} \right) : \dfrac{\sqrt{x} + 1}{\sqrt{x} + 2}$ với $x > 0, x \ne 4$. Rút gọn biểu thức $B$.
\end{itemize}

\vspace{2mm}
\textbf{Câu 20 (1,5 điểm).} Cho đường tròn $(O; R)$, đường kính $AB$. Trên tiếp tuyến của đường tròn $(O)$ tại $B$, lấy điểm $M$ ($M$ khác $B$). Từ $M$ vẽ tiếp tuyến thứ hai $MC$ với đường tròn $(O)$ ($C$ là tiếp điểm).
\begin{itemize}
  \item[a)] \textit{(0,75 điểm)} Chứng minh rằng bốn điểm $B, M, C, O$ cùng nằm trên một đường tròn.
  \item[b)] \textit{(0,75 điểm)} Kẻ $CH$ vuông góc với $AB$ tại $H$ ($H \in AB$). Đoạn thẳng $MA$ cắt $(O)$ tại điểm thứ hai là $K$ và cắt $CH$ tại $N$. Chứng minh rằng: $MB^2 = MK \cdot MA$ và $N$ là trung điểm của đoạn thẳng $CH$.
\end{itemize}

\vspace{2mm}
\textbf{Câu 21 (0,5 điểm).}
\begin{itemize}
  \item[a)] \textit{(0,25 điểm)} Một hộ gia đình muốn xây dựng một bể chứa nước sinh hoạt ngầm không có nắp đậy dạng hình hộp chữ nhật với đáy là hình vuông, có thể tích là $108\text{ m}^3$. Hãy tìm các kích thước của bể (chiều dài, chiều rộng đáy và chiều sâu) để diện tích vật liệu xây dựng (gồm đáy và 4 mặt xung quanh) là nhỏ nhất.
  \item[b)] \textit{(0,25 điểm)} Cho ba số thực dương $a, b, c$ thỏa mãn điều kiện $a + b + c \le 3$. Tìm giá trị nhỏ nhất của biểu thức:
  \[
  Q = a^2 + b^2 + c^2 + \dfrac{4}{a} + \dfrac{4}{b} + \dfrac{4}{c}.
  \]
\end{itemize}

\vspace{4mm}
\begin{center}
\textbf{---------- HẾT ----------}\\
\textit{(Cán bộ coi thi không giải thích gì thêm)}
\end{center}

\end{document}
'''

tex_path = os.path.join(BASE_DIR, "De_Thi_Thu_Toan_9_De_01_Ma_102.tex")
pdf_path = os.path.join(BASE_DIR, "De_Thi_Thu_Toan_9_De_01_Ma_102.pdf")

with open(tex_path, "w", encoding="utf-8") as f:
    f.write(tex_de_102)

print("Saved De_Thi_Thu_Toan_9_De_01_Ma_102.tex")

res = subprocess.run(["pdflatex", "-interaction=nonstopmode", "De_Thi_Thu_Toan_9_De_01_Ma_102.tex"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("Compiled PDF code:", res.returncode)

if os.path.exists(pdf_path):
    doc = pymupdf.open(pdf_path)
    print(f"Total pages of De_Thi_Thu_Toan_9_De_01_Ma_102.pdf: {len(doc)}")
    doc.close()
