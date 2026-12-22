# -*- coding: utf-8 -*-
"""
Tự động hóa biên soạn Chuyên đề Toán 9:
CHUYÊN ĐỀ: RÚT GỌN BIỂU THỨC CHỨA CĂN THỨC BẬC HAI (BIỂU THỨC CHỨA BIẾN)
- Quy cách: Chính xác 10 trang A4 (5 tờ in 2 mặt) — MỖI DẠNG ĐÚNG 2 TRANG A4 TRỌN VẸN!
- Dữ liệu: 49 bài lọc trùng 100% từ Bộ 55 Đề (LOP9/55DE) + 20 bài bổ sung chuẩn đẹp qua API & kiểm chứng SymPy.
- Tổng cộng: 7 Ví dụ mẫu + 62 Bài tập luyện tập (Bài 1 - Bài 62), KHÔNG in đáp số trên phiếu học sinh.
- Đơn vị: Lớp Toán Thầy Lĩnh (loptoanthaylinh.vn)
"""
import os
import subprocess
import numpy as np
import pypdf
import pymupdf
from data_55de import (
    DANG1_VD, DANG1_BT,
    DANG2_VD, DANG2_BT,
    DANG3_VD, DANG3_BT,
    DANG4_VD1, DANG4_VD2, DANG4_BT,
    DANG5_VD1, DANG5_VD2, DANG5_BT,
    verify_all
)

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

def make_alg_cell(item, dk, small_math=False):
    lbl, src, cond_tex, expr_tex = item[0], item[1], item[2], item[3]
    cmd = "\\oBaiCanNho" if small_math else "\\oBaiCan"
    return f"{cmd}[{dk}]{{{lbl}.}}{{{src}}}{{${cond_tex}$}}{{{expr_tex}}}"

