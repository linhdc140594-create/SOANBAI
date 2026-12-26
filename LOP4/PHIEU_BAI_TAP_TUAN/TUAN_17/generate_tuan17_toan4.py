# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Bài Tập Tuần 17 - Toán 4 (7 mã đề: 1701--1707, chính xác 14 trang A4)
Nguồn nội dung: Lấy trực tiếp 7 đề chuẩn cấu trúc Sở GD&ĐT Hà Tĩnh 2026–2027
từ LOP4/DETHICHK1_HA_TINH_2026_2027 (De_01 -> De_07), chuyển chuẩn hóa thành:
  - Header 3 cột: Họ & Tên: | Mã HS: (4 ô) | 170X - 1/2
  - Footer giữa đáy trang: TOÁN 4 - TUẦN 17
  - 01 file dùng chung (Phieu_Bai_Tap_Tuan_17_Toan4.pdf — 14 trang)
  - 03 file ghi sẵn tên 3 học sinh (TÙNG LÂM, ANH QUÂN, MINH SANG — mỗi file 14 trang)
  - 01 file Đáp án PDF 7 trang (kèm hình TikZ đáp án Câu 7) + DAP_AN_VA_THANG_DIEM.md
"""
import os
import re
import sys
import subprocess
import pymupdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "DETHICHK1_HA_TINH_2026_2027"))
sys.path.insert(0, SRC_DIR)

from data_10_de_lop4 import EXAMS, TIKZ_Q11, TIKZ_Q12, make_grid_q7_tikz

LETTERS = ["A", "B", "C", "D"]
WEEK_EXAMS = EXAMS[:7]  # 7 mã đề cho 7 ngày Tuần 17: 1701 -> 1707

PREAMBLE_EXAM = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage{fancyhdr}
\usetikzlibrary{calc,arrows.meta}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\setlength{\fboxsep}{5pt}
\setlength{\fboxrule}{0.5pt}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\fancyfoot[C]{\small\textbf{TOÁN 4 - TUẦN 17}}

% 4 ô Mã HS chuẩn (TLTT | 14 | 05 | 2013)
\newcommand{\oMaHS}{%
  \begin{tikzpicture}[baseline=-0.35em]
    \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
    \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
    \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
    \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
  \end{tikzpicture}%
}

% Ô vuông điền Đ/S
\newcommand{\oDS}{%
  \tikz[baseline=-0.28em]\draw[line width=0.6pt] (0,0) rectangle (0.56,0.52);%
}

% Dòng kẻ chấm mờ chuẩn viết tay (18.5pt)
\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.5pt%
  \vspace{0.8mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!55}\dotfill}\par%
  }%
  \vspace{0.5mm}%
  \endgroup%
}

% Câu TN 1 hàng 4 cột
\newcommand{\cauTN}[6]{%
  \noindent\textbf{Câu #1 (0,5đ).} #2\par\vspace{0.5mm}%
  \noindent%
  \makebox[0.25\linewidth][l]{\textbf{A.} #3}%
  \makebox[0.25\linewidth][l]{\textbf{B.} #4}%
  \makebox[0.25\linewidth][l]{\textbf{C.} #5}%
  \makebox[0.25\linewidth][l]{\textbf{D.} #6}\par\vspace{1.4mm}%
}

% Câu TN 2 hàng 2 cột
\newcommand{\cauTNHaiDong}[6]{%
  \noindent\textbf{Câu #1 (0,5đ).} #2\par\vspace{0.5mm}%
  \noindent%
  \makebox[0.50\linewidth][l]{\textbf{A.} #3}%
  \makebox[0.50\linewidth][l]{\textbf{B.} #4}\par\vspace{0.4mm}%
  \noindent%
  \makebox[0.50\linewidth][l]{\textbf{C.} #5}%
  \makebox[0.50\linewidth][l]{\textbf{D.} #6}\par\vspace{1.4mm}%
}

\begin{document}
\fontsize{10.4pt}{13.6pt}\selectfont
"""


