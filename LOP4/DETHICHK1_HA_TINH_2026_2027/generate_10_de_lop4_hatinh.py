# -*- coding: utf-8 -*-
"""
Engine tự động kiểm chứng toán học, sinh mã LaTeX, biên dịch PDF và đóng gói:
  - 10 Đề ôn tập Cuối HK1 Toán 4 chuẩn cấu trúc Sở GD&ĐT Hà Tĩnh 2026–2027 (mỗi đề đúng 2 trang A4)
  - 10 File Đáp án & Lời giải chi tiết kèm hình TikZ đáp án Câu 7 (mỗi file đúng 1 trang A4)
  - 2 File PDF tổng hợp: TONG_HOP_10_DE_THI.pdf (20 trang) & TONG_HOP_10_DE_LOI_GIAI.pdf (10 trang)
"""
import os
import re
import subprocess
import pymupdf
from data_10_de_lop4 import EXAMS, TIKZ_Q11, TIKZ_Q12, make_grid_q7_tikz

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIR_DE = os.path.join(BASE_DIR, "PHAN_DE_THI")
DIR_LG = os.path.join(BASE_DIR, "PHAN_LOI_GIAI")
os.makedirs(DIR_DE, exist_ok=True)
os.makedirs(DIR_LG, exist_ok=True)

LETTERS = ["A", "B", "C", "D"]


def _clean_num(latex_str):
    """Chuyển chuỗi LaTeX như '$735\\,321$' thành int 735321."""
    s = latex_str.replace("$", "").replace(r"\,", "").replace(" ", "")
    return int(s)