def make_grid(items, dk_list, small_indices=()):
    rows = []
    for r_idx in range(0, len(items), 2):
        dk = dk_list[r_idx // 2]
        left = make_alg_cell(items[r_idx], dk, small_math=(r_idx in small_indices))
        right = make_alg_cell(items[r_idx + 1], dk, small_math=((r_idx + 1) in small_indices)) if r_idx + 1 < len(items) else ""
        rows.append(f"{left} &\n{right} \\tabularnewline\n\\hline")
    return (
        "\\noindent\n"
        "\\begin{tabularx}{\\linewidth}{|X|X|}\n"
        "\\hline\n"
        + "\n".join(rows)
        + "\n\\end{tabularx}\n"
    )

def build_student_tex(
    dk_p1=(7, 7, 8),
    dk_p2=(8, 8, 9, 9),
    dk_p3=(8, 8, 9),
    dk_p4=(10, 10, 11),
    dk_p5=(8, 8, 8),
    dk_p6=(8, 8, 9, 9),
    dk_p7=(8, 8, 8),
    dk_p8=(9, 10, 10),
    dk_p9=(8, 8, 9),
    dk_p10=(9, 9),
):
    header_p1 = r"""\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{\color{mainblue}CHUYÊN ĐỀ TOÁN 9: RÚT GỌN BIỂU THỨC CHỨA CĂN} & \textbf{\color{darkred}LỚP TOÁN THẦY LĨNH} \\
\textit{Trọn bộ 5 Dạng (mỗi dạng 2 trang A4) --- 49 bài từ 55 Đề thi vào 10 \& 20 bài mở rộng} & \textbf{Trang 1/10} \\
\hline
\end{tabularx}
"""
    def sub_header(subtitle, page_num):
        return (
            "\\noindent\n"
            "\\begin{tabularx}{\\linewidth}{|X|r|}\n"
            "\\hline\n"
            f"\\textbf{{\\color{{mainblue}}RÚT GỌN BIỂU THỨC CHỨA CĂN \\;|\\; {subtitle}}} & \\textbf{{Trang {page_num}/10}} \\\\\n"
            "\\hline\n"
            "\\end{tabularx}\n"
        )

    tex = r"""\documentclass[10.5pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage[top=0.6cm, bottom=0.6cm, left=0.8cm, right=0.8cm]{geometry}

\definecolor{mainblue}{RGB}{16, 68, 120}
\definecolor{subblue}{RGB}{242, 247, 254}
\definecolor{darkred}{RGB}{168, 32, 28}
\definecolor{softred}{RGB}{254, 244, 244}
\definecolor{deepgreen}{RGB}{22, 102, 62}
\definecolor{softgreen}{RGB}{242, 250, 245}

\newtcolorbox{khungpp}[1][]{
  colback=subblue, colframe=mainblue, coltitle=white,
  fonttitle=\bfseries\small\sffamily, title={#1},
  arc=1.2mm, boxrule=0.65pt,
  left=2.2mm, right=2.2mm, top=1.0mm, bottom=1.0mm
}

\newtcolorbox{vidubox}[1][]{
  colback=white, colframe=mainblue!80, coltitle=white,
  fonttitle=\bfseries\small\sffamily, title={#1},
  arc=1.2mm, boxrule=0.55pt,
  left=2.2mm, right=2.2mm, top=0.9mm, bottom=0.9mm
}

\newtcolorbox{khungluuy}[1][]{
  colback=softred, colframe=darkred, coltitle=white,
  fonttitle=\bfseries\small\sffamily, title={#1},
  arc=1.2mm, boxrule=0.65pt,
  left=2.2mm, right=2.2mm, top=0.9mm, bottom=0.9mm
}

\newtcolorbox{khungmeo}[1][]{
  colback=softgreen, colframe=deepgreen, coltitle=white,
  fonttitle=\bfseries\small\sffamily, title={#1},
  arc=1.2mm, boxrule=0.65pt,
  left=2.2mm, right=2.2mm, top=0.9mm, bottom=0.9mm
}

% Dòng kẻ chấm mờ chuẩn viết tay học sinh
\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=16.8pt%
  \vspace{0.5mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!55}\dotfill}\par%
  }%
  \vspace{0.4mm}%
  \endgroup%
}

% Ô bài tập chuẩn
\newcommand{\oBaiCan}[5][7]{%
  \vspace{0.8mm}%
  \noindent\textbf{\color{mainblue}#2} {\scriptsize\color{gray}(#3)} \textit{\small Với #4, rút gọn:}\par%
  \vspace{0.5mm}%
  {\centering\small$\displaystyle #5$\par}%
  \vspace{0.25mm}%
  \dongke{#1}%
}

% Ô bài tập có biểu thức dài (dùng \footnotesize để luôn gọn 1 dòng)
\newcommand{\oBaiCanNho}[5][7]{%
  \vspace{0.8mm}%
  \noindent\textbf{\color{mainblue}#2} {\scriptsize\color{gray}(#3)} \textit{\small Với #4, rút gọn:}\par%
  \vspace{0.5mm}%
  {\centering\footnotesize$\displaystyle #5$\par}%
  \vspace{0.25mm}%
  \dongke{#1}%
}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}

\begin{document}
\pagestyle{empty}
"""

    # =========================================================================
    # TỜ 1 (TRANG 1 - 2): DẠNG 1 — PHÂN TÍCH TỬ - MẪU & KHỬ TRỰC TIẾP
    # =========================================================================
    tex += header_p1 + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{khungpp}[I. HỆ THỐNG HẰNG ĐẲNG THỨC CĂN THỨC \& QUY TRÌNH 4 BƯỚC VÀNG]
\begin{itemize}[leftmargin=*, itemsep=0.3pt, topsep=0.2pt]
  \item \textbf{Phân tích mẫu chứa căn} ($x \ge 0,\; k > 0$): $x - k^2 = (\sqrt{x} - k)(\sqrt{x} + k)$;\quad $x \pm k\sqrt{x} = \sqrt{x}(\sqrt{x} \pm k)$;\quad $x \pm 2k\sqrt{x} + k^2 = (\sqrt{x} \pm k)^2$.
  \item \textbf{Quy tắc đổi dấu mẫu:} $k - \sqrt{x} = -(\sqrt{x} - k)$;\quad $k^2 - x = -(x - k^2)$;\quad $\dfrac{A}{k - \sqrt{x}} = -\dfrac{A}{\sqrt{x} - k}$.
  \item \textbf{Quy trình 4 bước vàng:} \textbf{B1.} Kiểm tra ĐKXĐ $\to$ \textbf{B2.} Rút gọn từng phân thức riêng lẻ (nếu có) và phân tích mẫu thành nhân tử $\to$ \textbf{B3.} Đổi dấu (nếu cần), chọn MTC và quy đồng $\to$ \textbf{B4.} Thu gọn tử, phân tích nhân tử ở tử để triệt tiêu tối đa với mẫu.
\end{itemize}
\end{khungpp}

\vspace{1.1mm}
\noindent\textbf{\color{mainblue}II. DẠNG 1: PHÂN TÍCH TỬ -- MẪU THÀNH NHÂN TỬ \& KHỬ TRỰC TIẾP (2 TRANG)}\par
\vspace{0.7mm}

\begin{vidubox}[Ví dụ 1 (Đề 03, 28): Với $x \ge 0,\; x \ne 9$, rút gọn $B = \left(2 + \dfrac{x + 3\sqrt{x}}{\sqrt{x} + 3}\right)\left(2 + \dfrac{x - 3\sqrt{x}}{3 - \sqrt{x}}\right)$]
\textbf{Lời giải:} Với $x \ge 0,\; x \ne 9$, đặt $\sqrt{x}$ làm nhân tử chung ở tử và đổi dấu $3 - \sqrt{x} = -(\sqrt{x} - 3)$ để khử trực tiếp:
\[
B = \left(2 + \dfrac{\sqrt{x}(\sqrt{x} + 3)}{\sqrt{x} + 3}\right)\left(2 - \dfrac{\sqrt{x}(\sqrt{x} - 3)}{\sqrt{x} - 3}\right) = (2 + \sqrt{x})(2 - \sqrt{x}) = 4 - x.
\]
\end{vidubox}

\vspace{0.9mm}
\noindent\textbf{Luyện tập Dạng 1 (Phần 1) — Rút gọn các biểu thức sau:}\par
\vspace{0.5mm}
"""
    tex += make_grid(DANG1_BT[:6], dk_p1)

    tex += "\n\\newpage\n" + sub_header("DẠNG 1 (TIẾP): PHÂN TÍCH NHÂN TỬ \\& TÍCH HAI NGOẶC", 2) + "\n\\vspace{1.1mm}\n"
    tex += "\\noindent\\textbf{Luyện tập Dạng 1 (Phần 2) — Rèn luyện phân tích hằng đẳng thức và khử trực tiếp:}\\par\n\\vspace{0.5mm}\n"
    tex += make_grid(DANG1_BT[6:], dk_p2)

    # =========================================================================
    # TỜ 2 (TRANG 3 - 4): DẠNG 2 — MẪU ĐẶT NHÂN TỬ CHUNG sqrt(x)(sqrt(x) +- k)
    # =========================================================================
    tex += "\n\\newpage\n" + sub_header("DẠNG 2: MẪU ĐẶT NHÂN TỬ CHUNG $\\sqrt{x}(\\sqrt{x} \\pm k)$", 3) + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{khungpp}[PHƯƠNG PHÁP GIẢI DẠNG 2: QUY ĐỒNG MẪU CHUNG DẠNG $\sqrt{x}(\sqrt{x} \pm k)$]
\begin{itemize}[leftmargin=*, itemsep=0.3pt, topsep=0pt]
  \item \textbf{Dấu hiệu:} Trong ngoặc có hai mẫu dạng $\sqrt{x} \pm k$ và $x \pm k\sqrt{x}$. Phân tích $x \pm k\sqrt{x} = \sqrt{x}(\sqrt{x} \pm k)$, khi đó \textbf{MTC chính là $\sqrt{x}(\sqrt{x} \pm k)$} (nhân tử phụ của phân thức còn lại chỉ là $\sqrt{x}$).
  \item \textbf{Phép chia phân thức:} Đổi phép chia ``$:$'' thành phép nhân nghịch đảo, đồng thời phân tích tử/mẫu của phân thức ngoài ngoặc (như $2\sqrt{x} + 4 = 2(\sqrt{x} + 2)$) để triệt tiêu gọn gàng.
\end{itemize}
\end{khungpp}

\vspace{1.1mm}
\begin{vidubox}[Ví dụ 2 (Đề 04): Với $a > 0,\; a \ne 1$, rút gọn $P = \left(\dfrac{1}{\sqrt{a} + 2} - \dfrac{1}{a + 2\sqrt{a}}\right) : \dfrac{\sqrt{a} - 1}{2\sqrt{a} + 4}$]
\textbf{Lời giải:} Với $a > 0,\; a \ne 1$, ta có $a + 2\sqrt{a} = \sqrt{a}(\sqrt{a} + 2)$ và $2\sqrt{a} + 4 = 2(\sqrt{a} + 2)$, nên:
\[
P = \left(\dfrac{1}{\sqrt{a} + 2} - \dfrac{1}{\sqrt{a}(\sqrt{a} + 2)}\right) \cdot \dfrac{2(\sqrt{a} + 2)}{\sqrt{a} - 1} = \dfrac{\sqrt{a} - 1}{\sqrt{a}(\sqrt{a} + 2)} \cdot \dfrac{2(\sqrt{a} + 2)}{\sqrt{a} - 1} = \dfrac{2}{\sqrt{a}}.
\]
\end{vidubox}

\vspace{0.9mm}
\noindent\textbf{Luyện tập Dạng 2 (Phần 1) — Rút gọn các biểu thức sau:}\par
\vspace{0.5mm}
"""
    tex += make_grid(DANG2_BT[:6], dk_p3)

    tex += "\n\\newpage\n" + sub_header("DẠNG 2 (TIẾP): KẾT HỢP HẰNG ĐẲNG THỨC $(\\sqrt{x} \\pm k)^2$", 4) + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{khungluuy}[CẢNH BÁO TRÁNH BẪY THƯỜNG GẶP Ở DẠNG 2]
\begin{itemize}[leftmargin=*, itemsep=0.3pt, topsep=0pt]
  \item \textbf{Nhận diện bình phương đầy đủ:} $x - 2\sqrt{x} + 1 = (\sqrt{x} - 1)^2$;\quad $x - 4\sqrt{x} + 4 = (\sqrt{x} - 2)^2$;\quad $x + 4\sqrt{x} + 4 = (\sqrt{x} + 2)^2$;\quad $x - 10\sqrt{x} + 25 = (\sqrt{x} - 5)^2$.
  \item \textbf{Bẫy dấu trừ trước phân thức:} Khi trừ hai phân thức cùng mẫu, \textbf{bắt buộc đóng ngoặc tử thức thứ hai} rồi mới phá ngoặc đổi dấu.
\end{itemize}
\end{khungluuy}

\vspace{1.1mm}
\noindent\textbf{Luyện tập Dạng 2 (Phần 2) — Rút gọn các biểu thức sau:}\par
\vspace{0.5mm}
"""
    tex += make_grid(DANG2_BT[6:], dk_p4)

    # =========================================================================
    # TỜ 3 (TRANG 5 - 6): DẠNG 3 — MẪU HIỆU HAI BÌNH PHƯƠNG x - k^2 & ĐỔI DẤU
    # =========================================================================
    tex += "\n\\newpage\n" + sub_header("DẠNG 3: MẪU $x - k^2$ \\& BẪY ĐỔI DẤU", 5) + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{khungpp}[PHƯƠNG PHÁP GIẢI DẠNG 3: MẪU $x - k^2 = (\sqrt{x} - k)(\sqrt{x} + k)$ VÀ KỸ THUẬT ĐỔI DẤU]
\begin{itemize}[leftmargin=*, itemsep=0.3pt, topsep=0pt]
  \item \textbf{Nhận diện MTC:} Khi xuất hiện các mẫu $\sqrt{x} - k$, $\sqrt{x} + k$ và $x - k^2$ (như $x - 1,\; x - 4,\; x - 9,\; x - 16,\; x - 25,\; 4x - 1$), chọn $\text{MTC} = (\sqrt{x} - k)(\sqrt{x} + k)$.
  \item \textbf{Xử lý bẫy đổi dấu trước khi quy đồng:} Nếu gặp mẫu $k - \sqrt{x}$ hoặc $k^2 - x$, lập tức đổi dấu cả dấu phân thức và mẫu: $\dfrac{A}{k - \sqrt{x}} = -\dfrac{A}{\sqrt{x} - k}$ và $\dfrac{B}{k^2 - x} = -\dfrac{B}{x - k^2}$.
\end{itemize}
\end{khungpp}

\vspace{1.1mm}
\begin{vidubox}[Ví dụ 3 (Đề 16): Với $x \ge 0,\; x \ne 9$, rút gọn $A = \dfrac{1}{3 - \sqrt{x}} + \dfrac{1}{\sqrt{x} + 3} + \dfrac{2\sqrt{x}}{x - 9}$]
\textbf{Lời giải:} Với $x \ge 0,\; x \ne 9$, đổi dấu $\dfrac{1}{3 - \sqrt{x}} = -\dfrac{1}{\sqrt{x} - 3}$ và chọn $\text{MTC} = (\sqrt{x} - 3)(\sqrt{x} + 3)$:
\[
A = \dfrac{-(\sqrt{x} + 3) + (\sqrt{x} - 3) + 2\sqrt{x}}{(\sqrt{x} - 3)(\sqrt{x} + 3)} = \dfrac{2\sqrt{x} - 6}{(\sqrt{x} - 3)(\sqrt{x} + 3)} = \dfrac{2(\sqrt{x} - 3)}{(\sqrt{x} - 3)(\sqrt{x} + 3)} = \dfrac{2}{\sqrt{x} + 3}.
\]
\end{vidubox}

\vspace{0.9mm}
\noindent\textbf{Luyện tập Dạng 3 (Phần 1) — Rút gọn biểu thức có mẫu $x - k^2$ và đổi dấu:}\par
\vspace{0.5mm}
"""
    tex += make_grid(DANG3_BT[:6], dk_p5)

    tex += "\n\\newpage\n" + sub_header("DẠNG 3 (TIẾP): QUY ĐỒNG $x - k^2$ \\& NHÂN CHIA PHÂN THỨC", 6) + "\n\\vspace{1.1mm}\n"
    tex += "\\noindent\\textbf{Luyện tập Dạng 3 (Phần 2) — Rút gọn các biểu thức sau:}\\par\n\\vspace{0.5mm}\n"
    tex += make_grid(DANG3_BT[6:], dk_p6)

    # =========================================================================
    # TỜ 4 (TRANG 7 - 8): DẠNG 4 — TỔNG HỢP CHUẨN ĐỀ THI VÀO LỚP 10
    # =========================================================================
    tex += "\n\\newpage\n" + sub_header("DẠNG 4: TỔNG HỢP CHUẨN ĐỀ THI VÀO LỚP 10", 7) + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{khungpp}[PHƯƠNG PHÁP GIẢI DẠNG 4: PHỐI HỢP NHIỀU KỸ THUẬT TRONG MỘT BIỂU THỨC]
\begin{itemize}[leftmargin=*, itemsep=0.3pt, topsep=0pt]
  \item \textbf{Tư duy chia nhỏ:} Nếu biểu thức có \textbf{hai dấu ngoặc}, rút gọn \textbf{từng ngoặc độc lập} rồi mới nhân/chia hai kết quả.
  \item \textbf{Quan sát rút gọn sớm:} Kiểm tra ngay xem có phân thức nào rút gọn được trước không (ví dụ $\dfrac{\sqrt{x}}{x - 3\sqrt{x}} = \dfrac{1}{\sqrt{x} - 3}$, $\dfrac{3\sqrt{x}+6}{x-4} = \dfrac{3}{\sqrt{x}-2}$, $\dfrac{x + 2\sqrt{x}}{x - 4} = \dfrac{\sqrt{x}}{\sqrt{x} - 2}$) để giảm mạnh bậc tính toán!
\end{itemize}
\end{khungpp}

\vspace{1.1mm}
\begin{vidubox}[Ví dụ 4 (Đề 01): Với $x > 0,\; x \ne 1$, rút gọn $B = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 1} - \dfrac{1}{x - \sqrt{x}}\right) : \left(\dfrac{1}{\sqrt{x} + 1} + \dfrac{2}{x - 1}\right)$]
\textbf{Lời giải:} Với $x > 0,\; x \ne 1$, rút gọn từng ngoặc rồi thực hiện phép chia:
\[
B = \dfrac{x - 1}{\sqrt{x}(\sqrt{x} - 1)} : \dfrac{(\sqrt{x} - 1) + 2}{(\sqrt{x} - 1)(\sqrt{x} + 1)} = \dfrac{\sqrt{x} + 1}{\sqrt{x}} : \dfrac{1}{\sqrt{x} - 1} = \dfrac{(\sqrt{x} + 1)(\sqrt{x} - 1)}{\sqrt{x}} = \dfrac{x - 1}{\sqrt{x}}.
\]
\end{vidubox}