def render_single_exam_body(e, idx, student_name=""):
    n = e["num"]
    code = f"17{idx:02d}"
    name_cell = f"\\textbf{{Họ \\& Tên:}} \\textbf{{{student_name}}}" if student_name else r"\textbf{Họ \& Tên:}"

    q2 = e["q2"]
    q2_macro = r"\cauTNHaiDong" if q2.get("two_col") else r"\cauTN"
    q2_tex = f"{q2_macro}{{2}}{{{q2['q']}}}{{{q2['opts'][0]}}}{{{q2['opts'][1]}}}{{{q2['opts'][2]}}}{{{q2['opts'][3]}}}"

    q3 = e["q3"]
    q3_macro = r"\cauTNHaiDong" if q3.get("two_col") else r"\cauTN"
    q3_tex = f"{q3_macro}{{3}}{{{q3['q']}}}{{{q3['opts'][0]}}}{{{q3['opts'][1]}}}{{{q3['opts'][2]}}}{{{q3['opts'][3]}}}"

    q6 = e["q6"]
    q6_tex = (
        f"\\cauTNHaiDong{{6}}{{{q6['q']}}}"
        f"{{{q6['opts'][0]}}}{{{q6['opts'][1]}}}{{{q6['opts'][2]}}}{{{q6['opts'][3]}}}"
    )

    gw, gh = e["q7"]["grid"]
    q7_tikz = make_grid_q7_tikz(gw, gh, e["q7"]["given"], add_segs=None, scale=0.52)

    q8 = e["q8"]
    q8_tex = (
        f"\\cauTN{{8}}{{{q8['q']}}}"
        f"{{{q8['opts'][0]}}}{{{q8['opts'][1]}}}{{{q8['opts'][2]}}}{{{q8['opts'][3]}}}"
    )

    d10, d11, d12 = 4, 9, 9
    q9_box_h = "4.8cm" if q2.get("two_col") else "5.4cm"

    return rf"""
% ==================== MÃ ĐỀ {code} - TRANG 1/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}{name_cell} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 1}} \\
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

\vspace{{1.8mm}}

\noindent\textbf{{PHẦN I. TRẮC NGHIỆM (4,0 điểm)}} \textit{{(Khoanh vào chữ cái trước đáp án đúng hoặc thực hiện theo yêu cầu)}}\par
\vspace{{1.5mm}}

\noindent\textbf{{Câu 1 (0,5đ).}} Đúng ghi \textbf{{Đ}}, sai ghi \textbf{{S}} vào ô trống:\par\vspace{{0.8mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}X@{{\hspace{{3mm}}}}r@{{}}}}
  \textbf{{a)}} {e['q1']['a']} & \oDS \\[1.4mm]
  \textbf{{b)}} {e['q1']['b']} & \oDS \\
\end{{tabularx}}
\vspace{{1.5mm}}

{q2_tex}
{q3_tex}

\noindent\textbf{{Câu 4 (0,5đ).}} Viết số thích hợp vào chỗ chấm:\par\vspace{{0.8mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}X@{{\hspace{{6mm}}}}X@{{}}}}
  \textbf{{a)}} {e['q4']['a']} & \textbf{{b)}} {e['q4']['b']} \\
\end{{tabularx}}
\vspace{{1.6mm}}

\noindent\textbf{{Câu 5 (0,5đ).}} Tính nhẩm:\par\vspace{{0.8mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}X@{{\hspace{{6mm}}}}X@{{}}}}
  \textbf{{a)}} {e['q5']['a']} & \textbf{{b)}} {e['q5']['b']} \\
\end{{tabularx}}
\vspace{{1.6mm}}

{q6_tex}

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}m{{0.54\linewidth}}@{{\hspace{{3mm}}}}>{{\centering\arraybackslash}}X@{{}}}}
  \textbf{{Câu 7 (0,5đ).}} {e['q7']['q']}\par\vspace{{1.2mm}}
  \textit{{(Học sinh dùng thước kẻ vẽ trực tiếp lên hình lưới ô vuông bên cạnh.)}}
  &
  {q7_tikz}
\end{{tabularx}}
\vspace{{1.6mm}}

{q8_tex}

\vspace{{1.0mm}}
\noindent\textbf{{PHẦN II. TỰ LUẬN (6,0 điểm)}}\par
\vspace{{1.4mm}}

\noindent\textbf{{Câu 9 (2,0 điểm). Đặt tính rồi tính:}}\par\vspace{{1.0mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|X|X|}}
\hline
\rule{{0pt}}{{4.5mm}}\textbf{{a)}} {e['q9']['a'][1]} &
\textbf{{b)}} {e['q9']['b'][1]} &
\textbf{{c)}} {e['q9']['c'][1]} &
\textbf{{d)}} {e['q9']['d'][1]} \\
\rule{{0pt}}{{{q9_box_h}}} & & & \\
\hline
\end{{tabularx}}

\newpage
% ==================== MÃ ĐỀ {code} - TRANG 2/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}{name_cell} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 2}} \\
\hline
\end{{tabularx}}

\vspace{{2.0mm}}

\noindent\textbf{{Câu 10 (1,0 điểm). Tính bằng cách thuận tiện nhất:}}\par\vspace{{1.0mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\rule{{0pt}}{{4.8mm}}\textbf{{a)}} {e['q10']['a_expr']}\par\dongke{{{d10}}} &
\textbf{{b)}} {e['q10']['b_expr']}\par\dongke{{{d10}}} \\
\hline
\end{{tabularx}}

\vspace{{2.2mm}}

\noindent\fbox{{\parbox{{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}}{{%
  \vspace{{0.8mm}}%
  \noindent\begin{{minipage}}[c]{{0.58\linewidth}}%
    \textbf{{Câu 11 (1,5 điểm).}} {e['q11']['stem']}\par\vspace{{1.0mm}}%
    \textbf{{a) (0,75 điểm)}} {e['q11']['a']}\par\vspace{{0.8mm}}%
    \textbf{{b) (0,75 điểm)}} {e['q11']['b']}%
  \end{{minipage}}\hfill%
  \begin{{minipage}}[c]{{0.39\linewidth}}%
    \centering
    {TIKZ_Q11[n]}
  \end{{minipage}}\par\vspace{{1.0mm}}%
  \noindent\textit{{Bài giải:}}\dongke{{{d11}}}%
}}}}

\vspace{{2.2mm}}

\noindent\fbox{{\parbox{{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}}{{%
  \vspace{{0.8mm}}%
  \noindent\begin{{minipage}}[c]{{0.55\linewidth}}%
    \textbf{{Câu 12 (1,5 điểm).}} {e['q12']['stem']}\par\vspace{{1.0mm}}%
    \textbf{{a) (0,75 điểm)}} {e['q12']['a']}\par\vspace{{0.8mm}}%
    \textbf{{b) (0,75 điểm)}} {e['q12']['b']}%
  \end{{minipage}}\hfill%
  \begin{{minipage}}[c]{{0.42\linewidth}}%
    \centering
    {TIKZ_Q12[n]}
  \end{{minipage}}\par\vspace{{1.0mm}}%
  \noindent\textit{{Bài giải:}}\dongke{{{d12}}}%
}}}}
"""