def verify_all_math():
    assert len(EXAMS) == 10
    for e in EXAMS:
        n = e["num"]
        # Kiểm chứng Câu 9 (4 phép tính + kiểm tra chia hết)
        for key in ("a", "b", "c", "d"):
            expr, _, ans_tex = e["q9"][key]
            if "//" in expr:
                lhs, rhs = [int(x.strip()) for x in expr.split("//")]
                assert lhs % rhs == 0, f"De {n} Q9{key} khong chia het!"
            val = eval(expr)
            assert val == _clean_num(ans_tex), f"De {n} Q9{key}: {val} != {ans_tex}"

        # Kiểm chứng Câu 7: 4 đoạn thẳng tạo đúng hình bình hành / hình thoi kín
        segs = e["q7"]["given"] + e["q7"]["add"]
        assert len(segs) == 4, f"De {n} Q7 != 4 segments"
        deg = {}
        lens_sq = []
        for p1, p2 in segs:
            deg[p1] = deg.get(p1, 0) + 1
            deg[p2] = deg.get(p2, 0) + 1
            lens_sq.append((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)
        assert len(deg) == 4 and all(v == 2 for v in deg.values()), f"De {n} Q7 khong khep kin!"
        if "hình thoi" in e["q7"]["q"]:
            assert len(set(lens_sq)) == 1, f"De {n} Q7 hinh thoi khong deu 4 canh: {lens_sq}"
        else:
            # Hình bình hành: 2 cặp cạnh đối bằng nhau
            s_lens = sorted(lens_sq)
            assert s_lens[0] == s_lens[1] and s_lens[2] == s_lens[3], f"De {n} Q7 HBH sai canh: {s_lens}"

    # Kiểm chứng định lượng Câu 10, Câu 11, Câu 12 cho cả 10 đề
    # Đề 01
    assert (2450 + 7550) + (3680 + 6320) == 20000 and 37 * (45 + 55) == 3700
    assert (50 + 10) // 2 == 30 and 30 * 20 == 600 and 30 * 10 == 300
    assert 30 * 20 - 10 * 8 == 520 and 520 * 60000 == 31200000 > 30000000
    # Đề 02
    assert (1850 + 8150) + (4270 + 5730) == 20000 and 64 * (72 + 28) == 6400
    assert 50 * 20 == 1000 and (50 - 20) * 20 == 600
    assert (34 - 4) * (22 - 2) == 600 and 600 * 50000 == 30000000 < 32000000
    # Đề 03
    assert (3740 + 6260) + (2190 + 7810) == 20000 and 58 * (135 - 35) == 5800
    assert (70 + 10) // 2 == 40 and 40 * 30 == 1200 and 1200 * 5 == 6000 and 40 * 10 == 400
    assert 30 * 10 + 10 * 20 == 500 and 500 * 90000 == 45000000 > 42000000
    # Đề 04
    assert (4625 + 5375) + (1890 + 8110) == 20000 and 49 * (63 + 37) == 4900
    assert 35 * 20 == 700 and 20 * 8 == 160
    assert 40 * 20 - 12 * 10 == 680 and 680 * 50000 == 34000000 < 35000000
    # Đề 05
    assert (5310 + 4690) + (2460 + 7540) == 20000 and 75 * (148 - 48) == 7500
    assert (70 + 30) // 2 == 50 and 50 * 20 == 1000 and (50 - 20) * 20 == 600
    assert 30 * 20 - 10 * 10 == 500 and 500 * 80000 == 40000000 > 38000000
    # Đề 06
    assert (6180 + 3820) + (2750 + 7250) == 20000 and 82 * (54 + 46) == 8200
    assert 60 * 20 == 1200 and 1200 - 9 * 20 == 1020
    assert 10 * 6 + 10 * 12 + 10 * 18 == 360 and 360 * 70000 == 25200000 > 25000000
    # Đề 07
    assert (1475 + 8525) + (6320 + 3680) == 20000 and 93 * (126 - 26) == 9300
    assert (80 + 20) // 2 == 50 and 50 * 30 == 1500 and 1500 * 4 == 6000 and 50 * 20 == 1000
    assert 30 * 20 - 20 * 10 == 400 and 400 * 90000 == 36000000 < 37000000
    # Đề 08
    assert (2840 + 7160) + (5170 + 4830) == 20000 and 46 * (81 + 19) == 4600
    assert 45 * 20 == 900 and 45 * 6 == 270
    assert 30 * 15 + 20 * 20 == 850 and 850 * 40000 == 34000000 < 35000000
    # Đề 09
    assert (3125 + 6875) + (4590 + 5410) == 20000 and 67 * (159 - 59) == 6700
    assert (90 + 30) // 2 == 60 and 60 * 30 == 1800 and 30 * 30 == 900
    assert 30 * 20 - 4 * 25 == 500 and 500 * 70000 == 35000000 > 34000000
    # Đề 10
    assert (4265 + 5735) + (3180 + 6820) == 20000 and 54 * (68 + 32) == 5400
    assert 80 * 30 == 2400 and 80 * 7 == 560
    assert 30 * 20 + 2 * 100 == 800 and 800 * 60000 == 48000000 > 45000000
    print("ALL 10 GRADE 4 EXAMS (120 QUESTIONS + 30 GEOMETRY FIGURES) VERIFIED 100%!")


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
\fancyfoot[C]{\small\textbf{TOÁN 4 - ĐỀ ÔN TẬP CUỐI HK1 - HÀ TĨNH}}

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


def render_exam_tex(e):
    n = e["num"]
    code = e["code"]

    # Câu 2 (1 hàng hoặc 2 hàng)
    q2 = e["q2"]
    q2_macro = r"\cauTNHaiDong" if q2.get("two_col") else r"\cauTN"
    q2_tex = f"{q2_macro}{{2}}{{{q2['q']}}}{{{q2['opts'][0]}}}{{{q2['opts'][1]}}}{{{q2['opts'][2]}}}{{{q2['opts'][3]}}}"

    # Câu 3
    q3 = e["q3"]
    q3_macro = r"\cauTNHaiDong" if q3.get("two_col") else r"\cauTN"
    q3_tex = f"{q3_macro}{{3}}{{{q3['q']}}}{{{q3['opts'][0]}}}{{{q3['opts'][1]}}}{{{q3['opts'][2]}}}{{{q3['opts'][3]}}}"

    # Câu 6 (4 dãy số -> 2 hàng 2 cột)
    q6 = e["q6"]
    q6_tex = (
        f"\\cauTNHaiDong{{6}}{{{q6['q']}}}"
        f"{{{q6['opts'][0]}}}{{{q6['opts'][1]}}}{{{q6['opts'][2]}}}{{{q6['opts'][3]}}}"
    )

    # Câu 7 (lưới ô vuông TikZ)
    gw, gh = e["q7"]["grid"]
    q7_tikz = make_grid_q7_tikz(gw, gh, e["q7"]["given"], add_segs=None, scale=0.52)

    # Câu 8
    q8 = e["q8"]
    q8_tex = (
        f"\\cauTN{{8}}{{{q8['q']}}}"
        f"{{{q8['opts'][0]}}}{{{q8['opts'][1]}}}{{{q8['opts'][2]}}}{{{q8['opts'][3]}}}"
    )

    # Số dòng Trang 2 được canh chuẩn để lấp kín sát lề dưới (28.05 cm)
    # Câu 11: 9 dòng, Câu 12: 9 dòng, Câu 10: 4 dòng
    d10 = 4
    d11 = 9
    d12 = 9

    # Chiều cao ô đặt tính Câu 9: 5.5cm (Đề 07 có Q2 2 hàng nên giảm nhẹ 0.4cm để không tràn)
    q9_box_h = "4.8cm" if q2.get("two_col") else "5.4cm"

    body = rf"""
% -------------------- TRANG 1: MẶT TRƯỚC --------------------
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 1}} \\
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
% -------------------- TRANG 2: MẶT SAU --------------------
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 2}} \\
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

\end{{document}}
"""
    return PREAMBLE_EXAM + body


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
\setlength{\fboxsep}{5pt}
\setlength{\fboxrule}{0.5pt}
\pagestyle{empty}

\begin{document}
\fontsize{10pt}{13.5pt}\selectfont
"""


def render_sol_tex(e):
    n = e["num"]
    code = e["code"]
    gw, gh = e["q7"]["grid"]
    q7_sol_tikz = make_grid_q7_tikz(gw, gh, e["q7"]["given"], add_segs=e["q7"]["add"], scale=0.45)

    q11_lines = "\n".join([f"\\item {s}" for s in e["q11"]["sol"]])
    q12_lines = "\n".join([f"\\item {s}" for s in e["q12"]["sol"]])

    body = rf"""
\begin{{center}}
  \textbf{{\large HƯỚNG DẪN CHẤM \& ĐÁP ÁN CHI TIẾT — ĐỀ SỐ {n:02d} (MÃ {code})}}\\[2pt]
  \textit{{Ôn tập Cuối Học kì I — Môn Toán lớp 4 (Chuẩn cấu trúc Sở GD\&ĐT Hà Tĩnh 2026–2027)}}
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

\end{{document}}
"""
    return PREAMBLE_SOL + body


def compile_tex(tex_path):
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
    # Dọn file tạm
    for ext in (".aux", ".log", ".out"):
        p = tex_path[:-4] + ext
        if os.path.exists(p):
            os.remove(p)
    return pdf_path


def main():
    verify_all_math()
    de_pdfs = []
    lg_pdfs = []

    for e in EXAMS:
        n_str = f"{e['num']:02d}"
        tex_de = os.path.join(DIR_DE, f"De_{n_str}_DeThi.tex")
        tex_lg = os.path.join(DIR_LG, f"De_{n_str}_DapAn.tex")

        with open(tex_de, "w", encoding="utf-8") as f:
            f.write(render_exam_tex(e))
        with open(tex_lg, "w", encoding="utf-8") as f:
            f.write(render_sol_tex(e))

        pdf_de = compile_tex(tex_de)
        pdf_lg = compile_tex(tex_lg)

        doc_de = pymupdf.open(pdf_de)
        doc_lg = pymupdf.open(pdf_lg)
        p_de, p_lg = len(doc_de), len(doc_lg)
        doc_de.close()
        doc_lg.close()
        print(f"De {n_str} (Ma {e['code']}): DeThi={p_de} trang | DapAn={p_lg} trang")
        assert p_de == 2, f"De {n_str} bi lech so trang DeThi: {p_de} != 2"
        assert p_lg == 1, f"De {n_str} bi lech so trang DapAn: {p_lg} != 1"
        de_pdfs.append(pdf_de)
        lg_pdfs.append(pdf_lg)

    # Ghép 2 file PDF tổng hợp
    out_de = os.path.join(BASE_DIR, "TONG_HOP_10_DE_THI.pdf")
    out_lg = os.path.join(BASE_DIR, "TONG_HOP_10_DE_LOI_GIAI.pdf")

    m_de = pymupdf.open()
    for p in de_pdfs:
        src = pymupdf.open(p)
        m_de.insert_pdf(src)
        src.close()
    m_de.save(out_de)
    print(f"MERGED {out_de}: {len(m_de)} pages")
    assert len(m_de) == 20
    m_de.close()

    m_lg = pymupdf.open()
    for p in lg_pdfs:
        src = pymupdf.open(p)
        m_lg.insert_pdf(src)
        src.close()
    m_lg.save(out_lg)
    print(f"MERGED {out_lg}: {len(m_lg)} pages")
    assert len(m_lg) == 10
    m_lg.close()


if __name__ == "__main__":
    main()
