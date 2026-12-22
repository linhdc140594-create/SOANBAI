# -*- coding: utf-8 -*-
import os
import subprocess
import pymupdf
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

PREAMBLE = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=0.6cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage[dethi]{ex_test}

\SAOPTN{widthSA=2.8,heightSA=0.62}
\setlength{\parskip}{0pt}

\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.5pt%
  \vspace{1.0mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!60}\dotfill}\par%
  }%
  \vspace{0.6mm}%
  \endgroup%
}

\newcommand{\oBaiTap}[3][6]{%
  \vspace{1.0mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\begin{document}
\pagestyle{empty}
'''

def build_session_tex(buoi_num, c11_title, c12_title, codes_data, dk11=6, dk12a=5, dk12b=6, dk13=10, dk14=8, include_c14=True):
    parts = [PREAMBLE]
    c13_pts = "2,0" if include_c14 else "2,5"
    c13_ab_pts = "1,0" if include_c14 else "1,25"
    for idx, d in enumerate(codes_data):
        code = d["code"]
        if idx > 0:
            parts.append("\\newpage\n")
        parts.append(rf'''% ==================== MA DE {code} - TRANG 1/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\textbf{{PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 8 - TUẦN 14 - BUỔI {buoi_num}}} & \textbf{{Mã đề: {code} - Trang 1/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|p{{3.2cm}}|X|}}
\hline
\centering\textbf{{Điểm số}} & \centering\textbf{{Lời nhận xét của thầy cô}} \tabularnewline
\rule{{0pt}}{{1.8cm}} & \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.5mm}}
''')
        for qi, (qtext, qans) in enumerate(d["short"], 1):
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qtext} \\shortans{{{qans}}}\\par\\vspace{{0.7mm}}\n")
        c11 = d["c11"]
        d11_1, d11_2, d11_3 = dk11 if isinstance(dk11, tuple) else (dk11, dk11, dk11)
        parts.append(rf'''
\vspace{{1.2mm}}
\noindent\textbf{{Câu 11 (3,0 điểm). {c11_title}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{d11_1}]{{a)}}{{{c11[0][0]}}} & \oBaiTap[{d11_1}]{{b)}}{{{c11[1][0]}}} \\
\hline
\oBaiTap[{d11_2}]{{c)}}{{{c11[2][0]}}} & \oBaiTap[{d11_2}]{{d)}}{{{c11[3][0]}}} \\
\hline
\oBaiTap[{d11_3}]{{e)}}{{{c11[4][0]}}} & \oBaiTap[{d11_3}]{{f)}}{{{c11[5][0]}}} \\
\hline
\end{{tabularx}}
\newpage
% ==================== MA DE {code} - TRANG 2/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\centering\textbf{{TOÁN 8 - TUẦN 14 - BUỔI {buoi_num} | Mã đề: {code} - Trang 2/2}} \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent\textbf{{Câu 12 (2,0 điểm). {c12_title}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk12a}]{{a)}}{{{d["c12"][0][0]}}} & \oBaiTap[{dk12a}]{{b)}}{{{d["c12"][1][0]}}} \\
\hline
\oBaiTap[{dk12b}]{{c)}}{{{d["c12"][2][0]}}} & \oBaiTap[{dk12b}]{{d)}}{{{d["c12"][3][0]}}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13 ({c13_pts} điểm).}} {d["c13_stem"]}\par\vspace{{0.3mm}}
\textbf{{a) ({c13_ab_pts} điểm)}} {d["c13_a"]}\par\vspace{{0.3mm}}
\textbf{{b) ({c13_ab_pts} điểm)}} {d["c13_b"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk13}}}
\\ \hline
\end{{tabularx}}
''')
        if include_c14:
            parts.append(rf'''