def build_week17_tex(student_name=""):
    parts = [PREAMBLE_EXAM]
    for i, e in enumerate(WEEK_EXAMS, start=1):
        parts.append(render_single_exam_body(e, i, student_name=student_name))
        if i < len(WEEK_EXAMS):
            parts.append("\n\\newpage\n")
    parts.append("\n\\end{document}\n")
    return "".join(parts)


PREAMBLE_SOL = r"""\documentclass[10.5pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.8cm, bottom=1.0cm, left=0.9cm, right=0.9cm]{geometry}
\usetikzlibrary{calc,arrows.meta}

\setlength{\parskip}{0pt}
\setlength{\parindent}{0pt}
\pagestyle{empty}

\begin{document}
\fontsize{10pt}{13.5pt}\selectfont
"""


def build_week17_sol_tex():
    parts = [PREAMBLE_SOL]
    for idx, e in enumerate(WEEK_EXAMS, start=1):
        code = f"17{idx:02d}"
        gw, gh = e["q7"]["grid"]
        q7_sol_tikz = make_grid_q7_tikz(gw, gh, e["q7"]["given"], add_segs=e["q7"]["add"], scale=0.45)
        q11_lines = "\n".join([f"\\item {s}" for s in e["q11"]["sol"]])
        q12_lines = "\n".join([f"\\item {s}" for s in e["q12"]["sol"]])
        parts.append(rf"""
\begin{{center}}
  \textbf{{\large HƯỚNG DẪN CHẤM \& ĐÁP ÁN CHI TIẾT — MÃ ĐỀ {code}}}\\[2pt]
  \textit{{Phiếu Bài Tập Tuần 17 — Môn Toán lớp 4 (Chuẩn cấu trúc Sở GD\&ĐT Hà Tĩnh 2026–2027)}}
\end{{center}}
\vspace{{1.5mm}}

\noindent\textbf{{PHẦN I. TRẮC NGHIỆM (4,0 điểm — mỗi câu đúng được 0,5 điểm)}}\par\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|c|c|c|c|c|c|c|}}
\hline
\textbf{{Câu 1}} & \textbf{{Câu 2}} & \textbf{{Câu 3}} & \textbf{{Câu 4}} & \textbf{{Câu 5}} & \textbf{{Câu 6}} & \textbf{{Câu 8}} \\
\hline
\rule{{0pt}}{{5mm}}a) \textbf{{{e['q1']['ans'][0]}}};\; b) \textbf{{{e['q1']['ans'][1]}}} &
\textbf{{{LETTERS[e['q2']['ans']]}}} &
\textbf{{{LETTERS[e['q3']['ans']]}}} &
a) {e['q4']['ans'][0]};\; b) {e['q4']['ans'][1]} &
a) {e['q5']['ans'][0]};\; b) {e['q5']['ans'][1]} &
\textbf{{{LETTERS[e['q6']['ans']]}}} &
\textbf{{{LETTERS[e['q8']['ans']]}}} \\
\hline
\end{{tabularx}}
\vspace{{1.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|m{{0.58\linewidth}}|>{{\centering\arraybackslash}}X|}}
\hline
\vspace{{0.8mm}}\textbf{{Câu 7 (0,5 điểm — Vẽ hình trên lưới ô vuông):}}\par\vspace{{0.6mm}}
{e['q7']['sol_desc']}\par\vspace{{0.6mm}}
\textit{{(Đoạn nét đứt màu đỏ là $2$ đoạn thẳng học sinh cần vẽ thêm.)}}\vspace{{0.8mm}}
&
\vspace{{1.0mm}}{q7_sol_tikz}\vspace{{1.0mm}}
\\ \hline
\end{{tabularx}}

\vspace{{2.5mm}}
\noindent\textbf{{PHẦN II. TỰ LUẬN (6,0 điểm)}}\par\vspace{{1.5mm}}

\noindent\textbf{{Câu 9 (2,0 điểm — mỗi phép tính đặt tính đúng và ra kết quả đúng được 0,5 điểm):}}\par\vspace{{1.0mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|X|X|}}
\hline
\rule{{0pt}}{{4.8mm}}\textbf{{a)}} {e['q9']['a'][1]} &
\textbf{{b)}} {e['q9']['b'][1]} &
\textbf{{c)}} {e['q9']['c'][1]} &
\textbf{{d)}} {e['q9']['d'][1]} \\
$= \mathbf{{{e['q9']['a'][2].strip('$')}}}$ &
$= \mathbf{{{e['q9']['b'][2].strip('$')}}}$ &
$= \mathbf{{{e['q9']['c'][2].strip('$')}}}$ &
$= \mathbf{{{e['q9']['d'][2].strip('$')}}}$ \\[1mm]
\hline
\end{{tabularx}}

\vspace{{2.2mm}}
\noindent\textbf{{Câu 10 (1,0 điểm — mỗi ý tính thuận tiện đúng được 0,5 điểm):}}\par\vspace{{0.8mm}}
\noindent\textbf{{a)}} ${e['q10']['a_expr'].strip('$')} = {e['q10']['a_sol'].strip('$')}$.\par\vspace{{0.8mm}}
\noindent\textbf{{b)}} ${e['q10']['b_expr'].strip('$')} = {e['q10']['b_sol'].strip('$')}$.

\vspace{{2.2mm}}
\noindent\textbf{{Câu 11 (1,5 điểm — ý a: 0,75 điểm; ý b: 0,75 điểm):}}\par\vspace{{0.4mm}}
\begin{{itemize}}\setlength{{\itemsep}}{{1.5pt}}\setlength{{\parsep}}{{0pt}}\setlength{{\topsep}}{{1pt}}
{q11_lines}
\end{{itemize}}

\vspace{{2.0mm}}
\noindent\textbf{{Câu 12 (1,5 điểm — ý a: 0,75 điểm; ý b: 0,75 điểm):}}\par\vspace{{0.4mm}}
\begin{{itemize}}\setlength{{\itemsep}}{{1.5pt}}\setlength{{\parsep}}{{0pt}}\setlength{{\topsep}}{{1pt}}
{q12_lines}
\end{{itemize}}

\vspace{{2.0mm}}
\noindent\textit{{Lưu ý chấm điểm: Học sinh giải theo cách khác đúng và lập luận chặt chẽ vẫn đạt điểm tối đa; thiếu đơn vị hoặc đáp số trừ $0{{,}}25$ điểm toàn bài.}}
""")
        if idx < len(WEEK_EXAMS):
            parts.append("\n\\newpage\n")
    parts.append("\n\\end{document}\n")
    return "".join(parts)