\vspace{0.9mm}
\noindent\textbf{Luyện tập Dạng 4 (Phần 1) — Rút gọn các biểu thức tổng hợp sau:}\par
\vspace{0.5mm}
"""
    tex += make_grid(DANG4_BT[:6], dk_p7)

    tex += "\n\\newpage\n" + sub_header("DẠNG 4 (TIẾP): NHIỀU PHÂN THỨC \\& HẰNG ĐẲNG THỨC", 8) + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{vidubox}[Ví dụ 5 (Đề 02): Với $x \ge 0,\; x \ne 1$, rút gọn $A = \left(\dfrac{\sqrt{x} - 1}{\sqrt{x} + 1} - \dfrac{\sqrt{x} + 1}{\sqrt{x} - 1} - \dfrac{4x}{x - 1}\right) \cdot \dfrac{2(\sqrt{x} - 1)}{\sqrt{x} + 4}$]
\textbf{Lời giải:} Với $x \ge 0,\; x \ne 1$, quy đồng trong ngoặc với $\text{MTC} = (\sqrt{x} - 1)(\sqrt{x} + 1)$:
\begin{align*}
A &= \dfrac{(\sqrt{x} - 1)^2 - (\sqrt{x} + 1)^2 - 4x}{(\sqrt{x} - 1)(\sqrt{x} + 1)} \cdot \dfrac{2(\sqrt{x} - 1)}{\sqrt{x} + 4} = \dfrac{-4\sqrt{x} - 4x}{(\sqrt{x} - 1)(\sqrt{x} + 1)} \cdot \dfrac{2(\sqrt{x} - 1)}{\sqrt{x} + 4} \\
  &= \dfrac{-4\sqrt{x}(\sqrt{x} + 1)}{(\sqrt{x} - 1)(\sqrt{x} + 1)} \cdot \dfrac{2(\sqrt{x} - 1)}{\sqrt{x} + 4} = \dfrac{-8\sqrt{x}}{\sqrt{x} + 4}.
\end{align*}
\end{vidubox}

\vspace{0.9mm}
\noindent\textbf{Luyện tập Dạng 4 (Phần 2) — Rút gọn các biểu thức tổng hợp sau:}\par
\vspace{0.5mm}
"""
    tex += make_grid(DANG4_BT[6:], dk_p8)

    # =========================================================================
    # TỜ 5 (TRANG 9 - 10): DẠNG 5 — MẪU LẬP PHƯƠNG & TAM THỨC BẬC HAI
    # =========================================================================
    tex += "\n\\newpage\n" + sub_header("DẠNG 5: MẪU LẬP PHƯƠNG $x\\sqrt{x} \\pm k^3$ \\& TAM THỨC BẬC HAI", 9) + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{khungpp}[PHƯƠNG PHÁP GIẢI DẠNG 5: HẰNG ĐẲNG THỨC LẬP PHƯƠNG \& TÁCH TAM THỨC BẬC HAI]
