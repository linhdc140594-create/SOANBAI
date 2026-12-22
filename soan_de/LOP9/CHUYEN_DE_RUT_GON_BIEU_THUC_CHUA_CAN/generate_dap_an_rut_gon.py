# -*- coding: utf-8 -*-
"""
Sinh file Đáp án & Lời giải chi tiết (PDF chuẩn in ấn + Markdown)
cho Chuyên đề Rút gọn biểu thức chứa căn (5 Dạng x 2 trang = 10 trang; 7 VD + 62 BT).
"""
import os
import subprocess
import pypdf
from data_55de import (
    DANG1_VD, DANG1_BT,
    DANG2_VD, DANG2_BT,
    DANG3_VD, DANG3_BT,
    DANG4_VD1, DANG4_VD2, DANG4_BT,
    DANG5_VD1, DANG5_VD2, DANG5_BT,
)

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

def generate_md():
    lines = [
        "# ĐÁP ÁN & HƯỚNG DẪN GIẢI CHI TIẾT",
        "## CHUYÊN ĐỀ TOÁN 9: RÚT GỌN BIỂU THỨC CHỨA CĂN THỨC BẬC HAI",
        "### Trọn bộ 5 Dạng (mỗi dạng 2 trang A4) — 69 bài (49 bài lọc trùng từ `LOP9/55DE` + 20 bài mở rộng chuẩn đẹp qua API)",
        "### Kiểm chứng đại số tự động 100% bằng SymPy",
        "",
        "---",
        "",
        "## I. BẢNG TRA CỨU ĐÁP SỐ NHANH (62 BÀI LUYỆN TẬP)",
        "",
        "| Bài | Nguồn | Đáp số | Bài | Nguồn | Đáp số |",
        "|:---:|:-----:|:------:|:---:|:-----:|:------:|",
    ]
    all_bt = [(it[0], it[1], it[6]) for it in (DANG1_BT + DANG2_BT + DANG3_BT + DANG4_BT + DANG5_BT)]
    half = 31
    for r in range(half):
        l_lbl, l_src, l_ans = all_bt[r]
        r_lbl, r_src, r_ans = all_bt[r + half]
        lines.append(f"| **{l_lbl}** | {l_src} | ${l_ans}$ | **{r_lbl}** | {r_src} | ${r_ans}$ |")

    lines += ["", "---", "", "## II. LỜI GIẢI CHI TIẾT TỪNG DẠNG", ""]
    sections = [
        ("DẠNG 1: PHÂN TÍCH NHÂN TỬ & KHỬ TRỰC TIẾP (Bài 1 – Bài 14)", [DANG1_VD], DANG1_BT),
        ("DẠNG 2: QUY ĐỒNG MẪU CHUNG $\\sqrt{x}(\\sqrt{x} \\pm k)$ (Bài 15 – Bài 26)", [DANG2_VD], DANG2_BT),
        ("DẠNG 3: MẪU HIỆU HAI BÌNH PHƯƠNG $x - k^2$ & BẪY ĐỔI DẤU (Bài 27 – Bài 40)", [DANG3_VD], DANG3_BT),
        ("DẠNG 4: BIỂU THỨC TỔNG HỢP CHUẨN ĐỀ THI VÀO LỚP 10 (Bài 41 – Bài 52)", [DANG4_VD1, DANG4_VD2], DANG4_BT),
        ("DẠNG 5: MẪU LẬP PHƯƠNG $x\\sqrt{x} \\pm k^3$ & TAM THỨC BẬC HAI (Bài 53 – Bài 62)", [DANG5_VD1, DANG5_VD2], DANG5_BT),
    ]
    for title, vds, bts in sections:
        lines.append(f"### {title}")
        for vd in vds:
            lbl, src, cond, expr_tex, _, _, ans_tex, steps = vd
            lines.append(f"- **{lbl}** *({src}; ĐK: ${cond}$)*: ${expr_tex}$ $\\implies$ **ĐS:** ${ans_tex}$.")
        for lbl, src, cond, expr_tex, _, _, ans_tex, steps in bts:
            lines.append(f"- **{lbl}** *({src}; ĐK: ${cond}$)*: {steps} **ĐS:** ${ans_tex}$.")
        lines.append("")

    lines += [
        "---",
        "## III. GHI CHÚ CHUẨN HÓA NGUỒN DỮ LIỆU",
        "1. **Lọc trùng 6 cặp đề lặp nguyên văn trong `LOP9/55DE`:** Đề 03 $\\equiv$ 28, Đề 06 $\\equiv$ 12, Đề 09 $\\equiv$ 54, Đề 19 $\\equiv$ 40, Đề 23 $\\equiv$ 43, Đề 29 $\\equiv$ 35.",
        "2. **Bổ sung ĐKXĐ chặt chẽ:** Đề 07 bổ sung $x \\ne 25$; Đề 20 bổ sung $a \\ge 0, a \\ne 1$.",
        "3. **Hiệu đính lỗi OCR Đề 05 (Bài 50):** Đổi dấu ``$\\cdot$`` thành ``$:$`` đúng đề thi gốc để rút gọn gọn thành $\\dfrac{2}{\\sqrt{x}+1}$.",
        "4. **Bài mở rộng chuẩn vào 10 (qua API & kiểm chứng SymPy):** 8 bài Dạng 1 (Bài 7–14) và 12 bài Dạng 5 (VD 6, VD 7, Bài 53–62) giúp mỗi dạng trọn vẹn đúng 2 trang A4 và phủ kín cả mẫu lập phương $x\\sqrt{x}\\pm k^3$ lẫn mẫu tam thức bậc hai.",
    ]
    out_md = os.path.join(CUR_DIR, "DAP_AN_VA_LOI_GIAI_CHI_TIET.md")
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Saved {out_md}")