def build_md_answers():
    lines = [
        "# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT — PHIẾU BÀI TẬP TUẦN 17 TOÁN 4 (MÃ 1701 – 1707)",
        "",
        "- **Nguồn đề:** 07 đề ôn tập chuẩn cấu trúc Sở GD&ĐT Hà Tĩnh 2026–2027 (`De_01` $\\to$ `De_07` từ `LOP4/DETHICHK1_HA_TINH_2026_2027`).",
        "- **Cấu trúc:** 8 câu Trắc nghiệm (4,0 điểm — 0,5đ/câu) + 4 câu Tự luận (6,0 điểm).",
        "",
        "## I. BẢNG ĐÁP ÁN PHẦN TRẮC NGHIỆM (4,0 ĐIỂM)",
        "",
        "| Mã đề | Câu 1 (Đ/S) | Câu 2 | Câu 3 | Câu 4 (Đổi đơn vị) | Câu 5 (Tính nhẩm) | Câu 6 | Câu 7 (Vẽ hình) | Câu 8 |",
        "| :---: | :---: | :---: | :---: | :--- | :--- | :---: | :--- | :---: |",
    ]
    for idx, e in enumerate(WEEK_EXAMS, start=1):
        code = f"17{idx:02d}"
        c1 = f"a) {e['q1']['ans'][0]}; b) {e['q1']['ans'][1]}"
        c2 = LETTERS[e["q2"]["ans"]]
        c3 = LETTERS[e["q3"]["ans"]]
        c4 = f"a) {e['q4']['ans'][0]}; b) {e['q4']['ans'][1]}"
        c5 = f"a) {e['q5']['ans'][0]}; b) {e['q5']['ans'][1]}"
        c6 = LETTERS[e["q6"]["ans"]]
        c7 = "Hình bình hành" if "hình bình hành" in e["q7"]["q"] else "Hình thoi"
        c8 = LETTERS[e["q8"]["ans"]]
        lines.append(f"| **{code}** | {c1} | **{c2}** | **{c3}** | {c4} | {c5} | **{c6}** | {c7} | **{c8}** |")

    lines.append("")
    lines.append("## II. ĐÁP ÁN & THANG ĐIỂM PHẦN TỰ LUẬN (6,0 ĐIỂM)")
    lines.append("")
    for idx, e in enumerate(WEEK_EXAMS, start=1):
        code = f"17{idx:02d}"
        lines.append(f"### MÃ ĐỀ {code}")
        lines.append(
            f"- **Câu 9 (2,0đ — 0,5đ/ý):** a) {e['q9']['a'][2]}; b) {e['q9']['b'][2]}; "
            f"c) {e['q9']['c'][2]}; d) {e['q9']['d'][2]}."
        )
        lines.append(
            f"- **Câu 10 (1,0đ — 0,5đ/ý):** a) ${e['q10']['a_sol'].strip('$')}$; "
            f"b) ${e['q10']['b_sol'].strip('$')}$."
        )
        q11_md = " | ".join(re.sub(r"\\textbf\{([^}]*)\}", r"**\1**", s) for s in e["q11"]["sol"])
        q12_md = " | ".join(re.sub(r"\\textbf\{([^}]*)\}", r"**\1**", s) for s in e["q12"]["sol"])
        lines.append("- **Câu 11 (1,5đ — mỗi ý 0,75đ):** " + q11_md)
        lines.append("- **Câu 12 (1,5đ — mỗi ý 0,75đ):** " + q12_md)
        lines.append("")
    return "\n".join(lines)