\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 14 (0,5 điểm).}} {d["c14_stem"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk14}}}
\\ \hline
\end{{tabularx}}
''')
    parts.append("\\end{document}\n")
    return "".join(parts)

def build_dap_an_md(buoi_num, topic, codes_data, include_c14=True):
    c13_pts = "2,0" if include_c14 else "2,5"
    lines = [
        f"# ĐÁP ÁN & BAREM THANG ĐIỂM -- TOÁN 8 TUẦN 14 BUỔI {buoi_num:02d}",
        f"## Chủ đề: {topic}",
        "",
        "## A. BẢNG ĐÁP ÁN TRẢ LỜI NGẮN (2,5 điểm -- 0,25đ/câu)",
        "",
        "| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 | Mã đề 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ]
    for qi in range(10):
        row = [f"**Câu {qi+1}**"] + [d['short'][qi][1] if any(w in d['short'][qi][1] for w in ['Cột','Quạt','Đoạn','Rời','Liên','Có','Hình']) else f"${d['short'][qi][1]}$" for d in codes_data]
        lines.append("| " + " | ".join(row) + " |")
    lines.extend(["", "---", "", "## B. HƯỚNG DẪN CHẤM TỰ LUẬN (7,5 điểm)", ""])
    for d in codes_data:
        lines.append(f"### MÃ ĐỀ: {d['code']}")
        lines.append("**Câu 11 (3,0 điểm -- 0,5đ/ý):**")
        for lbl, (_, sol) in zip(["a)", "b)", "c)", "d)", "e)", "f)"], d["c11"]):
            lines.append(f"- **{lbl}** {sol}")
        lines.append("")
        lines.append("**Câu 12 (2,0 điểm -- 0,5đ/ý):**")
        for lbl, (_, sol) in zip(["a)", "b)", "c)", "d)"], d["c12"]):
            lines.append(f"- **{lbl}** {sol}")
        lines.append("")
        lines.append(f"**Câu 13 ({c13_pts} điểm):** {d['c13_sol']}")
        lines.append("")
        if include_c14:
            lines.append(f"**Câu 14 (0,5 điểm):** {d['c14_sol']}")
            lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)

# =============================================================================
# TOÁN 8 - BUỔI 01: DỮ LIỆU, CHỌN BIỂU ĐỒ & PHÂN THỨC TỔNG HỢP + PHÂN GIÁC THALÈS
# =============================================================================
B1_DATA = [
    {
        "code": "101",
        "short": [
            (r"Tỉ số của hai đoạn thẳng $AB = 6\text{ cm}$ và $CD = 15\text{ cm}$ (tối giản) là:", r"\dfrac{2}{5}"),
            (r"Biết $\dfrac{AB}{CD} = \dfrac{3}{5}$ và $CD = 20\text{ cm}$. Độ dài đoạn thẳng $AB$ là:", r"12\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM = 3, AB = 9, AN = 4$. Tính $AC$:", "12"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 4, AB = 10, BC = 15$. Tính $DE$:", "6"),
            (r"Điều kiện xác định của phân thức $\dfrac{x + 1}{x - 3}$ là:", r"x \ne 3"),
            (r"Rút gọn phân thức $\dfrac{6x^2y}{9xy^2}$ ta được kết quả là:", r"\dfrac{2x}{3y}"),
            (r"Kết quả của $\dfrac{x}{x + 2} + \dfrac{2}{x + 2}$ (với $x \ne -2$) là:", "1"),
            (r"Đường trung bình $MN$ của $\triangle ABC$ ứng với cạnh $BC = 14\text{ cm}$ dài:", r"7\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 2, DB = 4, AE = 3$. Độ dài $EC$ là:", "6"),
            (r"Phân giác $AD$ của $\triangle ABC$: $AB=6, AC=9, DB=4$. Tính $DC$:", "6"),
        ],
        "c11": [
            (r"$\dfrac{3x + 2}{x + 1} - \dfrac{2x + 1}{x + 1}$", r"$\dfrac{x + 1}{x + 1} = \mathbf{1}$"),
            (r"$\dfrac{2}{x - 2} + \dfrac{4}{x^2 - 4}$", r"$\dfrac{2(x+2)+4}{(x-2)(x+2)} = \dfrac{2x+8}{x^2-4}$"),
            (r"$\dfrac{x^2 - 9}{2x + 4} \cdot \dfrac{x + 2}{x - 3}$", r"$\dfrac{(x-3)(x+3)}{2(x+2)} \cdot \dfrac{x+2}{x-3} = \mathbf{\dfrac{x + 3}{2}}$"),
            (r"$\dfrac{3x - 6}{x^2 - 1} : \dfrac{x - 2}{x + 1}$", r"$\dfrac{3(x-2)}{(x-1)(x+1)} \cdot \dfrac{x+1}{x-2} = \mathbf{\dfrac{3}{x - 1}}$"),
            (r"$\left(\dfrac{1}{x - 1} + \dfrac{1}{x + 1}\right) \cdot \dfrac{x^2 - 1}{2x}$", r"$\dfrac{2x}{x^2-1} \cdot \dfrac{x^2-1}{2x} = \mathbf{1}$"),
            (r"$\left(\dfrac{x}{x - 2} - \dfrac{4}{x^2 - 2x}\right) : \dfrac{x + 2}{x}$", r"$\dfrac{x^2-4}{x(x-2)} \cdot \dfrac{x}{x+2} = \mathbf{1}$"),
        ],
        "c12": [
            (r"$x(x - 3) - x^2 + 12 = 0$", r"$-3x + 12 = 0 \Rightarrow \mathbf{x = 4}$"),
            (r"$3x(x - 2) - 5(x - 2) = 0$", r"$(x - 2)(3x - 5) = 0 \Rightarrow \mathbf{x \in \{2; \dfrac{5}{3}\}}$"),
            (r"$(x + 1)^2 - 9 = 0$", r"$(x - 2)(x + 4) = 0 \Rightarrow \mathbf{x \in \{2; -4\}}$"),
            (r"$x^2 - 5x + 6 = 0$", r"$(x - 2)(x - 3) = 0 \Rightarrow \mathbf{x \in \{2; 3\}}$"),
        ],
        "c13_stem": r"Cho tam giác $ABC$ có $AB = 6\text{ cm}$, $AC = 9\text{ cm}$, $BC = 10\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ đường thẳng song song với $AB$ cắt $AC$ tại $E$.",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
        "c13_b": r"Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$.",
        "c13_sol": r"a) $AD$ là phân giác $\Rightarrow \frac{DB}{AB} = \frac{DC}{AC} = \frac{BC}{AB+AC} = \frac{10}{15} = \frac{2}{3} \Rightarrow \mathbf{DB = 4\text{ cm}, DC = 6\text{ cm}}$ *(1,25đ)*. b) $DE \parallel AB \Rightarrow \frac{DE}{AB} = \frac{CD}{CB} = \frac{6}{10} \Rightarrow \mathbf{DE = 3{,}6\text{ cm}}$ *(0,75đ)*; $\widehat{EDA} = \widehat{DAB}$ (so le trong) $= \widehat{DAE} \Rightarrow \triangle ADE$ cân tại $E$ *(0,5đ)*.",
        "c14_stem": r"Cho ba số thực $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Tính giá trị biểu thức $A = \dfrac{a^3 + b^3 + c^3}{abc} + 2026$.",
        "c14_sol": r"Từ $a + b = -c \Rightarrow a^3 + b^3 = (a+b)^3 - 3ab(a+b) = -c^3 + 3abc \Rightarrow a^3 + b^3 + c^3 = 3abc$. Vậy $A = \frac{3abc}{abc} + 2026 = 3 + 2026 = \mathbf{2029}$.",
    },
    {
        "code": "102",
        "short": [
            (r"Tỉ số của hai đoạn thẳng $AB = 8\text{ cm}$ và $CD = 20\text{ cm}$ (tối giản) là:", r"\dfrac{2}{5}"),
            (r"Biết $\dfrac{AB}{CD} = \dfrac{2}{7}$ và $CD = 21\text{ cm}$. Độ dài đoạn thẳng $AB$ là:", r"6\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM = 4, AB = 12, AN = 5$. Tính $AC$:", "15"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 3, AB = 9, BC = 18$. Tính $DE$:", "6"),
            (r"Điều kiện xác định của phân thức $\dfrac{x - 2}{x + 4}$ là:", r"x \ne -4"),
            (r"Rút gọn phân thức $\dfrac{8x^2y}{12xy^2}$ ta được kết quả là:", r"\dfrac{2x}{3y}"),
            (r"Kết quả của $\dfrac{x}{x - 3} - \dfrac{3}{x - 3}$ (với $x \ne 3$) là:", "1"),
            (r"Đường trung bình $EF$ của $\triangle ABC$ ứng với cạnh $BC = 16\text{ cm}$ dài:", r"8\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 3, DB = 6, AE = 4$. Độ dài $EC$ là:", "8"),
            (r"Phân giác $AD$ của $\triangle ABC$: $AB=8, AC=12, DB=4$. Tính $DC$:", "6"),
        ],
        "c11": [
            (r"$\dfrac{4x + 3}{x + 2} - \dfrac{3x + 1}{x + 2}$", r"$\dfrac{x + 2}{x + 2} = \mathbf{1}$"),
            (r"$\dfrac{3}{x - 3} + \dfrac{6}{x^2 - 9}$", r"$\dfrac{3x + 15}{x^2 - 9}$"),
            (r"$\dfrac{x^2 - 16}{3x + 9} \cdot \dfrac{x + 3}{x - 4}$", r"$\mathbf{\dfrac{x + 4}{3}}$"),
            (r"$\dfrac{4x - 12}{x^2 - 4} : \dfrac{x - 3}{x + 2}$", r"$\mathbf{\dfrac{4}{x - 2}}$"),
            (r"$\left(\dfrac{1}{x - 2} + \dfrac{1}{x + 2}\right) \cdot \dfrac{x^2 - 4}{2x}$", r"$\mathbf{1}$"),
            (r"$\left(\dfrac{x}{x - 3} - \dfrac{9}{x^2 - 3x}\right) : \dfrac{x + 3}{x}$", r"$\mathbf{1}$"),
        ],
        "c12": [
            (r"$x(x - 4) - x^2 + 20 = 0$", r"$-4x + 20 = 0 \Rightarrow \mathbf{x = 5}$"),
            (r"$2x(x - 3) - 7(x - 3) = 0$", r"$(x - 3)(2x - 7) = 0 \Rightarrow \mathbf{x \in \{3; \dfrac{7}{2}\}}$"),
            (r"$(x + 2)^2 - 16 = 0$", r"$(x - 2)(x + 6) = 0 \Rightarrow \mathbf{x \in \{2; -6\}}$"),
            (r"$x^2 - 7x + 12 = 0$", r"$(x - 3)(x - 4) = 0 \Rightarrow \mathbf{x \in \{3; 4\}}$"),
        ],
        "c13_stem": r"Cho tam giác $ABC$ có $AB = 8\text{ cm}$, $AC = 12\text{ cm}$, $BC = 15\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ đường thẳng song song với $AB$ cắt $AC$ tại $E$.",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
        "c13_b": r"Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$.",
        "c13_sol": r"a) $\frac{DB}{8} = \frac{DC}{12} = \frac{15}{20} = \frac{3}{4} \Rightarrow \mathbf{DB = 6\text{ cm}, DC = 9\text{ cm}}$ *(1,25đ)*. b) $DE \parallel AB \Rightarrow DE = 8 \cdot \frac{9}{15} = \mathbf{4{,}8\text{ cm}}$ *(0,75đ)*; $\widehat{EDA} = \widehat{DAB} = \widehat{DAE} \Rightarrow \triangle ADE$ cân tại $E$ *(0,5đ)*.",
        "c14_stem": r"Cho ba số thực $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Tính giá trị biểu thức $A = \dfrac{a^3 + b^3 + c^3}{abc} + 2025$.",
        "c14_sol": r"Chứng minh $a^3 + b^3 + c^3 = 3abc \Rightarrow A = 3 + 2025 = \mathbf{2028}$.",
    },
    {
        "code": "103",
        "short": [
            (r"Tỉ số của hai đoạn thẳng $AB = 9\text{ cm}$ và $CD = 12\text{ cm}$ (tối giản) là:", r"\dfrac{3}{4}"),
            (r"Biết $\dfrac{AB}{CD} = \dfrac{4}{5}$ và $CD = 25\text{ cm}$. Độ dài đoạn thẳng $AB$ là:", r"20\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM = 2, AB = 8, AN = 3$. Tính $AC$:", "12"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 6, AB = 15, BC = 20$. Tính $DE$:", "8"),
            (r"Điều kiện xác định của phân thức $\dfrac{x + 5}{x - 6}$ là:", r"x \ne 6"),
            (r"Rút gọn phân thức $\dfrac{10x^2y}{15xy^2}$ ta được kết quả là:", r"\dfrac{2x}{3y}"),
            (r"Kết quả của $\dfrac{x}{x + 5} + \dfrac{5}{x + 5}$ (với $x \ne -5$) là:", "1"),
            (r"Đường trung bình $PQ$ của $\triangle ABC$ ứng với cạnh $BC = 18\text{ cm}$ dài:", r"9\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 4, DB = 8, AE = 5$. Độ dài $EC$ là:", "10"),
            (r"Phân giác $AD$ của $\triangle ABC$: $AB=9, AC=12, DB=6$. Tính $DC$:", "8"),
        ],
        "c11": [
            (r"$\dfrac{5x + 4}{x + 3} - \dfrac{4x + 1}{x + 3}$", r"$\dfrac{x + 3}{x + 3} = \mathbf{1}$"),
            (r"$\dfrac{4}{x - 4} + \dfrac{8}{x^2 - 16}$", r"$\dfrac{4x + 24}{x^2 - 16}$"),
            (r"$\dfrac{x^2 - 25}{4x + 12} \cdot \dfrac{x + 3}{x - 5}$", r"$\mathbf{\dfrac{x + 5}{4}}$"),
            (r"$\dfrac{5x - 10}{x^2 - 9} : \dfrac{x - 2}{x + 3}$", r"$\mathbf{\dfrac{5}{x - 3}}$"),
            (r"$\left(\dfrac{1}{x - 3} + \dfrac{1}{x + 3}\right) \cdot \dfrac{x^2 - 9}{2x}$", r"$\mathbf{1}$"),
            (r"$\left(\dfrac{x}{x - 4} - \dfrac{16}{x^2 - 4x}\right) : \dfrac{x + 4}{x}$", r"$\mathbf{1}$"),
        ],
        "c12": [
            (r"$x(x - 5) - x^2 + 30 = 0$", r"$-5x + 30 = 0 \Rightarrow \mathbf{x = 6}$"),
            (r"$4x(x - 1) - 3(x - 1) = 0$", r"$(x - 1)(4x - 3) = 0 \Rightarrow \mathbf{x \in \{1; \dfrac{3}{4}\}}$"),
            (r"$(x + 3)^2 - 25 = 0$", r"$(x - 2)(x + 8) = 0 \Rightarrow \mathbf{x \in \{2; -8\}}$"),
            (r"$x^2 - 6x + 8 = 0$", r"$(x - 2)(x - 4) = 0 \Rightarrow \mathbf{x \in \{2; 4\}}$"),
        ],
        "c13_stem": r"Cho tam giác $ABC$ có $AB = 10\text{ cm}$, $AC = 15\text{ cm}$, $BC = 20\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ đường thẳng song song với $AB$ cắt $AC$ tại $E$.",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
        "c13_b": r"Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$.",
        "c13_sol": r"a) $\frac{DB}{10} = \frac{DC}{15} = \frac{20}{25} = \frac{4}{5} \Rightarrow \mathbf{DB = 8\text{ cm}, DC = 12\text{ cm}}$ *(1,25đ)*. b) $DE = 10 \cdot \frac{12}{20} = \mathbf{6\text{ cm}}$ *(0,75đ)*; $\widehat{EDA} = \widehat{DAB} = \widehat{DAE} \Rightarrow \triangle ADE$ cân tại $E$ *(0,5đ)*.",
        "c14_stem": r"Cho ba số thực $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Tính giá trị biểu thức $A = \dfrac{a^3 + b^3 + c^3}{abc} + 2027$.",
        "c14_sol": r"Chứng minh $a^3 + b^3 + c^3 = 3abc \Rightarrow A = 3 + 2027 = \mathbf{2030}$.",
    },
    {
        "code": "104",
        "short": [
            (r"Tỉ số của hai đoạn thẳng $AB = 12\text{ cm}$ và $CD = 16\text{ cm}$ (tối giản) là:", r"\dfrac{3}{4}"),
            (r"Biết $\dfrac{AB}{CD} = \dfrac{3}{4}$ và $CD = 28\text{ cm}$. Độ dài đoạn thẳng $AB$ là:", r"21\text{ cm}"),
            (r"$\triangle ABC$ có $MN \parallel BC$, $AM = 5, AB = 15, AN = 6$. Tính $AC$:", "18"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 5, AB = 10, BC = 14$. Tính $DE$:", "7"),
            (r"Điều kiện xác định của phân thức $\dfrac{x - 1}{x + 7}$ là:", r"x \ne -7"),
            (r"Rút gọn phân thức $\dfrac{12x^2y}{18xy^2}$ ta được kết quả là:", r"\dfrac{2x}{3y}"),
            (r"Kết quả của $\dfrac{x}{x - 4} - \dfrac{4}{x - 4}$ (với $x \ne 4$) là:", "1"),
            (r"Đường trung bình $HK$ của $\triangle ABC$ ứng với cạnh $BC = 20\text{ cm}$ dài:", r"10\text{ cm}"),
            (r"$\triangle ABC$ có $DE \parallel BC$, $AD = 5, DB = 10, AE = 6$. Độ dài $EC$ là:", "12"),
            (r"Phân giác $AD$ của $\triangle ABC$: $AB=12, AC=18, DB=6$. Tính $DC$:", "9"),
        ],
        "c11": [
            (r"$\dfrac{6x + 5}{x + 4} - \dfrac{5x + 1}{x + 4}$", r"$\dfrac{x + 4}{x + 4} = \mathbf{1}$"),
            (r"$\dfrac{5}{x - 5} + \dfrac{10}{x^2 - 25}$", r"$\dfrac{5x + 35}{x^2 - 25}$"),
            (r"$\dfrac{x^2 - 36}{5x + 15} \cdot \dfrac{x + 3}{x - 6}$", r"$\mathbf{\dfrac{x + 6}{5}}$"),
            (r"$\dfrac{6x - 18}{x^2 - 16} : \dfrac{x - 3}{x + 4}$", r"$\mathbf{\dfrac{6}{x - 4}}$"),
            (r"$\left(\dfrac{1}{x - 4} + \dfrac{1}{x + 4}\right) \cdot \dfrac{x^2 - 16}{2x}$", r"$\mathbf{1}$"),
            (r"$\left(\dfrac{x}{x - 5} - \dfrac{25}{x^2 - 5x}\right) : \dfrac{x + 5}{x}$", r"$\mathbf{1}$"),
        ],
        "c12": [
            (r"$x(x - 6) - x^2 + 42 = 0$", r"$-6x + 42 = 0 \Rightarrow \mathbf{x = 7}$"),
            (r"$5x(x - 4) - 2(x - 4) = 0$", r"$(x - 4)(5x - 2) = 0 \Rightarrow \mathbf{x \in \{4; \dfrac{2}{5}\}}$"),
            (r"$(x + 4)^2 - 36 = 0$", r"$(x - 2)(x + 10) = 0 \Rightarrow \mathbf{x \in \{2; -10\}}$"),
            (r"$x^2 - 8x + 15 = 0$", r"$(x - 3)(x - 5) = 0 \Rightarrow \mathbf{x \in \{3; 5\}}$"),
        ],
        "c13_stem": r"Cho tam giác $ABC$ có $AB = 9\text{ cm}$, $AC = 12\text{ cm}$, $BC = 14\text{ cm}$, đường phân giác $AD$ ($D \in BC$). Qua $D$ kẻ đường thẳng song song với $AB$ cắt $AC$ tại $E$.",
        "c13_a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
        "c13_b": r"Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$.",
        "c13_sol": r"a) $\frac{DB}{9} = \frac{DC}{12} = \frac{14}{21} = \frac{2}{3} \Rightarrow \mathbf{DB = 6\text{ cm}, DC = 8\text{ cm}}$ *(1,25đ)*. b) $DE = 9 \cdot \frac{8}{14} = \mathbf{\frac{36}{7}\text{ cm}}$ *(0,75đ)*; $\widehat{EDA} = \widehat{DAB} = \widehat{DAE} \Rightarrow \triangle ADE$ cân tại $E$ *(0,5đ)*.",
        "c14_stem": r"Cho ba số thực $a, b, c \ne 0$ thỏa mãn $a + b + c = 0$. Tính giá trị biểu thức $A = \dfrac{a^3 + b^3 + c^3}{abc} + 2024$.",
        "c14_sol": r"Chứng minh $a^3 + b^3 + c^3 = 3abc \Rightarrow A = 3 + 2024 = \mathbf{2027}$.",
    },
]

# =============================================================================
# TOÁN 8 - BUỔI 02: PHÂN TÍCH BIỂU ĐỒ & TỔNG ÔN CUỐI HỌC KỲ I
# =============================================================================
B2_DATA = [
    {
        "code": "101",
        "short": [
            (r"Khai triển $(x - 3)^2$ ta được kết quả là:", r"x^2 - 6x + 9"),
            (r"Phân tích đa thức $x^2 - 16$ thành nhân tử là:", r"(x-4)(x+4)"),
            (r"Giá trị của biểu thức $x^2 + 4x + 4$ tại $x = 8$ là:", "100"),
            (r"Tổng các góc trong một tứ giác lồi luôn bằng:", r"360^\circ"),
            (r"Hình chữ nhật có hai cạnh kề bằng nhau là hình gì?", "Hình vuông"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 10\text{ cm}$. Trung tuyến $AM$ dài:", r"5\text{ cm}"),
            (r"Giá trị của phân thức $\dfrac{x + 2}{x - 1}$ tại $x = 3$ là:", r"\dfrac{5}{2}"),
            (r"Lớp 8A có $40$ HS, $10$ HS giỏi. Tỉ lệ HS giỏi là bao nhiêu $\%$?", r"25\%"),
            (r"Số liệu tăng từ $80$ lên $100$ là tăng bao nhiêu $\%$?", r"25\%"),
            (r"Nghiệm của phương trình $x^2 - 4x = 0$ là:", r"0; 4"),
        ],
        "c11": [
            (r"Phân tích nhân tử: $3x^2 - 12x$", r"$3x(x - 4)$"),
            (r"Phân tích nhân tử: $x^2 - 6x + 9 - y^2$", r"$(x - 3 - y)(x - 3 + y)$"),
            (r"Phân tích nhân tử: $x^2 - 5x + 4$", r"$(x - 1)(x - 4)$"),
            (r"Rút gọn: $(x + 2)^2 - (x - 2)(x + 2)$", r"$4x + 8$"),
            (r"Rút gọn: $\dfrac{x^2 - 4}{x^2 + 4x + 4}$", r"$\dfrac{x - 2}{x + 2}$"),
            (r"Rút gọn: $\dfrac{2x}{x - 1} - \dfrac{2}{x - 1}$", r"$2$"),
        ],
        "c12": [
            (r"$(x + 3)^2 - x(x + 4) = 13$", r"$2x + 9 = 13 \Rightarrow \mathbf{x = 2}$"),
            (r"$x^2 - 9x + 14 = 0$", r"$(x - 2)(x - 7) = 0 \Rightarrow \mathbf{x \in \{2; 7\}}$"),
            (r"$x^3 - 9x = 0$", r"$x(x - 3)(x + 3) = 0 \Rightarrow \mathbf{x \in \{0; 3; -3\}}$"),
            (r"$\dfrac{x^2 - 4}{x - 2} = 0$ ($x \ne 2$)", r"$x + 2 = 0 \Rightarrow \mathbf{x = -2}$ (TMĐK)"),
        ],
        "c13_stem": r"Cho tam giác $ABC$ vuông tại $A$. Gọi $M$ là trung điểm của cạnh huyền $BC$. Kẻ $MD \perp AB$ tại $D$, $ME \perp AC$ tại $E$.",
        "c13_a": r"Chứng minh rằng tứ giác $ADME$ là hình chữ nhật.",
        "c13_b": r"Chứng minh rằng $D, E$ lần lượt là trung điểm của $AB, AC$, từ đó suy ra $DE \parallel BC$ và $DE = \dfrac{1}{2}BC$.",
        "c13_sol": r"a) Tứ giác $ADME$ có $\widehat{A} = \widehat{D} = \widehat{E} = 90^\circ \Rightarrow ADME$ là hình chữ nhật *(1,0đ)*. b) $MD \parallel AC$ (cùng $\perp AB$) và $M$ là trung điểm $BC \Rightarrow D$ là trung điểm $AB$; tương tự $E$ là trung điểm $AC$ *(0,5đ)*. Do đó $DE$ là đường trung bình của $\triangle ABC \Rightarrow DE \parallel BC$ và $DE = \frac{1}{2}BC$ *(0,5đ)*.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $M = \dfrac{10}{x^2 - 4x + 9}$.",
        "c14_sol": r"Ta có $x^2 - 4x + 9 = (x - 2)^2 + 5 \ge 5 > 0\ (\forall x) \Rightarrow M \le \frac{10}{5} = \mathbf{2}$. Dấu ``$=$'' xảy ra $\Leftrightarrow \mathbf{x = 2}$.",
    },
    {
        "code": "102",
        "short": [
            (r"Khai triển $(x - 4)^2$ ta được kết quả là:", r"x^2 - 8x + 16"),
            (r"Phân tích đa thức $x^2 - 25$ thành nhân tử là:", r"(x-5)(x+5)"),
            (r"Giá trị của biểu thức $x^2 + 6x + 9$ tại $x = 7$ là:", "100"),
            (r"Tổng các góc trong một tứ giác lồi luôn bằng:", r"360^\circ"),
            (r"Hình bình hành có một góc vuông là hình gì?", "Hình chữ nhật"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 12\text{ cm}$. Trung tuyến $AM$ dài:", r"6\text{ cm}"),
            (r"Giá trị của phân thức $\dfrac{x + 3}{x - 2}$ tại $x = 4$ là:", r"\dfrac{7}{2}"),
            (r"Lớp 8B có $40$ HS, $12$ HS giỏi. Tỉ lệ HS giỏi là bao nhiêu $\%$?", r"30\%"),
            (r"Số liệu tăng từ $50$ lên $60$ là tăng bao nhiêu $\%$?", r"20\%"),
            (r"Nghiệm của phương trình $x^2 - 5x = 0$ là:", r"0; 5"),
        ],
        "c11": [
            (r"Phân tích nhân tử: $4x^2 - 16x$", r"$4x(x - 4)$"),
            (r"Phân tích nhân tử: $x^2 - 8x + 16 - y^2$", r"$(x - 4 - y)(x - 4 + y)$"),
            (r"Phân tích nhân tử: $x^2 - 6x + 5$", r"$(x - 1)(x - 5)$"),
            (r"Rút gọn: $(x + 3)^2 - (x - 3)(x + 3)$", r"$6x + 18$"),
            (r"Rút gọn: $\dfrac{x^2 - 9}{x^2 + 6x + 9}$", r"$\dfrac{x - 3}{x + 3}$"),
            (r"Rút gọn: $\dfrac{3x}{x - 2} - \dfrac{6}{x - 2}$", r"$3$"),
        ],
        "c12": [
            (r"$(x + 4)^2 - x(x + 6) = 20$", r"$2x + 16 = 20 \Rightarrow \mathbf{x = 2}$"),
            (r"$x^2 - 8x + 12 = 0$", r"$(x - 2)(x - 6) = 0 \Rightarrow \mathbf{x \in \{2; 6\}}$"),
            (r"$x^3 - 16x = 0$", r"$x(x - 4)(x + 4) = 0 \Rightarrow \mathbf{x \in \{0; 4; -4\}}$"),
            (r"$\dfrac{x^2 - 9}{x - 3} = 0$ ($x \ne 3$)", r"$x + 3 = 0 \Rightarrow \mathbf{x = -3}$ (TMĐK)"),
        ],
        "c13_stem": r"Cho tam giác $MNP$ vuông tại $M$. Gọi $I$ là trung điểm của cạnh huyền $NP$. Kẻ $IH \perp MN$ tại $H$, $IK \perp MP$ tại $K$.",
        "c13_a": r"Chứng minh rằng tứ giác $MHIK$ là hình chữ nhật.",
        "c13_b": r"Chứng minh rằng $H, K$ lần lượt là trung điểm của $MN, MP$, từ đó suy ra $HK \parallel NP$ và $HK = \dfrac{1}{2}NP$.",
        "c13_sol": r"a) Tứ giác $MHIK$ có 3 góc vuông $\Rightarrow$ hình chữ nhật *(1,0đ)*. b) $H, K$ lần lượt là trung điểm $MN, MP \Rightarrow HK$ là đường trung bình $\triangle MNP \Rightarrow HK \parallel NP$ và $HK = \frac{1}{2}NP$ *(1,0đ)*.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $M = \dfrac{12}{x^2 - 6x + 13}$.",
        "c14_sol": r"$x^2 - 6x + 13 = (x - 3)^2 + 4 \ge 4 > 0 \Rightarrow M \le \frac{12}{4} = \mathbf{3}$. Dấu ``$=$'' xảy ra $\Leftrightarrow \mathbf{x = 3}$.",
    },
    {
        "code": "103",
        "short": [
            (r"Khai triển $(x - 5)^2$ ta được kết quả là:", r"x^2 - 10x + 25"),
            (r"Phân tích đa thức $x^2 - 36$ thành nhân tử là:", r"(x-6)(x+6)"),
            (r"Giá trị của biểu thức $x^2 + 8x + 16$ tại $x = 6$ là:", "100"),
            (r"Tổng các góc trong một tứ giác lồi luôn bằng:", r"360^\circ"),
            (r"Hình bình hành có hai cạnh kề bằng nhau là hình gì?", "Hình thoi"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 14\text{ cm}$. Trung tuyến $AM$ dài:", r"7\text{ cm}"),
            (r"Giá trị của phân thức $\dfrac{x + 4}{x - 1}$ tại $x = 3$ là:", r"\dfrac{7}{2}"),
            (r"Lớp 8C có $50$ HS, $15$ HS giỏi. Tỉ lệ HS giỏi là bao nhiêu $\%$?", r"30\%"),
            (r"Số liệu tăng từ $40$ lên $50$ là tăng bao nhiêu $\%$?", r"25\%"),
            (r"Nghiệm của phương trình $x^2 - 6x = 0$ là:", r"0; 6"),
        ],
        "c11": [
            (r"Phân tích nhân tử: $5x^2 - 20x$", r"$5x(x - 4)$"),
            (r"Phân tích nhân tử: $x^2 - 10x + 25 - y^2$", r"$(x - 5 - y)(x - 5 + y)$"),
            (r"Phân tích nhân tử: $x^2 - 7x + 6$", r"$(x - 1)(x - 6)$"),
            (r"Rút gọn: $(x + 4)^2 - (x - 4)(x + 4)$", r"$8x + 32$"),
            (r"Rút gọn: $\dfrac{x^2 - 16}{x^2 + 8x + 16}$", r"$\dfrac{x - 4}{x + 4}$"),
            (r"Rút gọn: $\dfrac{4x}{x - 3} - \dfrac{12}{x - 3}$", r"$4$"),
        ],
        "c12": [
            (r"$(x + 5)^2 - x(x + 8) = 29$", r"$2x + 25 = 29 \Rightarrow \mathbf{x = 2}$"),
            (r"$x^2 - 9x + 18 = 0$", r"$(x - 3)(x - 6) = 0 \Rightarrow \mathbf{x \in \{3; 6\}}$"),
            (r"$x^3 - 25x = 0$", r"$x(x - 5)(x + 5) = 0 \Rightarrow \mathbf{x \in \{0; 5; -5\}}$"),
            (r"$\dfrac{x^2 - 16}{x - 4} = 0$ ($x \ne 4$)", r"$x + 4 = 0 \Rightarrow \mathbf{x = -4}$ (TMĐK)"),
        ],
        "c13_stem": r"Cho tam giác $DEF$ vuông tại $D$. Gọi $O$ là trung điểm của cạnh huyền $EF$. Kẻ $OA \perp DE$ tại $A$, $OB \perp DF$ tại $B$.",
        "c13_a": r"Chứng minh rằng tứ giác $DAOB$ là hình chữ nhật.",
        "c13_b": r"Chứng minh rằng $A, B$ lần lượt là trung điểm của $DE, DF$, từ đó suy ra $AB \parallel EF$ và $AB = \dfrac{1}{2}EF$.",
        "c13_sol": r"a) $DAOB$ có 3 góc vuông $\Rightarrow$ hình chữ nhật *(1,0đ)*. b) $A, B$ là trung điểm $DE, DF \Rightarrow AB$ là đường trung bình $\triangle DEF \Rightarrow AB \parallel EF, AB = \frac{1}{2}EF$ *(1,0đ)*.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $M = \dfrac{15}{x^2 - 2x + 6}$.",
        "c14_sol": r"$x^2 - 2x + 6 = (x - 1)^2 + 5 \ge 5 > 0 \Rightarrow M \le \frac{15}{5} = \mathbf{3}$. Dấu ``$=$'' xảy ra $\Leftrightarrow \mathbf{x = 1}$.",
    },
    {
        "code": "104",
        "short": [
            (r"Khai triển $(x - 6)^2$ ta được kết quả là:", r"x^2 - 12x + 36"),
            (r"Phân tích đa thức $x^2 - 49$ thành nhân tử là:", r"(x-7)(x+7)"),
            (r"Giá trị của biểu thức $x^2 + 2x + 1$ tại $x = 9$ là:", "100"),
            (r"Tổng các góc trong một tứ giác lồi luôn bằng:", r"360^\circ"),
            (r"Hình thoi có một góc vuông là hình gì?", "Hình vuông"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 16\text{ cm}$. Trung tuyến $AM$ dài:", r"8\text{ cm}"),
            (r"Giá trị của phân thức $\dfrac{x + 5}{x - 2}$ tại $x = 4$ là:", r"\dfrac{9}{2}"),
            (r"Lớp 8D có $40$ HS, $16$ HS giỏi. Tỉ lệ HS giỏi là bao nhiêu $\%$?", r"40\%"),
            (r"Số liệu tăng từ $100$ lên $120$ là tăng bao nhiêu $\%$?", r"20\%"),
            (r"Nghiệm của phương trình $x^2 - 7x = 0$ là:", r"0; 7"),
        ],
        "c11": [
            (r"Phân tích nhân tử: $6x^2 - 24x$", r"$6x(x - 4)$"),
            (r"Phân tích nhân tử: $x^2 - 4x + 4 - y^2$", r"$(x - 2 - y)(x - 2 + y)$"),
            (r"Phân tích nhân tử: $x^2 - 8x + 7$", r"$(x - 1)(x - 7)$"),
            (r"Rút gọn: $(x + 5)^2 - (x - 5)(x + 5)$", r"$10x + 50$"),
            (r"Rút gọn: $\dfrac{x^2 - 25}{x^2 + 10x + 25}$", r"$\dfrac{x - 5}{x + 5}$"),
            (r"Rút gọn: $\dfrac{5x}{x - 4} - \dfrac{20}{x - 4}$", r"$5$"),
        ],
        "c12": [
            (r"$(x + 6)^2 - x(x + 10) = 40$", r"$2x + 36 = 40 \Rightarrow \mathbf{x = 2}$"),
            (r"$x^2 - 10x + 21 = 0$", r"$(x - 3)(x - 7) = 0 \Rightarrow \mathbf{x \in \{3; 7\}}$"),
            (r"$x^3 - 36x = 0$", r"$x(x - 6)(x + 6) = 0 \Rightarrow \mathbf{x \in \{0; 6; -6\}}$"),
            (r"$\dfrac{x^2 - 25}{x - 5} = 0$ ($x \ne 5$)", r"$x + 5 = 0 \Rightarrow \mathbf{x = -5}$ (TMĐK)"),
        ],
        "c13_stem": r"Cho tam giác $PQR$ vuông tại $P$. Gọi $N$ là trung điểm của cạnh huyền $QR$. Kẻ $NE \perp PQ$ tại $E$, $NF \perp PR$ tại $F$.",
        "c13_a": r"Chứng minh rằng tứ giác $PENF$ là hình chữ nhật.",
        "c13_b": r"Chứng minh rằng $E, F$ lần lượt là trung điểm của $PQ, PR$, từ đó suy ra $EF \parallel QR$ và $EF = \dfrac{1}{2}QR$.",
        "c13_sol": r"a) $PENF$ có 3 góc vuông $\Rightarrow$ hình chữ nhật *(1,0đ)*. b) $E, F$ là trung điểm $PQ, PR \Rightarrow EF$ là đường trung bình $\triangle PQR \Rightarrow EF \parallel QR, EF = \frac{1}{2}QR$ *(1,0đ)*.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $M = \dfrac{18}{x^2 - 8x + 22}$.",
        "c14_sol": r"$x^2 - 8x + 22 = (x - 4)^2 + 6 \ge 6 > 0 \Rightarrow M \le \frac{18}{6} = \mathbf{3}$. Dấu ``$=$'' xảy ra $\Leftrightarrow \mathbf{x = 4}$.",
    },
]

def run_session(buoi_num, c11_title, c12_title, topic, data, dk11=6, dk12a=5, dk12b=6, dk13=10, dk14=8, include_c14=True):
    bdir = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    tex_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.tex"
    pdf_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.pdf"
    with open(os.path.join(bdir, tex_name), "w", encoding="utf-8") as f:
        f.write(build_session_tex(buoi_num, c11_title, c12_title, data, dk11=dk11, dk12a=dk12a, dk12b=dk12b, dk13=dk13, dk14=dk14, include_c14=include_c14))
    with open(os.path.join(bdir, "DAP_AN_VA_THANG_DIEM.md"), "w", encoding="utf-8") as f:
        f.write(build_dap_an_md(buoi_num, topic, data, include_c14=include_c14))
    for _ in (1, 2):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=bdir, capture_output=True, text=True, errors="replace")
    if res.returncode != 0:
        print(f"ERROR LOP8 B{buoi_num}:", res.stdout[-1000:])
    doc = pymupdf.open(os.path.join(bdir, pdf_name))
    print(f"LOP8 Buoi {buoi_num}: {len(doc)} pages (Target: 8)")
    for i in range(len(doc)):
        pix = doc[i].get_pixmap(dpi=150)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        ys = np.where(np.mean(arr, axis=2) < 250)[0]
        m = ((pix.h - ys[-1]) / 150.0) * 25.4 if len(ys) else 0
        print(f"  Page {i+1}: bottom = {m:.2f} mm")
    doc[0].get_pixmap(dpi=150).save(os.path.join(bdir, "page_1.png"))
    doc[1].get_pixmap(dpi=150).save(os.path.join(bdir, "page_2.png"))
    doc.close()
    for ext in (".aux", ".log", ".thm"):
        p = os.path.join(bdir, tex_name.replace(".tex", ext))
        if os.path.exists(p): os.remove(p)

if __name__ == "__main__":
    run_session(
        1,
        r"Rút gọn các biểu thức sau (với điều kiện các phân thức có nghĩa):",
        r"Tìm $x$, biết:",
        "Định lí Thalès & Rút gọn phân thức + Phân giác Thalès",
        B1_DATA,
        dk11=(5, 6, 6), dk12a=6, dk12b=7, dk13=20, include_c14=False
    )