\begin{itemize}[leftmargin=*, itemsep=0.3pt, topsep=0pt]
  \item \textbf{Hằng đẳng thức lập phương} ($x \ge 0,\; k > 0$):
    $x\sqrt{x} - k^3 = (\sqrt{x} - k)(x + k\sqrt{x} + k^2)$;\qquad
    $x\sqrt{x} + k^3 = (\sqrt{x} + k)(x - k\sqrt{x} + k^2)$.
    \textit{(Thường gặp: $x\sqrt{x}\pm 1$,\; $x\sqrt{x}\pm 8$,\; $x\sqrt{x}\pm 27$).}
  \item \textbf{Tách tam thức bậc hai theo $\sqrt{x}$:} Tách hạng tử giữa để phân tích $x + b\sqrt{x} + c = (\sqrt{x} - m)(\sqrt{x} - n)$ (ví dụ $x - 3\sqrt{x} + 2 = (\sqrt{x}-1)(\sqrt{x}-2)$;\; $x - 5\sqrt{x} + 6 = (\sqrt{x}-2)(\sqrt{x}-3)$;\; $x + \sqrt{x} - 6 = (\sqrt{x}-2)(\sqrt{x}+3)$).
\end{itemize}
\end{khungpp}

\vspace{1.1mm}
\begin{vidubox}[Ví dụ 6 (Mẫu lập phương): Với $x \ge 0,\; x \ne 1$, rút gọn $P = \dfrac{x\sqrt{x} - 1}{\sqrt{x} - 1} - \dfrac{x\sqrt{x} + 1}{\sqrt{x} + 1}$]
\textbf{Lời giải:} Với $x \ge 0,\; x \ne 1$, áp dụng $x\sqrt{x} \mp 1 = (\sqrt{x} \mp 1)(x \pm \sqrt{x} + 1)$ để rút gọn từng phân thức:
\[
P = \dfrac{(\sqrt{x} - 1)(x + \sqrt{x} + 1)}{\sqrt{x} - 1} - \dfrac{(\sqrt{x} + 1)(x - \sqrt{x} + 1)}{\sqrt{x} + 1} = (x + \sqrt{x} + 1) - (x - \sqrt{x} + 1) = 2\sqrt{x}.
\]
\end{vidubox}