def generate_pdf():
    all_bt = [(it[0], it[1], it[6]) for it in (DANG1_BT + DANG2_BT + DANG3_BT + DANG4_BT + DANG5_BT)]
    # 62 items -> 21 rows x 3 cols (63 slots, last cell blank)
    table_rows = []
    for r in range(21):
        cells = []
        for c in range(3):
            idx = r + c * 21
            if idx < len(all_bt):
                lbl, src, ans = all_bt[idx]
                cells.append(f"\\textbf{{\\color{{mainblue}}{lbl}}} & {{\\scriptsize {src}}} & {{\\small ${ans}$}}")
            else:
                cells.append(" & & ")
        table_rows.append(" & ".join(cells) + r" \\ \hline")

    tex = r"""\documentclass[9.8pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{tcolorbox}
\tcbuselibrary{skins}
\usepackage[top=0.7cm, bottom=0.8cm, left=0.85cm, right=0.85cm]{geometry}

\definecolor{mainblue}{RGB}{16, 68, 120}
\definecolor{subblue}{RGB}{242, 247, 254}
\definecolor{darkred}{RGB}{168, 32, 28}

\setlength{\parskip}{1.0pt}
\setlength{\parindent}{0pt}

\begin{document}
\pagestyle{plain}

\noindent
\begin{tabularx}{\linewidth}{|X|r|}
\hline
\textbf{\color{mainblue}ĐÁP ÁN \& HƯỚNG DẪN GIẢI CHI TIẾT --- CHUYÊN ĐỀ RÚT GỌN BIỂU THỨC CHỨA CĂN} & \textbf{\color{darkred}LỚP TOÁN THẦY LĨNH} \\
\textit{Trọn bộ 5 Dạng (69 bài: 49 bài từ 55 Đề thi vào 10 \& 20 bài mở rộng chuẩn đẹp)} & \textbf{Bản Giáo Viên} \\
\hline
\end{tabularx}

\vspace{1.8mm}
\noindent\textbf{\color{mainblue}I. BẢNG TRA CỨU ĐÁP SỐ NHANH (62 BÀI LUYỆN TẬP)}\par
\vspace{1.0mm}
\renewcommand{\arraystretch}{1.68}
\noindent
\begin{tabularx}{\linewidth}{|l|c|>{\centering\arraybackslash}X||l|c|>{\centering\arraybackslash}X||l|c|>{\centering\arraybackslash}X|}
\hline
\textbf{Bài} & \textbf{Nguồn} & \textbf{Đáp số} & \textbf{Bài} & \textbf{Nguồn} & \textbf{Đáp số} & \textbf{Bài} & \textbf{Nguồn} & \textbf{Đáp số} \\
\hline
""" + "\n".join(table_rows) + r"""
\end{tabularx}

\vspace{2.0mm}
\begin{tcolorbox}[colback=subblue, colframe=mainblue, boxrule=0.5pt, arc=1mm, left=2mm, right=2mm, top=1mm, bottom=1mm]
\footnotesize\textbf{\color{mainblue}Ghi chú chuẩn hóa:} (1) Lọc 6 cặp trùng từ \texttt{55DE} (Đề 03$\equiv$28, 06$\equiv$12, 09$\equiv$54, 19$\equiv$40, 23$\equiv$43, 29$\equiv$35).
(2) Chuẩn hóa ĐKXĐ Đề 07 ($x \ne 25$), Đề 20 ($a \ge 0, a \ne 1$) và hiệu đính lỗi OCR Đề 05 (Bài 50: dấu ``$:$'').
(3) Bổ sung 20 bài mở rộng (8 bài Dạng 1 + 12 bài Dạng 5) kiểm chứng 100\% bằng SymPy để mỗi dạng vừa đủ 2 trang A4.
\end{tcolorbox}

\newpage
\noindent\textbf{\color{mainblue}II. HƯỚNG DẪN GIẢI CHI TIẾT THEO TỪNG DẠNG (BÀI 1 -- BÀI 62)}\par
\vspace{1.0mm}
"""
    sections = [
        ("DẠNG 1: PHÂN TÍCH NHÂN TỬ \\& KHỬ TRỰC TIẾP (Bài 1 -- Bài 14)", DANG1_BT),
        ("DẠNG 2: QUY ĐỒNG MẪU CHUNG $\\sqrt{x}(\\sqrt{x} \\pm k)$ (Bài 15 -- Bài 26)", DANG2_BT),
        ("DẠNG 3: MẪU HIỆU HAI BÌNH PHƯƠNG $x - k^2$ \\& BẪY ĐỔI DẤU (Bài 27 -- Bài 40)", DANG3_BT),
        ("DẠNG 4: BIỂU THỨC TỔNG HỢP CHUẨN ĐỀ THI VÀO LỚP 10 (Bài 41 -- Bài 52)", DANG4_BT),
        ("DẠNG 5: MẪU LẬP PHƯƠNG $x\\sqrt{x} \\pm k^3$ \\& TAM THỨC BẬC HAI (Bài 53 -- Bài 62)", DANG5_BT),
    ]
    for title, bts in sections:
        tex += f"\\vspace{{1.5mm}}\n\\noindent\\textbf{{\\color{{darkred}}{title}}}\\par\n"
        tex += "\\begin{itemize}[leftmargin=*, itemsep=2.0pt, topsep=1.2pt]\n"
        for lbl, src, cond, expr_tex, _, _, ans_tex, steps in bts:
            s_clean = steps.replace("*(", "\\textit{(").replace(")*", ")}")
            tex += (
                f"  \\item \\textbf{{\\color{{mainblue}}{lbl}}} {{\\scriptsize\\color{{gray}}({src}; ĐK: ${cond}$)}}: "
                f"{s_clean} \\textbf{{ĐS:}} ${ans_tex}$.\n"
            )
        tex += "\\end{itemize}\n"

    tex += "\n\\end{document}\n"
    tex_path = os.path.join(CUR_DIR, "Dap_An_Chuyen_De_Rut_Gon_Can.tex")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex)
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "Dap_An_Chuyen_De_Rut_Gon_Can.tex"],
        cwd=CUR_DIR, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    pdf_path = os.path.join(CUR_DIR, "Dap_An_Chuyen_De_Rut_Gon_Can.pdf")
    if res.returncode != 0 or not os.path.exists(pdf_path):
        print("PDFLATEX ERROR:")
        print("\n".join(res.stdout.splitlines()[-35:]))
        raise RuntimeError("Answer PDF compile failed")
    reader = pypdf.PdfReader(pdf_path)
    print(f"Compiled Dap_An_Chuyen_De_Rut_Gon_Can.pdf -> {len(reader.pages)} pages")

if __name__ == "__main__":
    generate_md()
    generate_pdf()