def compile_tex(tex_path, expected_pages, remove_tex=False):
    cwd = os.path.dirname(tex_path)
    fname = os.path.basename(tex_path)
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", fname],
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    pdf_path = tex_path[:-4] + ".pdf"
    if res.returncode != 0 or not os.path.exists(pdf_path):
        print(f"COMPILE FAILED ({res.returncode}): {tex_path}\n{res.stdout[-1500:]}")
        raise RuntimeError(f"Failed compiling {tex_path}")
    for ext in (".aux", ".log", ".out"):
        p = tex_path[:-4] + ext
        if os.path.exists(p):
            os.remove(p)
    if remove_tex and os.path.exists(tex_path):
        os.remove(tex_path)
    doc = pymupdf.open(pdf_path)
    n_pages = len(doc)
    doc.close()
    print(f"OK: {os.path.basename(pdf_path)} -> {n_pages} pages")
    assert n_pages == expected_pages, f"{pdf_path}: {n_pages} != {expected_pages}"
    return pdf_path


def main():
    # 1. File dùng chung (giữ .tex + .pdf)
    master_tex = os.path.join(BASE_DIR, "Phieu_Bai_Tap_Tuan_17_Toan4.tex")
    with open(master_tex, "w", encoding="utf-8") as f:
        f.write(build_week17_tex(student_name=""))
    compile_tex(master_tex, expected_pages=14, remove_tex=False)

    # 2. 03 file ghi sẵn tên cho 3 học sinh (giống Tuần 16: giữ .pdf gọn gàng)
    students = [
        ("TUNG_LAM", "TÙNG LÂM"),
        ("ANH_QUAN", "ANH QUÂN"),
        ("MINH_SANG", "MINH SANG"),
    ]
    for slug, display_name in students:
        st_tex = os.path.join(BASE_DIR, f"Phieu_Bai_Tap_Tuan_17_Toan4_{slug}.tex")
        with open(st_tex, "w", encoding="utf-8") as f:
            f.write(build_week17_tex(student_name=display_name))
        compile_tex(st_tex, expected_pages=14, remove_tex=True)

    # 3. File đáp án PDF (7 trang) + Markdown
    sol_tex = os.path.join(BASE_DIR, "DAP_AN_TUAN_17_TOAN4.tex")
    with open(sol_tex, "w", encoding="utf-8") as f:
        f.write(build_week17_sol_tex())
    compile_tex(sol_tex, expected_pages=7, remove_tex=True)

    md_path = os.path.join(BASE_DIR, "DAP_AN_VA_THANG_DIEM.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(build_md_answers())
    print("WROTE DAP_AN_VA_THANG_DIEM.md OK!")


if __name__ == "__main__":
    main()