\vspace{0.9mm}
\noindent\textbf{Luyện tập Dạng 5 (Phần 1) — Rút gọn biểu thức chứa mẫu lập phương $x\sqrt{x} \pm k^3$:}\par
\vspace{0.5mm}
"""
    # Bài 54 (idx 1) and Bài 55 (idx 2) are wider -> use \footnotesize via small_indices=(1, 2)
    tex += make_grid(DANG5_BT[:6], dk_p9, small_indices=(1, 2))

    tex += "\n\\newpage\n" + sub_header("DẠNG 5 (TIẾP): MẪU TAM THỨC BẬC HAI \\& BÍ KÍP PHÒNG THI", 10) + "\n\\vspace{1.1mm}\n"
    tex += r"""\begin{vidubox}[Ví dụ 7 (Mẫu tam thức bậc hai): Với $x \ge 0,\; x \ne 1,\; x \ne 4$, rút gọn $P = \dfrac{\sqrt{x}}{\sqrt{x} - 1} + \dfrac{2}{\sqrt{x} - 2} - \dfrac{2\sqrt{x} - 3}{x - 3\sqrt{x} + 2}$]
\textbf{Lời giải:} Với $x \ge 0,\; x \ne 1,\; x \ne 4$, phân tích $x - 3\sqrt{x} + 2 = (\sqrt{x} - 1)(\sqrt{x} - 2)$ làm $\text{MTC}$:
\[
P = \dfrac{\sqrt{x}(\sqrt{x} - 2) + 2(\sqrt{x} - 1) - (2\sqrt{x} - 3)}{(\sqrt{x} - 1)(\sqrt{x} - 2)} = \dfrac{x - 2\sqrt{x} + 1}{(\sqrt{x} - 1)(\sqrt{x} - 2)} = \dfrac{(\sqrt{x} - 1)^2}{(\sqrt{x} - 1)(\sqrt{x} - 2)} = \dfrac{\sqrt{x} - 1}{\sqrt{x} - 2}.
\]
\end{vidubox}

\vspace{0.9mm}
\noindent\textbf{Luyện tập Dạng 5 (Phần 2) — Rút gọn biểu thức có mẫu tam thức bậc hai $x + b\sqrt{x} + c$:}\par
\vspace{0.5mm}
"""
    # Bài 59 (idx 0) and Bài 60 (idx 1) are wider -> small_indices=(0, 1)
    tex += make_grid(DANG5_BT[6:], dk_p10, small_indices=(0, 1))

    tex += r"""
\vspace{1.8mm}
\begin{khungluuy}[CẨM NANG 5 LỖI SAI MẤT ĐIỂM KINH ĐIỂN TRONG PHÒNG THI VÀO LỚP 10]
\begin{enumerate}[leftmargin=*, itemsep=0.6pt, topsep=0.2pt]
  \item \textbf{Quên ghi lại ĐKXĐ:} Luôn mở đầu bằng \textit{``Với $x \dots$, ta có:''} để không bị trừ $0{,}25$đ trình bày.
  \item \textbf{Sai dấu khi phá ngoặc sau dấu trừ:} Phải đóng ngoặc tử phân thức bị trừ trước khi đổi dấu từng hạng tử.
  \item \textbf{Sai dấu khi đổi mẫu $k - \sqrt{x}$:} Đổi đồng thời dấu trước phân thức và thứ tự ở mẫu: $+\dfrac{A}{3-\sqrt{x}} = -\dfrac{A}{\sqrt{x}-3}$.
  \item \textbf{Rút gọn ``tắt'' hạng tử trong phép cộng/trừ:} Tuyệt đối không gạch $\sqrt{x}$ ở $\dfrac{\sqrt{x}+2}{\sqrt{x}}$; chỉ triệt tiêu khi cả tử và mẫu là \textbf{tích các nhân tử}.
  \item \textbf{Quên kiểm tra tối giản:} Luôn kiểm tra lại xem tử sau thu gọn còn phân tích nhân tử rút gọn tiếp với mẫu được nữa không.
\end{enumerate}
\end{khungluuy}

\vspace{1.5mm}
\begin{khungmeo}[MẸO KIỂM TRA KẾT QUẢ RÚT GỌN CHÍNH XÁC 100\% TRONG 15 GIÂY BẰNG MÁY TÍNH CASIO]
Nhập hiệu $\big(\text{Biểu thức đề bài}\big) - \big(\text{Kết quả rút gọn}\big)$ $\to$ bấm \texttt{CALC}, gán $x = 2{,}37$ (hoặc $5{,}19$, thỏa mãn ĐKXĐ) $\to$ bấm \texttt{=}. Nếu ra \textbf{$0$} (hoặc $\sim 10^{-12}$) $\implies$ \textbf{ĐÚNG 100\%}! Nếu khác $0$, dùng \texttt{CALC} dò từng bước trung gian để tìm đúng dòng bị sai dấu!
\end{khungmeo}
"""
    tex += "\n\\end{document}\n"
    return tex

def compile_and_check(tex_str, basename):
    import shutil
    tex_path = os.path.join(CUR_DIR, f"{basename}.tex")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_str)
    # Try compiling directly; if target PDF is locked by a viewer, compile via jobname _BanMoi
    target_pdf = os.path.join(CUR_DIR, f"{basename}.pdf")
    job = basename
    try:
        if os.path.exists(target_pdf):
            with open(target_pdf, "ab"):
                pass
    except PermissionError:
        job = f"{basename}_BanMoi"
        print(f"[INFO] {basename}.pdf dang mo tren may -> bien dich sang {job}.pdf")

    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", f"-jobname={job}", f"{basename}.tex"],
        cwd=CUR_DIR, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    pdf_path = os.path.join(CUR_DIR, f"{job}.pdf")
    if res.returncode != 0 or not os.path.exists(pdf_path):
        print("PDFLATEX ERROR:")
        print("\n".join(res.stdout.splitlines()[-40:]))
        raise RuntimeError("Compilation failed")
    for line in res.stdout.splitlines():
        if "Overfull \\hbox" in line:
            print("  WARN:", line)
    reader = pypdf.PdfReader(pdf_path)
    n_pages = len(reader.pages)
    print(f"Compiled {job}.pdf -> {n_pages} pages")
    doc = pymupdf.open(pdf_path)
    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=120)
        png_path = os.path.join(CUR_DIR, f"preview_p{i+1:02d}.png")
        pix.save(png_path)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
        non_white = np.any(arr[:, :, :3] < 245, axis=2)
        rows = np.where(np.any(non_white, axis=1))[0]
        bottom_mm = (pix.height - 1 - rows[-1]) * 297.0 / pix.height if len(rows) else 297.0
        print(f"  Page {i+1:02d}: bottom margin = {bottom_mm:.1f} mm")
    doc.close()
    return n_pages, job

if __name__ == "__main__":
    verify_all()
    tex = build_student_tex()
    compile_and_check(tex, "Chuyen_De_Rut_Gon_Bieu_Thuc_Chua_Can")
