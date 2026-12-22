# -*- coding: utf-8 -*-
"""
Generator tạo bộ Vở Sơ Đồ Tư Duy Hình Học Ôn Tập Cuối HK1 Toán 9 (GDPT 2018)
Tách từ 10 đề mẫu DE_MAU_T12 -> 10 file lẻ (2 trang/bài) + 1 file tổng hợp (20 trang).
"""
import math
import subprocess
from pathlib import Path

OUT_DIR = Path(r"d:\4. GitHub\SOAN_VA_CHAM_THI\soan_de\LOP9\DE_MAU_T12\VO_SO_DO_TU_DUY")
OUT_DIR.mkdir(parents=True, exist_ok=True)


# =============================================================================
# CÁC HÀM HÌNH HỌC GIẢI TÍCH TÍNH TỌA ĐỘ CHUẨN XÁC 100%
# =============================================================================
def fmt(pt):
    return f"({pt[0]:.3f},{pt[1]:.3f})"


def mid(p, q):
    return ((p[0] + q[0]) / 2.0, (p[1] + q[1]) / 2.0)


def foot(p, a, b):
    """Hình chiếu vuông góc của P lên đường thẳng AB."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def reflect(p, a, b):
    """Đối xứng của P qua đường thẳng AB."""
    f = foot(p, a, b)
    return (2 * f[0] - p[0], 2 * f[1] - p[1])


def intersect(p1, p2, p3, p4):
    """Giao điểm hai đường thẳng P1P2 và P3P4."""
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
    py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
    return (px, py)


def tangents_from_point(m, o, r):
    """Hai tiếp điểm từ điểm M ngoài đường tròn (O; r). Trả về (T_trên/trái, T_dưới/phải)."""
    dx, dy = m[0] - o[0], m[1] - o[1]
    d = math.hypot(dx, dy)
    base = math.atan2(dy, dx)
    ang = math.acos(r / d)
    t1 = (o[0] + r * math.cos(base + ang), o[1] + r * math.sin(base + ang))
    t2 = (o[0] + r * math.cos(base - ang), o[1] + r * math.sin(base - ang))
    return t1, t2


# =============================================================================
# PREAMBLE LATEX CHUẨN (GIỐNG MẪU Vo_So_Do_Tu_Duy_Bai_Hinh_01.tex)
# =============================================================================
PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{geometry}
\geometry{a4paper, top=0.95cm, bottom=0.95cm, left=1.05cm, right=1.05cm}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{calc, positioning, arrows.meta, angles, quotes, decorations.markings}
\usepackage{tabularx}
\usepackage{tcolorbox}
\tcbuselibrary{skins}

\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}

% Bảng màu phong cách sách bài tập tinh tế
\definecolor{bookred}{RGB}{198, 56, 56}
\definecolor{booknavy}{RGB}{32, 58, 92}
\definecolor{boxborder}{RGB}{115, 125, 138}
\definecolor{auxblue}{RGB}{24, 96, 168}
\definecolor{rulegray}{RGB}{185, 192, 200}
\definecolor{softbg}{RGB}{247, 249, 252}
\definecolor{amber}{RGB}{235, 165, 35}
\definecolor{okgreen}{RGB}{26, 122, 76}

% Icon quyển vở & cây bút giống sách bài tập
\newcommand{\notebookicon}{%
  \begin{tikzpicture}[scale=0.36, baseline=-0.5ex]
    \fill[brown!55!black, rounded corners=1.2pt] (0,0) rectangle (1.35,1.45);
    \fill[orange!20!white] (0.18,0.12) rectangle (1.22,1.33);
    \foreach \y in {0.35, 0.6, 0.85, 1.1} {
      \draw[brown!60!black, line width=0.4pt] (0.3, \y) -- (1.1, \y);
    }
    \foreach \y in {0.25, 0.55, 0.85, 1.15} {
      \fill[brown!30!black] (0.04, \y) circle (0.07);
    }
    \begin{scope}[shift={(1.05,0.65)}, rotate=-35]
      \fill[amber!80!orange, draw=brown!60!black, line width=0.4pt] (-0.12,0) rectangle (0.12,1.1);
      \fill[orange!25!white, draw=brown!60!black, line width=0.4pt] (-0.12,0) -- (0,-0.32) -- (0.12,0) -- cycle;
      \fill[black] (-0.04,-0.22) -- (0,-0.32) -- (0.04,-0.22) -- cycle;
      \fill[bookred!80] (-0.12,1.1) rectangle (0.12,1.28);
    \end{scope}
  \end{tikzpicture}%
}

% Dòng kẻ ngang chia 2 cột có vạch phân cách mảnh ở giữa
\newcommand{\dongkevoHaiCot}[1]{%
  \par\vspace{1.2mm}%
  \noindent\begin{tikzpicture}
    \foreach \i in {1,...,#1} {
      \draw[rulegray, line width=0.55pt] (0, -\i*0.62cm) -- (0.484\linewidth, -\i*0.62cm);
      \draw[rulegray, line width=0.55pt] (0.516\linewidth, -\i*0.62cm) -- (\linewidth, -\i*0.62cm);
    }
    \draw[rulegray!90, line width=0.6pt] (0.5\linewidth, -0.40cm) -- (0.5\linewidth, -#1*0.62cm - 0.05cm);
  \end{tikzpicture}\par%
}

% Style chung cho các ô sơ đồ phân tích đi lên
\tikzset{
  fbox/.style={
    rectangle,
    draw=boxborder,
    line width=0.62pt,
    fill=white,
    rounded corners=1.2pt,
    inner xsep=4.8pt,
    inner ysep=3.2pt,
    align=center,
    font=\footnotesize
  },
  fgoal/.style={
    fbox,
    draw=booknavy,
    line width=0.92pt,
    fill=softbg,
    font=\footnotesize\bfseries
  },
  faux/.style={
    fbox,
    draw=auxblue,
    dashed,
    line width=0.72pt,
    fill=blue!4,
    font=\footnotesize
  },
  farr/.style={
    -{Stealth[length=2.1mm, width=1.45mm]},
    draw=bookred,
    line width=0.72pt
  }
}

% Header đầu trang
\newcommand{\pageheader}[1]{%
  \noindent\begin{tikzpicture}
    \node[anchor=west, inner sep=0pt, font=\footnotesize\bfseries\color{bookred!85!black}] at (0,0) {#1};
    \node[anchor=east, inner sep=0pt, font=\bfseries\color{bookred}] at (\linewidth,0) {\Large\textbf{+}};
    \draw[bookred!60, line width=0.7pt] (0,-0.24) -- (\linewidth,-0.24);
  \end{tikzpicture}%
}

% Số trang góc phải kiểu sách
\newcommand{\pagefooter}[1]{%
  \vfill
  \noindent\hfill
  \begin{tikzpicture}[baseline=-0.5ex]
    \node[fill=gray!18, text=booknavy, font=\small\bfseries, inner xsep=6pt, inner ysep=3pt, rounded corners=1pt] {#1};
  \end{tikzpicture}
}

\begin{document}
"""


def build_problem_pages(prob, p1_num, p2_num):
    """Sinh mã LaTeX 2 trang cho 1 bài toán."""
    pid = f"{prob['id']:02d}"
    return f"""
% =============================================================================
% BÀI HÌNH {pid} - TRANG 1
% =============================================================================
\\pageheader{{ÔN TẬP CUỐI HK1 TOÁN 9 \\;\\textbullet\\; PHƯƠNG PHÁP SƠ ĐỒ PHÂN TÍCH ĐI LÊN}}

\\vspace{{2.0mm}}

\\begin{{tcolorbox}}[
  colback=softbg,
  colframe=booknavy!55,
  boxrule=0.65pt,
  arc=2pt,
  left=7pt, right=7pt, top=5pt, bottom=5pt
]
\\small
\\textbf{{\\color{{booknavy}}BÀI HÌNH {pid} (Đề {pid}).}} {prob['de_bai']}\\\\
\\textbf{{a)}} {prob['de_a']}\\\\
\\textbf{{b)}} {prob['de_b']}
\\end{{tcolorbox}}

\\vspace{{2.5mm}}

{prob['page1_body']}

\\vspace{{2.5mm}}
\\noindent\\notebookicon\\hspace{{1.8mm}}{{\\footnotesize\\color{{gray!85!black}}\\textit{{Trình bày lời giải xuôi ý a) và b1) (đọc sơ đồ từ dưới lên trên — chia 2 cột):}}}}
\\dongkevoHaiCot{{{prob['lines_p1']}}}

\\pagefooter{{{p1_num}}}

\\newpage

% =============================================================================
% BÀI HÌNH {pid} - TRANG 2
% =============================================================================
\\pageheader{{ÔN TẬP CUỐI HK1 TOÁN 9 \\;\\textbullet\\; BÀI HÌNH {pid} (TIẾP THEO)}}

\\vspace{{2.8mm}}

\\noindent\\textbf{{\\color{{booknavy}}b2) {prob['title_b2']}}}

\\vspace{{2.8mm}}

{prob['page2_body']}

\\vspace{{3.0mm}}
\\noindent\\notebookicon\\hspace{{1.8mm}}{{\\footnotesize\\color{{gray!85!black}}\\textit{{Trình bày lời giải xuôi ý b2) (đi ngược từ đáy sơ đồ lên đỉnh — chia 2 cột):}}}}
\\dongkevoHaiCot{{{prob['lines_p2']}}}

\\pagefooter{{{p2_num}}}
"""


# =============================================================================
# TÍNH TỌA ĐỘ CHÍNH XÁC & ĐỊNH NGHĨA NỘI DUNG 10 BÀI HÌNH
# =============================================================================
def get_all_problems():
    problems = []

    # -------------------------------------------------------------------------
    # BÀI 01: (O; R), tiếp tuyến MA, MB, đường kính AC, MC cắt (O) tại D
    # -------------------------------------------------------------------------
    O1 = (0.0, 0.0)
    R1 = 1.18
    M1 = (-2.45, 0.0)
    A1, B1 = tangents_from_point(M1, O1, R1)
    if A1[1] < B1[1]:
        A1, B1 = B1, A1
    H1 = foot(A1, O1, M1)
    C1 = (-A1[0], -A1[1])
    I1 = mid(M1, O1)
    # D là giao điểm thứ hai của MC và (O) -> hình chiếu A1 lên MC!
    D1 = foot(A1, M1, C1)

    p1_fig1 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (O) at {fmt(O1)};
  \coordinate (M) at {fmt(M1)};
  \coordinate (A) at {fmt(A1)};
  \coordinate (B) at {fmt(B1)};
  \coordinate (H) at {fmt(H1)};
  \coordinate (C) at {fmt(C1)};
  \coordinate (D) at {fmt(D1)};
  \coordinate (I) at {fmt(I1)};

  \draw[black!85, line width=0.7pt] (O) circle ({R1:.3f});
  \draw[auxblue!55, dashed, line width=0.6pt] (I) circle ({abs(M1[0])/2:.3f});
  \draw[black, line width=0.65pt] (M) -- (A) -- (C) -- (M);
  \draw[black, line width=0.65pt] (M) -- (B) -- (O) -- (M);
  \draw[black!80, line width=0.6pt] (A) -- (B);
  \draw[auxblue, line width=0.8pt] (A) -- (D);

  \pic[draw=black!75, angle radius=1.9mm, line width=0.55pt] {{right angle=M--A--O}};
  \pic[draw=black!75, angle radius=1.9mm, line width=0.55pt] {{right angle=M--B--O}};
  \pic[draw=auxblue, angle radius=1.8mm, line width=0.55pt] {{right angle=A--D--M}};
  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=A--H--M}};

  \foreach \p/\pos in {{O/above right, M/left, A/above, B/below, C/below right, D/below left, H/below left}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
  \fill[auxblue] (I) circle (1.15pt);
  \node[above left=1.2pt, text=auxblue] at (I) {{$I$}};
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $I$ là trung điểm $MO$; nối $AD \perp MC$.}}}}"""

    p1_fig2 = rf"""\begin{{tikzpicture}}[scale=1.22, font=\footnotesize]
  \coordinate (O) at {fmt(O1)};
  \coordinate (M) at {fmt(M1)};
  \coordinate (A) at {fmt(A1)};
  \coordinate (B) at {fmt(B1)};
  \coordinate (H) at {fmt(H1)};
  \coordinate (C) at {fmt(C1)};
  \coordinate (D) at {fmt(D1)};

  \draw[black!85, line width=0.7pt] (O) circle ({R1:.3f});
  \draw[black!65, line width=0.55pt] (M) -- (A) -- (C) -- (M);
  \draw[black!65, line width=0.55pt] (M) -- (B);
  \draw[black!80, line width=0.65pt] (A) -- (B);
  \draw[bookred, line width=1.0pt] (B) -- (C);
  \draw[bookred, line width=1.0pt] (O) -- (M);
  \draw[auxblue, dashed, line width=0.75pt] (O) -- (B);

  \pic[draw=bookred, angle radius=2.0mm, line width=0.6pt] {{right angle=A--B--C}};
  \pic[draw=bookred, angle radius=2.0mm, line width=0.6pt] {{right angle=A--H--M}};

  \foreach \p/\pos in {{O/above right, M/left, A/above, B/below, C/below right, D/below, H/above left}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: Chứng minh $BC$ và $OM$ cùng vuông góc $AB$.}}}}"""

    problems.append({
        "id": 1,
        "de_bai": r"Cho đường tròn $(O; R)$ và điểm $M$ nằm ngoài đường tròn. Từ $M$ kẻ hai tiếp tuyến $MA, MB$ với $(O)$ ($A, B$ là các tiếp điểm). Gọi $H$ là giao điểm của $OM$ và $AB$.",
        "de_a": r"Chứng minh rằng bốn điểm $M, A, O, B$ cùng nằm trên một đường tròn.",
        "de_b": r"Kẻ đường kính $AC$ của $(O)$, $MC$ cắt $(O)$ tại điểm thứ hai là $D$. \textbf{1)} Chứng minh $MD \cdot MC = MH \cdot MO$. \hspace{3mm}\textbf{2)} Chứng minh $BC \parallel OM$.",
        "title_b2": r"Chứng minh $BC \parallel OM$.",
        "lines_p1": 17,
        "lines_p2": 30,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) Bốn điểm $M, A, O, B$ cùng nằm trên một đường tròn.}}
\vspace{{1.5mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=4.0mm and 3.0mm]
  \node[fgoal] (a0) {{$M, A, O, B$ cùng thuộc $(I; \frac{{MO}}{{2}})$}};
  \node[fbox, below=of a0] (a1) {{$IM = IO = IA = IB = \frac{{MO}}{{2}}$}};
  \node[fbox, below=4.2mm of a1, xshift=16mm] (a2r) {{$\triangle MAO, \triangle MBO$ vuông tại $A, B$\\[-1pt]{{\scriptsize ($MA, MB$ là tiếp tuyến của $(O)$)}}}};
  \node[faux, left=3.5mm of a2r] (a2l) {{Gọi $I$ là\\[-1pt]trung điểm $MO$}};
  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2l.north) -- ($(a1.south)+(-1.1,0)$);
  \draw[farr] (a2r.north) -- ($(a1.south)+(0.8,0)$);
\end{{tikzpicture}}
\end{{center}}

\vspace{{2.0mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $MD \cdot MC = MH \cdot MO$.}}
\vspace{{1.5mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=4.0mm and 2.5mm]
  \node[fgoal] (b0) {{$MD \cdot MC = MH \cdot MO$ \; (cùng bằng $MA^2$)}};
  \node[fbox, below=4.4mm of b0, xshift=-27mm] (b1l) {{$MD \cdot MC = MA^2$}};
  \node[fbox, below=4.4mm of b0, xshift=27mm] (b1r) {{$MH \cdot MO = MA^2$}};

  \node[fbox, below=4.2mm of b1l] (b2l) {{$\triangle MAD \backsim \triangle MCA$ (g-g)}};
  \node[fbox, below=4.2mm of b1r] (b2r) {{$\triangle MHA \backsim \triangle MAO$ (g-g)}};

  \node[fbox, below=4.4mm of b2l] (b3l) {{$\widehat{{M}}$ chung; $\widehat{{MDA}} = \widehat{{MAC}} = 90^\circ$\\[-1pt]{{\scriptsize ($DO = OA = OC = \frac{{AC}}{{2}} \Rightarrow AD \perp MC$)}}}};
  \node[fbox, below=4.4mm of b2r] (b3r) {{$\widehat{{M}}$ chung; $\widehat{{MHA}} = \widehat{{MAO}} = 90^\circ$\\[-1pt]{{\scriptsize ($MA=MB, OA=OB \Rightarrow OM \perp AB$)}}}};

  \draw[farr] (b1l.north) -- ($(b0.south)+(-1.2,0)$);
  \draw[farr] (b1r.north) -- ($(b0.south)+(1.2,0)$);
  \draw[farr] (b2l.north) -- (b1l.south);
  \draw[farr] (b2r.north) -- (b1r.south);
  \draw[farr] (b3l.north) -- (b2l.south);
  \draw[farr] (b3r.north) -- (b2r.south);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p1_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.60\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=5.2mm and 3.5mm]
  \node[fgoal] (c0) {{$BC \parallel OM$}};
  \node[fbox, below=5.6mm of c0, xshift=-24mm] (c1l) {{$BC \perp AB$}};
  \node[fbox, below=5.6mm of c0, xshift=24mm] (c1r) {{$OM \perp AB$}};

  \node[fbox, below=5.2mm of c1l] (c2l) {{$\triangle ABC$ vuông tại $B$}};
  \node[fbox, below=5.2mm of c1r] (c2r) {{$OM$ là trung trực của $AB$}};

  \node[fbox, below=5.2mm of c2l] (c3l) {{Trung tuyến $BO = OA = OC = \frac{{AC}}{{2}}$\\[-1pt]{{\scriptsize ($AC$ là đường kính, $B \in (O)$)}}}};
  \node[fbox, below=5.2mm of c2r] (c3r) {{$MA = MB$ (2 tiếp tuyến)\\[-1pt]$OA = OB = R$}};

  \draw[farr] (c1l.north) -- ($(c0.south)+(-0.6,0)$);
  \draw[farr] (c1r.north) -- ($(c0.south)+(0.6,0)$);
  \draw[farr] (c2l.north) -- (c1l.south);
  \draw[farr] (c2r.north) -- (c1r.south);
  \draw[farr] (c3l.north) -- (c2l.south);
  \draw[farr] (c3r.north) -- (c2r.south);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.38\linewidth}}
\centering
{p1_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 02: Đường tròn (O) đường kính AB, C thuộc (O), tiếp tuyến tại A cắt BC tại D, E trung điểm AD
    # -------------------------------------------------------------------------
    O2 = (0.0, 0.0)
    R2 = 1.25
    A2 = (-R2, 0.0)
    B2 = (R2, 0.0)
    angC2 = math.radians(118)
    C2 = (R2 * math.cos(angC2), R2 * math.sin(angC2))
    D2 = intersect(B2, C2, A2, (A2[0], 3.0))
    E2 = mid(A2, D2)

    p2_fig1 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (O) at {fmt(O2)};
  \coordinate (A) at {fmt(A2)};
  \coordinate (B) at {fmt(B2)};
  \coordinate (C) at {fmt(C2)};
  \coordinate (D) at {fmt(D2)};
  \coordinate (E) at {fmt(E2)};

  \draw[black!85, line width=0.7pt] (O) circle ({R2:.3f});
  \draw[black, line width=0.65pt] (A) -- (B) -- (D) -- (A);
  \draw[black!80, line width=0.6pt] (A) -- (C);
  \draw[auxblue, dashed, line width=0.7pt] (O) -- (C);
  \draw[bookred, line width=0.85pt] (E) -- (C);
  \draw[auxblue, line width=0.7pt] (O) -- (E);

  \pic[draw=black!75, angle radius=1.9mm, line width=0.55pt] {{right angle=D--A--B}};
  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=A--C--D}};
  \pic[draw=bookred, angle radius=1.8mm, line width=0.55pt] {{right angle=E--C--O}};

  \foreach \p/\pos in {{O/below, A/below left, B/right, C/above right, D/above left, E/left}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $\triangle ACD$ vuông tại $C$ có trung tuyến $CE$.}}}}"""

    p2_fig2 = rf"""\begin{{tikzpicture}}[scale=1.22, font=\footnotesize]
  \coordinate (O) at {fmt(O2)};
  \coordinate (A) at {fmt(A2)};
  \coordinate (B) at {fmt(B2)};
  \coordinate (C) at {fmt(C2)};
  \coordinate (D) at {fmt(D2)};
  \coordinate (E) at {fmt(E2)};
  \coordinate (K) at {fmt(mid(A2, C2))};

  \draw[black!85, line width=0.7pt] (O) circle ({R2:.3f});
  \draw[black!65, line width=0.55pt] (A) -- (B) -- (D) -- (A);
  \draw[black!65, line width=0.55pt] (O) -- (C) -- (E);
  \draw[bookred, line width=0.95pt] (O) -- (E);
  \draw[auxblue, line width=0.95pt] (A) -- (C);

  \pic[draw=bookred, angle radius=1.9mm, line width=0.6pt] {{right angle=E--K--C}};
  \draw[okgreen, line width=0.75pt] ($(E)!0.5!(A)+(-0.07,0)$) -- ($(E)!0.5!(A)+(0.07,0)$);
  \draw[okgreen, line width=0.75pt] ($(E)!0.5!(C)+(-0.04,0.06)$) -- ($(E)!0.5!(C)+(0.04,-0.06)$);

  \foreach \p/\pos in {{O/below, A/below left, B/right, C/above right, D/above left, E/left}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: Chứng minh $OE$ là đường trung trực của $AC$.}}}}"""

    problems.append({
        "id": 2,
        "de_bai": r"Cho đường tròn $(O)$ đường kính $AB$. Lấy điểm $C$ thuộc $(O)$ ($C$ khác $A$ và $B$). Tiếp tuyến của $(O)$ tại $A$ cắt đường thẳng $BC$ tại $D$.",
        "de_a": r"Chứng minh rằng: Tam giác $ABC$ vuông tại $C$ và $AD^2 = DC \cdot DB$.",
        "de_b": r"Gọi $E$ là trung điểm của $AD$. \textbf{1)} Chứng minh $EC$ là tiếp tuyến của đường tròn $(O)$. \hspace{3mm}\textbf{2)} Chứng minh $OE \perp AC$.",
        "title_b2": r"Chứng minh $OE \perp AC$.",
        "lines_p1": 16,
        "lines_p2": 30,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) $\triangle ABC$ vuông tại $C$ và $AD^2 = DC \cdot DB$.}}
\vspace{{1.5mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 3.0mm]
  \node[fgoal] (a0) {{$AD^2 = DC \cdot DB$}};
  \node[fbox, below=of a0] (a1) {{$\triangle DAC \backsim \triangle DBA$ (g-g)}};
  \node[fbox, below=4.2mm of a1, xshift=-24mm] (a2l) {{$\widehat{{D}}$ chung; $\widehat{{DAB}} = 90^\circ$\\[-1pt]{{\scriptsize ($AD$ là tiếp tuyến tại $A$)}}}};
  \node[fgoal, below=4.2mm of a1, xshift=24mm] (a2r) {{$\triangle ABC$ vuông tại $C$\\[-1pt]{{\scriptsize ($\Rightarrow \widehat{{DCA}} = 90^\circ$)}}}};
  \node[fbox, below=3.8mm of a2r] (a3r) {{Trung tuyến $CO = OA = OB = \frac{{AB}}{{2}}$}};

  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2l.north) -- ($(a1.south)+(-0.9,0)$);
  \draw[farr] (a2r.north) -- ($(a1.south)+(0.9,0)$);
  \draw[farr] (a3r.north) -- (a2r.south);
\end{{tikzpicture}}
\end{{center}}

\vspace{{2.0mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $EC$ là tiếp tuyến của $(O)$.}}
\vspace{{1.5mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 2.5mm]
  \node[fgoal] (b0) {{$EC$ là tiếp tuyến của $(O)$ \; ($EC \perp OC$ tại $C \in (O)$)}};
  \node[fbox, below=of b0] (b1) {{$\widehat{{ECO}} = \widehat{{EAO}} = 90^\circ$}};
  \node[fbox, below=of b1] (b2) {{$\triangle ECO = \triangle EAO$ (c-c-c)}};
  \node[fbox, below=4.2mm of b2, xshift=-28mm] (b3l) {{$OC = OA = R$;\\[-1pt]$OE$ chung}};
  \node[fbox, below=4.2mm of b2, xshift=18mm] (b3r) {{$EC = EA = \frac{{AD}}{{2}}$\\[-1pt]{{\scriptsize ($\triangle ACD$ vuông tại $C$, trung tuyến $CE$)}}}};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2.north) -- (b1.south);
  \draw[farr] (b3l.north) -- ($(b2.south)+(-1.0,0)$);
  \draw[farr] (b3r.north) -- ($(b2.south)+(0.8,0)$);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p2_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.59\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=5.4mm and 4.0mm]
  \node[fgoal] (c0) {{$OE \perp AC$}};
  \node[fbox, below=of c0] (c1) {{$OE$ là đường trung trực của đoạn thẳng $AC$}};
  \node[fbox, below=5.8mm of c1, xshift=-24mm] (c2l) {{$OA = OC = R$\\[-1pt]{{\scriptsize ($O$ thuộc trung trực $AC$)}}}};
  \node[fbox, below=5.8mm of c1, xshift=24mm] (c2r) {{$EA = EC$\\[-1pt]{{\scriptsize ($E$ thuộc trung trực $AC$)}}}};
  \node[fbox, below=5.2mm of c2r] (c3r) {{Đã chứng minh ở ý b1)\\[-1pt]{{\scriptsize (hoặc 2 tiếp tuyến $EA, EC$ cắt nhau)}}}};

  \draw[farr] (c1.north) -- (c0.south);
  \draw[farr] (c2l.north) -- ($(c1.south)+(-1.1,0)$);
  \draw[farr] (c2r.north) -- ($(c1.south)+(1.1,0)$);
  \draw[farr] (c3r.north) -- (c2r.south);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.39\linewidth}}
\centering
{p2_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 03: Nửa (O) đường kính AB=2R, tiếp tuyến Ax, By, tiếp tuyến tại C cắt tại D, E
    # -------------------------------------------------------------------------
    O3 = (0.0, 0.0)
    R3 = 1.35
    A3 = (-R3, 0.0)
    B3 = (R3, 0.0)
    angC3 = math.radians(115)
    C3 = (R3 * math.cos(angC3), R3 * math.sin(angC3))
    # Tiếp tuyến tại C: (x - Cx)*Cx + (y - Cy)*Cy = 0 => x*Cx + y*Cy = R^2
    D3 = (-R3, (R3 * R3 - (-R3) * C3[0]) / C3[1])
    E3 = (R3, (R3 * R3 - R3 * C3[0]) / C3[1])

    p3_fig1 = rf"""\begin{{tikzpicture}}[scale=1.12, font=\footnotesize]
  \coordinate (O) at {fmt(O3)};
  \coordinate (A) at {fmt(A3)};
  \coordinate (B) at {fmt(B3)};
  \coordinate (C) at {fmt(C3)};
  \coordinate (D) at {fmt(D3)};
  \coordinate (E) at {fmt(E3)};

  \draw[black!85, line width=0.7pt] (B) arc (0:180:{R3:.3f});
  \draw[black, line width=0.65pt] (A) -- (B);
  \draw[black, line width=0.65pt] (A) -- ($(D)+(0,0.45)$) node[left] {{$x$}};
  \draw[black, line width=0.65pt] (B) -- ($(E)+(0,0.35)$) node[right] {{$y$}};
  \draw[bookred, line width=0.85pt] (D) -- (E);
  \draw[auxblue, line width=0.75pt] (D) -- (O) -- (E);
  \draw[black!80, line width=0.65pt] (O) -- (C);

  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=D--A--B}};
  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=A--B--E}};
  \pic[draw=bookred, angle radius=1.8mm, line width=0.55pt] {{right angle=O--C--E}};
  \pic[draw=auxblue, angle radius=2.1mm, line width=0.6pt] {{right angle=D--O--E}};

  \foreach \p/\pos in {{O/below, A/below, B/below, C/above, D/left, E/right}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $OD, OE$ là hai tia phân giác kề bù $\Rightarrow \widehat{{DOE}} = 90^\circ$.}}}}"""

    p3_fig2 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (O) at {fmt(O3)};
  \coordinate (A) at {fmt(A3)};
  \coordinate (B) at {fmt(B3)};
  \coordinate (C) at {fmt(C3)};
  \coordinate (D) at {fmt(D3)};
  \coordinate (E) at {fmt(E3)};
  \coordinate (K) at {fmt(mid(A3, C3))};

  \draw[black!85, line width=0.7pt] (B) arc (0:180:{R3:.3f});
  \draw[black!65, line width=0.55pt] (A) -- (B);
  \draw[black!65, line width=0.55pt] (A) -- ($(D)+(0,0.35)$) node[left] {{$x$}};
  \draw[black!65, line width=0.55pt] (B) -- ($(E)+(0,0.3)$) node[right] {{$y$}};
  \draw[black!65, line width=0.55pt] (D) -- (E);
  \draw[black!65, line width=0.55pt] (O) -- (C);

  \draw[auxblue, line width=0.9pt] (O) -- (D);
  \draw[bookred, line width=1.0pt] (A) -- (C);
  \draw[bookred, line width=1.0pt] (O) -- (E);

  \pic[draw=bookred, angle radius=1.9mm, line width=0.6pt] {{right angle=D--K--C}};
  \pic[draw=bookred, angle radius=2.1mm, line width=0.6pt] {{right angle=D--O--E}};

  \foreach \p/\pos in {{O/below, A/below, B/below, C/above, D/left, E/right}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $AC$ và $OE$ cùng vuông góc với đường thẳng $OD$.}}}}"""

    problems.append({
        "id": 3,
        "de_bai": r"Cho nửa đường tròn tâm $O$ đường kính $AB = 2R$. Vẽ các tiếp tuyến $Ax, By$ của nửa đường tròn ($Ax, By$ cùng thuộc nửa mặt phẳng bờ $AB$ chứa nửa đường tròn). Lấy điểm $C$ thuộc nửa đường tròn ($C$ khác $A, B$); tiếp tuyến tại $C$ cắt $Ax, By$ lần lượt tại $D$ và $E$.",
        "de_a": r"Chứng minh rằng $DE = AD + BE$.",
        "de_b": r"\textbf{1)} Chứng minh $AD \cdot BE = R^2$. \hspace{6mm}\textbf{2)} Chứng minh $AC \parallel OE$.",
        "title_b2": r"Chứng minh $AC \parallel OE$.",
        "lines_p1": 16,
        "lines_p2": 30,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) Chứng minh $DE = AD + BE$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 3.0mm]
  \node[fgoal] (a0) {{$DE = AD + BE$}};
  \node[fbox, below=3.8mm of a0, xshift=-24mm] (a1l) {{$DE = DC + CE$\\[-1pt]{{\scriptsize ($C$ nằm giữa $D$ và $E$)}}}};
  \node[fbox, below=3.8mm of a0, xshift=23mm] (a1r) {{$DA = DC$ và $EB = EC$\\[-1pt]{{\scriptsize (2 tiếp tuyến cắt nhau)}}}};
  \draw[farr] (a1l.north) -- ($(a0.south)+(-0.8,0)$);
  \draw[farr] (a1r.north) -- ($(a0.south)+(0.8,0)$);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $AD \cdot BE = R^2$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 2.5mm]
  \node[fgoal] (b0) {{$AD \cdot BE = R^2$}};
  \node[fbox, below=of b0] (b1) {{$DC \cdot CE = OC^2$ \; (do $AD=DC, BE=CE, OC=R$)}};
  \node[fbox, below=of b1] (b2) {{$\triangle DCO \backsim \triangle OCE$ (g-g)}};
  \node[fbox, below=4.2mm of b2, xshift=-27mm] (b3l) {{$\widehat{{DCO}} = \widehat{{OCE}} = 90^\circ$\\[-1pt]{{\scriptsize ($OC \perp DE$ tại $C$)}}}};
  \node[fbox, below=4.2mm of b2, xshift=23mm] (b3r) {{$\widehat{{CDO}} = \widehat{{COE}}$\\[-1pt]{{\scriptsize (cùng phụ $\widehat{{DOC}}$ do $\widehat{{DOE}} = 90^\circ$)}}}};
  \node[fbox, below=3.8mm of b3r] (b4r) {{$OD, OE$ là phân giác 2 góc kề bù $\widehat{{AOC}}, \widehat{{COB}}$}};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2.north) -- (b1.south);
  \draw[farr] (b3l.north) -- ($(b2.south)+(-0.9,0)$);
  \draw[farr] (b3r.north) -- ($(b2.south)+(0.9,0)$);
  \draw[farr] (b4r.north) -- (b3r.south);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p3_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.60\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=5.2mm and 3.5mm]
  \node[fgoal] (c0) {{$AC \parallel OE$}};
  \node[fbox, below=5.6mm of c0, xshift=-25mm] (c1l) {{$OD \perp AC$}};
  \node[fbox, below=5.6mm of c0, xshift=25mm] (c1r) {{$OE \perp OD$}};

  \node[fbox, below=5.2mm of c1l] (c2l) {{$OD$ là trung trực của $AC$}};
  \node[fbox, below=5.2mm of c1r] (c2r) {{$\widehat{{DOE}} = 90^\circ$\\[-1pt]{{\scriptsize (đã chứng minh ở ý b1)}}}};

  \node[fbox, below=5.2mm of c2l] (c3l) {{$DA = DC$ (2 tiếp tuyến)\\[-1pt]$OA = OC = R$}};

  \draw[farr] (c1l.north) -- ($(c0.south)+(-0.6,0)$);
  \draw[farr] (c1r.north) -- ($(c0.south)+(0.6,0)$);
  \draw[farr] (c2l.north) -- (c1l.south);
  \draw[farr] (c2r.north) -- (c1r.south);
  \draw[farr] (c3l.north) -- (c2l.south);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.38\linewidth}}
\centering
{p3_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 04: Tam giác ABC vuông tại A, đường cao AH, (A; AH), tiếp tuyến BD, CE
    # -------------------------------------------------------------------------
    A4 = (0.0, 1.2)
    H4 = (0.0, 0.0)
    B4 = (-1.8, 0.0)
    C4 = (0.8, 0.0)
    R4 = 1.2
    D4 = reflect(H4, A4, B4)
    E4 = reflect(H4, A4, C4)

    p4_fig1 = rf"""\begin{{tikzpicture}}[scale=1.15, font=\footnotesize]
  \coordinate (A) at {fmt(A4)};
  \coordinate (H) at {fmt(H4)};
  \coordinate (B) at {fmt(B4)};
  \coordinate (C) at {fmt(C4)};
  \coordinate (D) at {fmt(D4)};
  \coordinate (E) at {fmt(E4)};

  \draw[black!85, line width=0.7pt] (A) circle ({R4:.3f});
  \draw[black, line width=0.65pt] (A) -- (B) -- (C) -- cycle;
  \draw[black, line width=0.65pt] (A) -- (H);
  \draw[bookred, line width=0.85pt] (B) -- (D);
  \draw[bookred, line width=0.85pt] (C) -- (E);
  \draw[auxblue, line width=0.85pt] (D) -- (E);

  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=B--A--C}};
  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=A--H--C}};
  \pic[draw=bookred, angle radius=1.8mm, line width=0.55pt] {{right angle=B--D--A}};
  \pic[draw=bookred, angle radius=1.8mm, line width=0.55pt] {{right angle=C--E--A}};

  \foreach \p/\pos in {{A/above, H/below, B/below left, C/below right, D/above left, E/above right}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $BC \perp AH \Rightarrow BC$ là tiếp tuyến của $(A; AH)$ tại $H$.}}}}"""

    p4_fig2 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (A) at {fmt(A4)};
  \coordinate (H) at {fmt(H4)};
  \coordinate (B) at {fmt(B4)};
  \coordinate (C) at {fmt(C4)};
  \coordinate (D) at {fmt(D4)};
  \coordinate (E) at {fmt(E4)};

  \draw[black!75, line width=0.65pt] (A) circle ({R4:.3f});
  \draw[black!65, line width=0.55pt] (B) -- (D) -- (E) -- (C);
  \draw[auxblue, line width=0.9pt] (A) -- (B) -- (H) -- cycle;
  \draw[bookred, line width=0.9pt] (A) -- (H) -- (C) -- cycle;

  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=B--A--C}};
  \pic[draw=bookred, angle radius=1.8mm, line width=0.55pt] {{right angle=A--H--C}};

  \foreach \p/\pos in {{A/above, H/below, B/below left, C/below right, D/above left, E/above right}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: Thay $BD=BH, CE=CH$, dùng $\triangle HBA \backsim \triangle HAC$.}}}}"""

    problems.append({
        "id": 4,
        "de_bai": r"Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$. Vẽ đường tròn $(A; AH)$. Từ $B$ và $C$ kẻ các tiếp tuyến $BD, CE$ với đường tròn $(A; AH)$ ($D, E$ là các tiếp điểm khác $H$).",
        "de_a": r"Chứng minh rằng $BC = BD + CE$.",
        "de_b": r"\textbf{1)} Chứng minh ba điểm $D, A, E$ thẳng hàng. \hspace{6mm}\textbf{2)} Chứng minh $BD \cdot CE = AH^2$.",
        "title_b2": r"Chứng minh $BD \cdot CE = AH^2$.",
        "lines_p1": 17,
        "lines_p2": 29,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) Chứng minh $BC = BD + CE$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 3.0mm]
  \node[fgoal] (a0) {{$BC = BD + CE$}};
  \node[fbox, below=of a0] (a1) {{$BD = BH$, $CE = CH$ và $H$ nằm giữa $B, C$}};
  \node[fbox, below=of a1] (a2) {{$BC$ là tiếp tuyến của $(A; AH)$ tại $H$\\[-1pt]{{\scriptsize (vì $BC \perp AH$ tại $H \in (A; AH)$)}}}};
  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2.north) -- (a1.south);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh ba điểm $D, A, E$ thẳng hàng.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 2.5mm]
  \node[fgoal] (b0) {{$D, A, E$ thẳng hàng}};
  \node[fbox, below=of b0] (b1) {{$\widehat{{DAE}} = \widehat{{DAH}} + \widehat{{HAE}} = 180^\circ$}};
  \node[fbox, below=of b1] (b2) {{$\widehat{{DAH}} + \widehat{{HAE}} = 2(\widehat{{BAH}} + \widehat{{HAC}}) = 2 \cdot 90^\circ$}};
  \node[fbox, below=4.2mm of b2, xshift=-27mm] (b3l) {{$\widehat{{DAH}} = 2\widehat{{BAH}}$\\[-1pt]{{\scriptsize ($AB$ phân giác $\widehat{{DAH}}$)}}}};
  \node[fbox, below=4.2mm of b2, xshift=27mm] (b3r) {{$\widehat{{HAE}} = 2\widehat{{HAC}}$\\[-1pt]{{\scriptsize ($AC$ phân giác $\widehat{{HAE}}$)}}}};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2.north) -- (b1.south);
  \draw[farr] (b3l.north) -- ($(b2.south)+(-1.1,0)$);
  \draw[farr] (b3r.north) -- ($(b2.south)+(1.1,0)$);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p4_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.60\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=5.2mm and 3.5mm]
  \node[fgoal] (c0) {{$BD \cdot CE = AH^2$}};
  \node[fbox, below=of c0] (c1) {{$BH \cdot CH = AH^2$ \; (do $BD = BH, CE = CH$)}};
  \node[fbox, below=of c1] (c2) {{$\dfrac{{BH}}{{AH}} = \dfrac{{AH}}{{CH}}$}};
  \node[fbox, below=of c2] (c3) {{$\triangle HBA \backsim \triangle HAC$ (g-g)}};
  \node[fbox, below=5.2mm of c3, xshift=-24mm] (c4l) {{$\widehat{{BHA}} = \widehat{{AHC}} = 90^\circ$\\[-1pt]{{\scriptsize ($AH \perp BC$)}}}};
  \node[fbox, below=5.2mm of c3, xshift=24mm] (c4r) {{$\widehat{{HBA}} = \widehat{{HAC}}$\\[-1pt]{{\scriptsize (cùng phụ $\widehat{{C}}$, vì $\widehat{{BAC}}=90^\circ$)}}}};

  \draw[farr] (c1.north) -- (c0.south);
  \draw[farr] (c2.north) -- (c1.south);
  \draw[farr] (c3.north) -- (c2.south);
  \draw[farr] (c4l.north) -- ($(c3.south)+(-0.9,0)$);
  \draw[farr] (c4r.north) -- ($(c3.south)+(0.9,0)$);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.38\linewidth}}
\centering
{p4_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 05: (O; R), d không cắt (O), OH vuông góc d, M thuộc d, tiếp tuyến MA, MB, AB cắt OM tại I, OH tại K
    # -------------------------------------------------------------------------
    O5 = (0.0, 0.0)
    R5 = 1.08
    H5 = (0.0, -1.95)
    M5 = (-1.65, -1.95)
    A5, B5 = tangents_from_point(M5, O5, R5)
    # Chọn A phía trên trái, B phía dưới phải
    if A5[1] < B5[1]:
        A5, B5 = B5, A5
    I5 = intersect(A5, B5, O5, M5)
    K5 = intersect(A5, B5, O5, H5)
    J5 = mid(O5, M5)
    radJ5 = math.hypot(M5[0] - O5[0], M5[1] - O5[1]) / 2.0

    p5_fig1 = rf"""\begin{{tikzpicture}}[scale=1.10, font=\footnotesize]
  \coordinate (O) at {fmt(O5)};
  \coordinate (H) at {fmt(H5)};
  \coordinate (M) at {fmt(M5)};
  \coordinate (A) at {fmt(A5)};
  \coordinate (B) at {fmt(B5)};
  \coordinate (I) at {fmt(I5)};
  \coordinate (K) at {fmt(K5)};
  \coordinate (J) at {fmt(J5)};

  \draw[black!85, line width=0.7pt] (O) circle ({R5:.3f});
  \draw[auxblue!55, dashed, line width=0.6pt] (J) circle ({radJ5:.3f});
  \draw[black, line width=0.65pt] (-2.3, -1.95) -- (1.1, -1.95) node[right] {{$d$}};
  \draw[black, line width=0.65pt] (O) -- (H);
  \draw[black, line width=0.65pt] (M) -- (A) -- (O) -- (B) -- (M);
  \draw[black, line width=0.65pt] (O) -- (M);
  \draw[bookred, line width=0.8pt] (A) -- (B);

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=O--H--M}};
  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=M--A--O}};
  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=M--B--O}};
  \pic[draw=bookred, angle radius=1.6mm, line width=0.55pt] {{right angle=A--I--O}};

  \foreach \p/\pos in {{O/above right, H/below, M/below left, A/above left, B/below right, I/above left, K/right}} {{
    \fill (\p) circle (1.05pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
  \fill[auxblue] (J) circle (1.1pt);
  \node[left=1.2pt, text=auxblue] at (J) {{$J$}};
\end{{tikzpicture}}
\par\vspace{{1.2mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $J$ trung điểm $OM$; $OM \perp AB$ tại $I$.}}}}"""

    p5_fig2 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (O) at {fmt(O5)};
  \coordinate (H) at {fmt(H5)};
  \coordinate (M) at {fmt(M5)};
  \coordinate (A) at {fmt(A5)};
  \coordinate (B) at {fmt(B5)};
  \coordinate (I) at {fmt(I5)};
  \coordinate (K) at {fmt(K5)};

  \draw[black!75, line width=0.65pt] (O) circle ({R5:.3f});
  \draw[black!65, line width=0.55pt] (-2.2, -1.95) -- (1.0, -1.95) node[right] {{$d$}};
  \draw[black!65, line width=0.55pt] (M) -- (A) -- (B) -- (M);
  \draw[auxblue, line width=0.95pt] (O) -- (I) -- (K) -- cycle;
  \draw[bookred, line width=0.95pt] (O) -- (H) -- (M) -- cycle;

  \pic[draw=bookred, angle radius=1.8mm, line width=0.6pt] {{right angle=O--H--M}};
  \pic[draw=auxblue, angle radius=1.7mm, line width=0.6pt] {{right angle=O--I--K}};

  \foreach \p/\pos in {{O/above right, H/below, M/below left, A/above left, B/below right, I/left, K/right}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: So sánh $\triangle OIK$ (xanh) và $\triangle OHM$ (đỏ).}}}}"""

    problems.append({
        "id": 5,
        "de_bai": r"Cho đường tròn $(O; R)$ và đường thẳng $d$ không có điểm chung với đường tròn. Kẻ $OH \perp d$ ($H \in d$). Lấy điểm $M$ thuộc $d$ ($M$ khác $H$), từ $M$ kẻ hai tiếp tuyến $MA, MB$ với $(O)$ ($A, B$ là các tiếp điểm). Dây $AB$ cắt $OM$ tại $I$ và cắt $OH$ tại $K$.",
        "de_a": r"Chứng minh rằng năm điểm $M, A, H, O, B$ cùng nằm trên một đường tròn.",
        "de_b": r"\textbf{1)} Chứng minh $OI \cdot OM = R^2$. \hspace{6mm}\textbf{2)} Chứng minh $OK \cdot OH = R^2$.",
        "title_b2": r"Chứng minh $OK \cdot OH = R^2$.",
        "lines_p1": 16,
        "lines_p2": 29,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) Năm điểm $M, A, H, O, B$ cùng thuộc một đường tròn.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 3.0mm]
  \node[fgoal] (a0) {{$M, A, H, O, B$ cùng thuộc $(J; \frac{{OM}}{{2}})$}};
  \node[fbox, below=of a0] (a1) {{$JM = JO = JA = JB = JH = \frac{{OM}}{{2}}$}};
  \node[fbox, below=4.0mm of a1, xshift=16mm] (a2r) {{$\triangle MAO, \triangle MBO, \triangle MHO$ vuông\\[-1pt]{{\scriptsize ($\widehat{{MAO}}=\widehat{{MBO}}=\widehat{{MHO}}=90^\circ$)}}}};
  \node[faux, left=3.2mm of a2r] (a2l) {{Gọi $J$ là\\[-1pt]trung điểm $OM$}};
  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2l.north) -- ($(a1.south)+(-1.1,0)$);
  \draw[farr] (a2r.north) -- ($(a1.south)+(0.8,0)$);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $OI \cdot OM = R^2$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 2.5mm]
  \node[fgoal] (b0) {{$OI \cdot OM = R^2 = OA^2$}};
  \node[fbox, below=of b0] (b1) {{$\triangle OIA \backsim \triangle OAM$ (g-g)}};
  \node[fbox, below=4.2mm of b1, xshift=-25mm] (b2l) {{$\widehat{{AOM}}$ chung;\\[-1pt]$\widehat{{OAM}} = 90^\circ$}};
  \node[fbox, below=4.2mm of b1, xshift=23mm] (b2r) {{$\widehat{{OIA}} = 90^\circ$ ($OM \perp AB$)}};
  \node[fbox, below=3.8mm of b2r] (b3r) {{$OM$ là trung trực của $AB$\\[-1pt]{{\scriptsize ($MA=MB$ và $OA=OB=R$)}}}};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2l.north) -- ($(b1.south)+(-0.8,0)$);
  \draw[farr] (b2r.north) -- ($(b1.south)+(0.8,0)$);
  \draw[farr] (b3r.north) -- (b2r.south);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p5_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.60\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=5.2mm and 3.5mm]
  \node[fgoal] (c0) {{$OK \cdot OH = R^2$}};
  \node[fbox, below=5.4mm of c0, xshift=-24mm] (c1l) {{$OI \cdot OM = R^2$\\[-1pt]{{\scriptsize (đã chứng minh ở ý b1)}}}};
  \node[fbox, below=5.4mm of c0, xshift=24mm] (c1r) {{$OK \cdot OH = OI \cdot OM$}};

  \node[fbox, below=5.2mm of c1r] (c2r) {{$\dfrac{{OK}}{{OM}} = \dfrac{{OI}}{{OH}}$}};
  \node[fbox, below=5.2mm of c2r] (c3r) {{$\triangle OIK \backsim \triangle OHM$ (g-g)}};
  \node[fbox, below=5.2mm of c3r, xshift=-19mm] (c4l) {{$\widehat{{IOK}}$ chung}};
  \node[fbox, below=5.2mm of c3r, xshift=16mm] (c4r) {{$\widehat{{OIK}} = \widehat{{OHM}} = 90^\circ$\\[-1pt]{{\scriptsize ($OM \perp AB$ và $OH \perp d$)}}}};

  \draw[farr] (c1l.north) -- ($(c0.south)+(-0.7,0)$);
  \draw[farr] (c1r.north) -- ($(c0.south)+(0.7,0)$);
  \draw[farr] (c2r.north) -- (c1r.south);
  \draw[farr] (c3r.north) -- (c2r.south);
  \draw[farr] (c4l.north) -- ($(c3r.south)+(-0.7,0)$);
  \draw[farr] (c4r.north) -- ($(c3r.south)+(0.7,0)$);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.38\linewidth}}
\centering
{p5_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 06: (O; R) đường kính AB, dây CD vuông góc AB tại H (H giữa O, B), tiếp tuyến tại C cắt AB tại E
    # -------------------------------------------------------------------------
    O6 = (0.0, 0.0)
    R6 = 1.25
    A6 = (-R6, 0.0)
    B6 = (R6, 0.0)
    H6 = (0.68, 0.0)
    yC6 = math.sqrt(R6 * R6 - H6[0] * H6[0])
    C6 = (H6[0], yC6)
    D6 = (H6[0], -yC6)
    E6 = (R6 * R6 / H6[0], 0.0)

    p6_fig1 = rf"""\begin{{tikzpicture}}[scale=1.12, font=\footnotesize]
  \coordinate (O) at {fmt(O6)};
  \coordinate (A) at {fmt(A6)};
  \coordinate (B) at {fmt(B6)};
  \coordinate (H) at {fmt(H6)};
  \coordinate (C) at {fmt(C6)};
  \coordinate (D) at {fmt(D6)};
  \coordinate (E) at {fmt(E6)};

  \draw[black!85, line width=0.7pt] (O) circle ({R6:.3f});
  \draw[black, line width=0.65pt] (A) -- (E);
  \draw[black, line width=0.65pt] (C) -- (D);
  \draw[black!75, line width=0.6pt] (A) -- (C) -- (B);
  \draw[black, line width=0.65pt] (O) -- (C) -- (E);
  \draw[bookred, line width=0.85pt] (E) -- (D);
  \draw[auxblue, dashed, line width=0.7pt] (O) -- (D);

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=C--H--E}};
  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=O--C--E}};
  \pic[draw=bookred, angle radius=1.7mm, line width=0.55pt] {{right angle=O--D--E}};

  \foreach \p/\pos in {{O/below left, A/left, B/below right, H/below left, C/above, D/below, E/right}} {{
    \fill (\p) circle (1.05pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $AB$ là trung trực của $CD \Rightarrow EC = ED$.}}}}"""

    p6_fig2 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (O) at {fmt(O6)};
  \coordinate (A) at {fmt(A6)};
  \coordinate (B) at {fmt(B6)};
  \coordinate (H) at {fmt(H6)};
  \coordinate (C) at {fmt(C6)};
  \coordinate (D) at {fmt(D6)};
  \coordinate (E) at {fmt(E6)};

  \draw[black!75, line width=0.65pt] (O) circle ({R6:.3f});
  \draw[black!65, line width=0.55pt] (A) -- (E);
  \draw[black!65, line width=0.55pt] (E) -- (D);
  \draw[auxblue, line width=0.85pt] (O) -- (C);
  \draw[bookred, line width=0.95pt] (C) -- (E);
  \draw[bookred, line width=0.95pt] (C) -- (D);
  \draw[okgreen, line width=1.0pt] (C) -- (B);

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=C--H--B}};
  \pic[draw=auxblue, angle radius=1.7mm, line width=0.55pt] {{right angle=O--C--E}};
  \pic[draw=bookred, angle radius=4.2mm, line width=0.65pt] {{angle=B--C--E}};
  \pic[draw=bookred, angle radius=5.0mm, line width=0.65pt] {{angle=H--C--B}};

  \foreach \p/\pos in {{O/below left, A/left, B/below right, H/below left, C/above, D/below, E/right}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: Dùng $\triangle OBC$ cân tại $O$ ($\widehat{{BCO}} = \widehat{{CBO}}$).}}}}"""

    problems.append({
        "id": 6,
        "de_bai": r"Cho đường tròn $(O; R)$ đường kính $AB$. Dây $CD$ vuông góc với $AB$ tại $H$ ($H$ nằm giữa $O$ và $B$).",
        "de_a": r"Chứng minh rằng $H$ là trung điểm của $CD$ và $CH^2 = HA \cdot HB$.",
        "de_b": r"Tiếp tuyến của $(O)$ tại $C$ cắt đường thẳng $AB$ tại $E$. \textbf{1)} Chứng minh $ED$ là tiếp tuyến của $(O)$. \hspace{3mm}\textbf{2)} Chứng minh $CB$ là tia phân giác của $\widehat{ECD}$.",
        "title_b2": r"Chứng minh $CB$ là tia phân giác của $\widehat{ECD}$.",
        "lines_p1": 16,
        "lines_p2": 29,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) $H$ là trung điểm $CD$ và $CH^2 = HA \cdot HB$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 2.5mm]
  \node[fgoal] (a0l) {{$H$ trung điểm $CD$}};
  \node[fbox, below=3.8mm of a0l] (a1l) {{$\triangle OCD$ cân tại $O$\\[-1pt]{{\scriptsize ($OC=OD$, $OH \perp CD$)}}}};

  \node[fgoal, right=14mm of a0l] (a0r) {{$CH^2 = HA \cdot HB$}};
  \node[fbox, below=3.6mm of a0r] (a1r) {{$\triangle HCA \backsim \triangle HBC$ (g-g)}};
  \node[fbox, below=3.6mm of a1r] (a2r) {{$\widehat{{CHA}}=\widehat{{BHC}}=90^\circ$; $\widehat{{HCA}}=\widehat{{HBC}}$\\[-1pt]{{\scriptsize (cùng phụ $\widehat{{A}}$ vì $\triangle ACB$ vuông tại $C$)}}}};

  \draw[farr] (a1l.north) -- (a0l.south);
  \draw[farr] (a1r.north) -- (a0r.south);
  \draw[farr] (a2r.north) -- (a1r.south);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $ED$ là tiếp tuyến của $(O)$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 2.5mm]
  \node[fgoal] (b0) {{$ED$ là tiếp tuyến của $(O)$ \; ($ED \perp OD$ tại $D \in (O)$)}};
  \node[fbox, below=of b0] (b1) {{$\widehat{{EDO}} = \widehat{{ECO}} = 90^\circ$}};
  \node[fbox, below=of b1] (b2) {{$\triangle EDO = \triangle ECO$ (c-c-c)}};
  \node[fbox, below=4.0mm of b2, xshift=-26mm] (b3l) {{$OD = OC = R$;\\[-1pt]$OE$ chung}};
  \node[fbox, below=4.0mm of b2, xshift=19mm] (b3r) {{$ED = EC$\\[-1pt]{{\scriptsize ($AB$ là trung trực của $CD$, $E \in AB$)}}}};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2.north) -- (b1.south);
  \draw[farr] (b3l.north) -- ($(b2.south)+(-0.9,0)$);
  \draw[farr] (b3r.north) -- ($(b2.south)+(0.8,0)$);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p6_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.60\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=5.0mm and 3.0mm]
  \node[fgoal] (c0) {{$CB$ là tia phân giác của $\widehat{{ECD}}$}};
  \node[fbox, below=of c0] (c1) {{$\widehat{{ECB}} = \widehat{{BCH}}$ \; (và $CB$ nằm giữa $CE, CD$)}};

  \node[fbox, below=5.2mm of c1] (c2m) {{$\widehat{{BCO}} = \widehat{{CBO}}$}};
  \node[fbox, left=3.2mm of c2m] (c2l) {{$\widehat{{ECB}} + \widehat{{BCO}} = 90^\circ$\\[-1pt]{{\scriptsize ($EC \perp OC$)}}}};
  \node[fbox, right=3.2mm of c2m] (c2r) {{$\widehat{{BCH}} + \widehat{{CBO}} = 90^\circ$\\[-1pt]{{\scriptsize ($\triangle BCH$ vuông tại $H$)}}}};

  \node[fbox, below=4.8mm of c2m] (c3m) {{$\triangle OBC$ cân tại $O$\\[-1pt]{{\scriptsize ($OB = OC = R$)}}}};

  \draw[farr] (c1.north) -- (c0.south);
  \draw[farr] (c2l.north) -- ($(c1.south)+(-1.5,0)$);
  \draw[farr] (c2m.north) -- (c1.south);
  \draw[farr] (c2r.north) -- ($(c1.south)+(1.5,0)$);
  \draw[farr] (c3m.north) -- (c2m.south);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.38\linewidth}}
\centering
{p6_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 07: (O; R), OA = 2R, tiếp tuyến AB, AC, H = OA ∩ BC, qua O vuông góc OB cắt AC tại K
    # -------------------------------------------------------------------------
    O7 = (0.0, 0.0)
    R7 = 1.2
    A7 = (2 * R7, 0.0)
    B7 = (R7 * 0.5, R7 * math.sqrt(3) / 2.0)
    C7 = (R7 * 0.5, -R7 * math.sqrt(3) / 2.0)
    H7 = (R7 * 0.5, 0.0)
    # Đường qua O vuông góc OB có vectơ chỉ phương (sqrt(3)/2, -1/2)
    K7 = intersect(O7, (math.sqrt(3), -1.0), A7, C7)

    p7_fig1 = rf"""\begin{{tikzpicture}}[scale=1.12, font=\footnotesize]
  \coordinate (O) at {fmt(O7)};
  \coordinate (A) at {fmt(A7)};
  \coordinate (B) at {fmt(B7)};
  \coordinate (C) at {fmt(C7)};
  \coordinate (H) at {fmt(H7)};
  \coordinate (K) at {fmt(K7)};

  \draw[black!85, line width=0.7pt] (O) circle ({R7:.3f});
  \draw[bookred, line width=0.85pt] (A) -- (B) -- (C) -- cycle;
  \draw[black, line width=0.65pt] (O) -- (A);
  \draw[black, line width=0.65pt] (O) -- (B);
  \draw[black!70, line width=0.55pt] (O) -- (C);
  \draw[auxblue, dashed, line width=0.75pt] (O) -- (K);

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=O--B--A}};
  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=O--H--B}};
  \pic[draw=auxblue, angle radius=1.7mm, line width=0.55pt] {{right angle=B--O--K}};

  \foreach \p/\pos in {{O/left, A/right, B/above, C/below, H/below left, K/below right}} {{
    \fill (\p) circle (1.05pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $OA = 2R \Rightarrow \sin\widehat{{BAO}} = \frac{{1}}{{2}} \Rightarrow \widehat{{BAO}} = 30^\circ$.}}}}"""

    p7_fig2 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (O) at {fmt(O7)};
  \coordinate (A) at {fmt(A7)};
  \coordinate (B) at {fmt(B7)};
  \coordinate (C) at {fmt(C7)};
  \coordinate (H) at {fmt(H7)};
  \coordinate (K) at {fmt(K7)};

  \draw[black!75, line width=0.65pt] (O) circle ({R7:.3f});
  \draw[black!65, line width=0.55pt] (B) -- (C) -- (A);
  \draw[auxblue, line width=0.95pt] (A) -- (B);
  \draw[black!70, line width=0.6pt] (O) -- (B);
  \draw[bookred, line width=1.0pt] (O) -- (K) -- (A) -- cycle;

  \pic[draw=auxblue, angle radius=1.8mm, line width=0.6pt] {{right angle=O--B--A}};
  \pic[draw=bookred, angle radius=1.8mm, line width=0.6pt] {{right angle=B--O--K}};
  \pic[draw=okgreen, angle radius=4.8mm, line width=0.65pt] {{angle=K--O--A}};
  \pic[draw=okgreen, angle radius=4.8mm, line width=0.65pt] {{angle=O--A--K}};

  \foreach \p/\pos in {{O/left, A/right, B/above, C/below, K/below right}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $OK \parallel AB$ (cùng vuông góc $OB$) $\Rightarrow \widehat{{KOA}} = \widehat{{OAB}}$.}}}}"""

    problems.append({
        "id": 7,
        "de_bai": r"Cho đường tròn $(O; R)$ và điểm $A$ sao cho $OA = 2R$. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ với $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$.",
        "de_a": r"Chứng minh rằng $OA \perp BC$ và $OH \cdot OA = R^2$.",
        "de_b": r"Đường thẳng đi qua $O$ và vuông góc với $OB$ cắt $AC$ tại $K$. \textbf{1)} Chứng minh tam giác $ABC$ đều. \hspace{3mm}\textbf{2)} Chứng minh tam giác $OKA$ cân.",
        "title_b2": r"Chứng minh tam giác $OKA$ cân.",
        "lines_p1": 16,
        "lines_p2": 29,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) $OA \perp BC$ và $OH \cdot OA = R^2$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 2.5mm]
  \node[fgoal] (a0) {{$OH \cdot OA = R^2 = OB^2$}};
  \node[fbox, below=of a0] (a1) {{$\triangle OHB \backsim \triangle OBA$ (g-g)}};
  \node[fbox, below=4.0mm of a1, xshift=-24mm] (a2l) {{$\widehat{{BOA}}$ chung;\\[-1pt]$\widehat{{OBA}} = 90^\circ$}};
  \node[fgoal, below=4.0mm of a1, xshift=23mm] (a2r) {{$OA \perp BC$ tại $H$}};
  \node[fbox, below=3.6mm of a2r] (a3r) {{$AB=AC$, $OB=OC=R$\\[-1pt]{{\scriptsize ($OA$ là trung trực $BC$)}}}};

  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2l.north) -- ($(a1.south)+(-0.9,0)$);
  \draw[farr] (a2r.north) -- ($(a1.south)+(0.9,0)$);
  \draw[farr] (a3r.north) -- (a2r.south);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $\triangle ABC$ đều.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 2.5mm]
  \node[fgoal] (b0) {{$\triangle ABC$ đều}};
  \node[fbox, below=4.0mm of b0, xshift=-25mm] (b1l) {{$\triangle ABC$ cân tại $A$\\[-1pt]{{\scriptsize ($AB = AC$, 2 tiếp tuyến)}}}};
  \node[fbox, below=4.0mm of b0, xshift=23mm] (b1r) {{$\widehat{{BAC}} = 60^\circ$}};
  \node[fbox, below=3.8mm of b1r] (b2r) {{$\widehat{{BAO}} = 30^\circ$ và $AO$ phân giác $\widehat{{BAC}}$}};
  \node[fbox, below=3.8mm of b2r] (b3r) {{$\triangle OBA$ vuông tại $B$: $\sin\widehat{{BAO}} = \frac{{OB}}{{OA}} = \frac{{R}}{{2R}} = \frac{{1}}{{2}}$}};

  \draw[farr] (b1l.north) -- ($(b0.south)+(-0.6,0)$);
  \draw[farr] (b1r.north) -- ($(b0.south)+(0.6,0)$);
  \draw[farr] (b2r.north) -- (b1r.south);
  \draw[farr] (b3r.north) -- (b2r.south);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p7_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.60\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=5.2mm and 3.5mm]
  \node[fgoal] (c0) {{$\triangle OKA$ cân tại $K$}};
  \node[fbox, below=of c0] (c1) {{$\widehat{{KOA}} = \widehat{{KAO}}$}};

  \node[fbox, below=5.4mm of c1, xshift=-24mm] (c2l) {{$\widehat{{KOA}} = \widehat{{OAB}}$\\[-1pt]{{\scriptsize (so le trong)}}}};
  \node[fbox, below=5.4mm of c1, xshift=24mm] (c2r) {{$\widehat{{OAB}} = \widehat{{OAK}}$\\[-1pt]{{\scriptsize ($AO$ là phân giác $\widehat{{BAC}}$)}}}};

  \node[fbox, below=5.2mm of c2l] (c3l) {{$OK \parallel AB$}};
  \node[fbox, below=5.0mm of c3l] (c4l) {{$OK \perp OB$ (gt) và $AB \perp OB$ (tiếp tuyến)}};

  \draw[farr] (c1.north) -- (c0.south);
  \draw[farr] (c2l.north) -- ($(c1.south)+(-0.7,0)$);
  \draw[farr] (c2r.north) -- ($(c1.south)+(0.7,0)$);
  \draw[farr] (c3l.north) -- (c2l.south);
  \draw[farr] (c4l.north) -- (c3l.south);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.38\linewidth}}
\centering
{p7_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 08: Tam giác ABC nhọn (AB < AC), đường cao BD, CE cắt tại H, M trung điểm BC, I trung điểm AH
    # -------------------------------------------------------------------------
    B8 = (-1.55, 0.0)
    C8 = (2.05, 0.0)
    A8 = (-0.42, 2.45)
    D8 = foot(B8, A8, C8)
    E8 = foot(C8, A8, B8)
    H8 = intersect(B8, D8, C8, E8)
    M8 = mid(B8, C8)
    I8 = mid(A8, H8)
    F8 = foot(A8, B8, C8)
    rM8 = math.hypot(B8[0] - M8[0], B8[1] - M8[1])
    rI8 = math.hypot(A8[0] - I8[0], A8[1] - I8[1])

    p8_fig1 = rf"""\begin{{tikzpicture}}[scale=0.95, font=\footnotesize]
  \coordinate (A) at {fmt(A8)};
  \coordinate (B) at {fmt(B8)};
  \coordinate (C) at {fmt(C8)};
  \coordinate (D) at {fmt(D8)};
  \coordinate (E) at {fmt(E8)};
  \coordinate (H) at {fmt(H8)};
  \coordinate (M) at {fmt(M8)};
  \coordinate (I) at {fmt(I8)};

  \draw[auxblue!60, dashed, line width=0.65pt] (M) circle ({rM8:.3f});
  \draw[black, line width=0.7pt] (A) -- (B) -- (C) -- cycle;
  \draw[black, line width=0.65pt] (B) -- (D);
  \draw[black, line width=0.65pt] (C) -- (E);
  \draw[bookred, line width=0.75pt] (M) -- (D);
  \draw[bookred, line width=0.75pt] (M) -- (E);

  \pic[draw=black!75, angle radius=1.9mm, line width=0.55pt] {{right angle=A--D--B}};
  \pic[draw=black!75, angle radius=1.9mm, line width=0.55pt] {{right angle=A--E--C}};

  \foreach \p/\pos in {{A/above, B/below left, C/below right, D/above right, E/left, H/below left, M/below}} {{
    \fill (\p) circle (1.15pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.2mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $MD = ME = MB = MC = \frac{{BC}}{{2}}$.}}}}"""

    p8_fig2 = rf"""\begin{{tikzpicture}}[scale=1.08, font=\footnotesize]
  \coordinate (A) at {fmt(A8)};
  \coordinate (B) at {fmt(B8)};
  \coordinate (C) at {fmt(C8)};
  \coordinate (D) at {fmt(D8)};
  \coordinate (E) at {fmt(E8)};
  \coordinate (H) at {fmt(H8)};
  \coordinate (M) at {fmt(M8)};
  \coordinate (I) at {fmt(I8)};
  \coordinate (F) at {fmt(F8)};

  \draw[auxblue, line width=0.75pt] (I) circle ({rI8:.3f});
  \draw[black, line width=0.68pt] (A) -- (B) -- (C) -- cycle;
  \draw[black!65, line width=0.55pt] (B) -- (D);
  \draw[black!65, line width=0.55pt] (C) -- (E);
  \draw[auxblue, dashed, line width=0.75pt] (A) -- (F);
  \draw[bookred, line width=0.95pt] (I) -- (D) -- (M);

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=A--F--C}};
  \pic[draw=bookred, angle radius=1.8mm, line width=0.6pt] {{right angle=I--D--M}};

  \foreach \p/\pos in {{A/above, B/below left, C/below right, D/above right, E/left, H/below right, M/below}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
  \fill (I) circle (1.1pt);
  \node[left=2.5pt] at (I) {{$I$}};
  \fill[auxblue] (F) circle (1.0pt);
  \node[below=1.2pt, text=auxblue] at (F) {{$F$}};
\end{{tikzpicture}}
\par\vspace{{1.2mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: Kéo dài $AH \perp BC$ tại $F$ để thấy $\widehat{{HAC}} + \widehat{{ACB}} = 90^\circ$.}}}}"""

    problems.append({
        "id": 8,
        "de_bai": r"Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), các đường cao $BD, CE$ cắt nhau tại $H$. Gọi $M$ là trung điểm của $BC$, $I$ là trung điểm của $AH$.",
        "de_a": r"Chứng minh rằng bốn điểm $B, C, D, E$ cùng nằm trên đường tròn tâm $M$.",
        "de_b": r"\textbf{1)} Chứng minh $AD \cdot AC = AE \cdot AB$. \hspace{6mm}\textbf{2)} Chứng minh $MD$ là tiếp tuyến của đường tròn đường kính $AH$.",
        "title_b2": r"Chứng minh $MD$ là tiếp tuyến của đường tròn đường kính $AH$.",
        "lines_p1": 17,
        "lines_p2": 27,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) Bốn điểm $B, C, D, E$ cùng thuộc $(M)$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 3.0mm]
  \node[fgoal] (a0) {{$B, C, D, E$ cùng thuộc $(M; \frac{{BC}}{{2}})$}};
  \node[fbox, below=of a0] (a1) {{$MD = ME = MB = MC = \frac{{BC}}{{2}}$}};
  \node[fbox, below=4.0mm of a1, xshift=-27mm] (a2l) {{$\triangle BDC$ vuông tại $D$,\\[-1pt]trung tuyến $DM = \frac{{BC}}{{2}}$}};
  \node[fbox, below=4.0mm of a1, xshift=27mm] (a2r) {{$\triangle BEC$ vuông tại $E$,\\[-1pt]trung tuyến $EM = \frac{{BC}}{{2}}$}};
  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2l.north) -- ($(a1.south)+(-1.0,0)$);
  \draw[farr] (a2r.north) -- ($(a1.south)+(1.0,0)$);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $AD \cdot AC = AE \cdot AB$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.8mm and 3.0mm]
  \node[fgoal] (b0) {{$AD \cdot AC = AE \cdot AB$}};
  \node[fbox, below=of b0] (b1) {{$\dfrac{{AD}}{{AE}} = \dfrac{{AB}}{{AC}}$}};
  \node[fbox, below=of b1] (b2) {{$\triangle ADB \backsim \triangle AEC$ (g-g)}};
  \node[fbox, below=4.0mm of b2, xshift=-24mm] (b3l) {{$\widehat{{BAC}}$ chung}};
  \node[fbox, below=4.0mm of b2, xshift=20mm] (b3r) {{$\widehat{{ADB}} = \widehat{{AEC}} = 90^\circ$\\[-1pt]{{\scriptsize ($BD, CE$ là đường cao)}}}};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2.north) -- (b1.south);
  \draw[farr] (b3l.north) -- ($(b2.south)+(-0.8,0)$);
  \draw[farr] (b3r.north) -- ($(b2.south)+(0.8,0)$);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p8_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.61\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=4.4mm and 2.5mm, scale=0.92, transform shape]
  \node[fgoal] (c0) {{$MD$ là tiếp tuyến của $(I; \frac{{AH}}{{2}})$}};
  \node[fbox, below=4.6mm of c0, xshift=-29mm] (c1l) {{$D \in (I; \frac{{AH}}{{2}})$\\[-1pt]{{\scriptsize ($\triangle ADH$ vuông tại $D$, $DI=IA=IH$)}}}};
  \node[fbox, below=4.6mm of c0, xshift=25mm] (c1r) {{$\widehat{{IDM}} = 90^\circ$ \; ($MD \perp ID$)}};

  \node[fbox, below=4.5mm of c1r] (c2) {{$\widehat{{IDA}} + \widehat{{MDC}} = 90^\circ$ \; ($A, D, C$ thẳng hàng)}};

  \node[fbox, below=4.8mm of c2] (c3m) {{$\widehat{{HAC}} + \widehat{{ACB}} = 90^\circ$}};
  \node[fbox, left=2.8mm of c3m] (c3l) {{$\widehat{{IDA}} = \widehat{{HAC}}$\\[-1pt]{{\scriptsize ($\triangle IAD$ cân tại $I$)}}}};
  \node[fbox, right=2.8mm of c3m] (c3r) {{$\widehat{{MDC}} = \widehat{{ACB}}$\\[-1pt]{{\scriptsize ($\triangle MDC$ cân tại $M$)}}}};

  \node[faux, below=4.4mm of c3m] (c4m) {{$H$ là trực tâm $\triangle ABC \Rightarrow AH \perp BC$}};

  \draw[farr] (c1l.north) -- ($(c0.south)+(-1.1,0)$);
  \draw[farr] (c1r.north) -- ($(c0.south)+(1.0,0)$);
  \draw[farr] (c2.north) -- (c1r.south);
  \draw[farr] (c3l.north) -- ($(c2.south)+(-1.5,0)$);
  \draw[farr] (c3m.north) -- (c2.south);
  \draw[farr] (c3r.north) -- ($(c2.south)+(1.5,0)$);
  \draw[farr] (c4m.north) -- (c3m.south);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.37\linewidth}}
\centering
{p8_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 09: Hai đường tròn (O; R) và (O'; r) tiếp xúc ngoài tại A, tiếp tuyến chung ngoài BC, tiếp tuyến chung trong cắt BC tại M
    # -------------------------------------------------------------------------
    R9 = 1.25
    r9 = 0.72
    A9 = (0.0, 0.0)
    O9 = (-R9, 0.0)
    Op9 = (r9, 0.0)
    sin_th = (R9 - r9) / (R9 + r9)
    cos_th = math.sqrt(1.0 - sin_th * sin_th)
    # Pháp tuyến hướng lên trên của tiếp tuyến chung ngoài BC: (sin_th, cos_th)
    B9 = (O9[0] + R9 * sin_th, O9[1] + R9 * cos_th)
    C9 = (Op9[0] + r9 * sin_th, Op9[1] + r9 * cos_th)
    M9 = intersect(B9, C9, A9, (0.0, 2.0))

    p9_fig1 = rf"""\begin{{tikzpicture}}[scale=1.18, font=\footnotesize]
  \coordinate (A) at {fmt(A9)};
  \coordinate (O) at {fmt(O9)};
  \coordinate (Op) at {fmt(Op9)};
  \coordinate (B) at {fmt(B9)};
  \coordinate (C) at {fmt(C9)};
  \coordinate (M) at {fmt(M9)};

  \draw[black!85, line width=0.7pt] (O) circle ({R9:.3f});
  \draw[black!85, line width=0.7pt] (Op) circle ({r9:.3f});
  \draw[black, line width=0.65pt] (O) -- (Op);
  \draw[bookred, line width=0.85pt] (B) -- (C);
  \draw[bookred, line width=0.85pt] (M) -- (A);
  \draw[auxblue, line width=0.8pt] (O) -- (M) -- (Op);
  \draw[black!70, line width=0.55pt] (O) -- (B);
  \draw[black!70, line width=0.55pt] (Op) -- (C);

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=O--B--C}};
  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=Op--C--B}};
  \pic[draw=bookred, angle radius=1.7mm, line width=0.55pt] {{right angle=M--A--Op}};
  \pic[draw=auxblue, angle radius=1.9mm, line width=0.6pt] {{right angle=O--M--Op}};

  \foreach \p/\lbl/\pos in {{O/O/below, Op/O'/below, B/B/above, C/C/above right, M/M/above}} {{
    \fill (\p) circle (1.05pt);
    \node[\pos=1.2pt] at (\p) {{$\lbl$}};
  }}
  \fill (A) circle (1.05pt);
  \node[below=2.5pt] at (A) {{$A$}};
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $MA = MB = MC$; $MO, MO'$ phân giác 2 góc kề bù.}}}}"""

    p9_fig2 = rf"""\begin{{tikzpicture}}[scale=1.24, font=\footnotesize]
  \coordinate (A) at {fmt(A9)};
  \coordinate (O) at {fmt(O9)};
  \coordinate (Op) at {fmt(Op9)};
  \coordinate (B) at {fmt(B9)};
  \coordinate (C) at {fmt(C9)};
  \coordinate (M) at {fmt(M9)};

  \draw[black!70, line width=0.6pt] (O) circle ({R9:.3f});
  \draw[black!70, line width=0.6pt] (Op) circle ({r9:.3f});
  \draw[black!65, line width=0.55pt] (B) -- (C);
  \draw[auxblue, line width=0.95pt] (M) -- (A) -- (O) -- cycle;
  \draw[bookred, line width=0.95pt] (M) -- (A) -- (Op) -- cycle;

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=M--A--Op}};
  \pic[draw=okgreen, angle radius=1.9mm, line width=0.6pt] {{right angle=O--M--Op}};

  \foreach \p/\lbl/\pos in {{O/O/below, Op/O'/below, B/B/above, C/C/above right, M/M/above}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\lbl$}};
  }}
  \fill (A) circle (1.1pt);
  \node[below=2.5pt] at (A) {{$A$}};
\end{{tikzpicture}}
\par\vspace{{1.5mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: Xét $\triangle MAO \backsim \triangle O'AM$ (g-g) để tính $MA^2 = Rr$.}}}}"""

    problems.append({
        "id": 9,
        "de_bai": r"Cho hai đường tròn $(O; R)$ và $(O'; r)$ tiếp xúc ngoài tại $A$. Kẻ tiếp tuyến chung ngoài $BC$ ($B \in (O), C \in (O')$). Tiếp tuyến chung trong tại $A$ của hai đường tròn cắt $BC$ tại $M$.",
        "de_a": r"Chứng minh rằng $M$ là trung điểm của $BC$.",
        "de_b": r"\textbf{1)} Chứng minh $\widehat{OMO'} = 90^\circ$. \hspace{6mm}\textbf{2)} Chứng minh $BC = 2\sqrt{Rr}$.",
        "title_b2": r"Chứng minh $BC = 2\sqrt{Rr}$.",
        "lines_p1": 18,
        "lines_p2": 28,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.61\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) Chứng minh $M$ là trung điểm của $BC$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 2.8mm]
  \node[fgoal] (a0) {{$M$ là trung điểm của $BC$}};
  \node[fbox, below=of a0] (a1) {{$MB = MC$ \; (và $M$ nằm giữa $B, C$)}};
  \node[fbox, below=4.0mm of a1, xshift=-25mm] (a2l) {{$MB = MA$\\[-1pt]{{\scriptsize (2 tiếp tuyến đến $(O)$)}}}};
  \node[fbox, below=4.0mm of a1, xshift=25mm] (a2r) {{$MC = MA$\\[-1pt]{{\scriptsize (2 tiếp tuyến đến $(O')$)}}}};
  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2l.north) -- ($(a1.south)+(-0.9,0)$);
  \draw[farr] (a2r.north) -- ($(a1.south)+(0.9,0)$);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $\widehat{{OMO'}} = 90^\circ$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 2.5mm]
  \node[fgoal] (b0) {{$\widehat{{OMO'}} = 90^\circ$}};
  \node[fbox, below=of b0] (b1) {{$\widehat{{OMA}} + \widehat{{AMO'}} = \frac{{1}}{{2}}(\widehat{{BMA}} + \widehat{{AMC}}) = 90^\circ$}};
  \node[fbox, below=4.0mm of b1, xshift=-27mm] (b2l) {{$MO, MO'$ là phân giác\\[-1pt]của $\widehat{{BMA}}$ và $\widehat{{AMC}}$}};
  \node[fbox, below=4.0mm of b1, xshift=26mm] (b2r) {{$\widehat{{BMA}} + \widehat{{AMC}} = 180^\circ$\\[-1pt]{{\scriptsize (hai góc kề bù)}}}};
  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2l.north) -- ($(b1.south)+(-1.1,0)$);
  \draw[farr] (b2r.north) -- ($(b1.south)+(1.1,0)$);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.37\linewidth}}
\centering
{p9_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.60\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=4.6mm and 3.0mm]
  \node[fgoal] (c0) {{$BC = 2\sqrt{{Rr}}$}};
  \node[fbox, below=of c0] (c1) {{$BC = 2MA$ \; (do $M$ trung điểm $BC$, $MA=MB$) \; và \; $MA = \sqrt{{Rr}}$}};
  \node[fbox, below=of c1] (c2) {{$MA^2 = OA \cdot O'A = Rr$ \; $\Longleftrightarrow$ \; $\dfrac{{MA}}{{O'A}} = \dfrac{{OA}}{{MA}}$}};
  \node[fbox, below=of c2] (c3) {{$\triangle MAO \backsim \triangle O'AM$ (g-g)}};
  \node[fbox, below=5.0mm of c3, xshift=-27mm] (c4l) {{$\widehat{{MAO}} = \widehat{{O'AM}} = 90^\circ$\\[-1pt]{{\scriptsize ($MA \perp OO'$ tại $A$)}}}};
  \node[fbox, below=5.0mm of c3, xshift=25mm] (c4r) {{$\widehat{{AMO}} = \widehat{{AO'M}}$\\[-1pt]{{\scriptsize (cùng phụ $\widehat{{AMO'}}$ vì $\widehat{{OMO'}}=90^\circ$)}}}};

  \draw[farr] (c1.north) -- (c0.south);
  \draw[farr] (c2.north) -- (c1.south);
  \draw[farr] (c3.north) -- (c2.south);
  \draw[farr] (c4l.north) -- ($(c3.south)+(-0.9,0)$);
  \draw[farr] (c4r.north) -- ($(c3.south)+(0.9,0)$);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.38\linewidth}}
\centering
{p9_fig2}
\end{{minipage}}"""
    })

    # -------------------------------------------------------------------------
    # BÀI 10: Tam giác ABC vuông tại A (AB < AC), đường cao AH, đường tròn đường kính AH cắt AB, AC tại E, F; M trung điểm BC
    # -------------------------------------------------------------------------
    A10 = (0.0, 1.5)
    H10 = (0.0, 0.0)
    B10 = (-0.9, 0.0)
    C10 = (2.5, 0.0)
    K10 = mid(A10, H10)
    rK10 = 0.75
    E10 = foot(H10, A10, B10)
    F10 = foot(H10, A10, C10)
    M10 = mid(B10, C10)
    N10 = intersect(A10, M10, E10, F10)

    p10_fig1 = rf"""\begin{{tikzpicture}}[scale=1.08, font=\footnotesize]
  \coordinate (A) at {fmt(A10)};
  \coordinate (H) at {fmt(H10)};
  \coordinate (B) at {fmt(B10)};
  \coordinate (C) at {fmt(C10)};
  \coordinate (K) at {fmt(K10)};
  \coordinate (E) at {fmt(E10)};
  \coordinate (F) at {fmt(F10)};
  \coordinate (M) at {fmt(M10)};

  \draw[auxblue!80, line width=0.7pt] (K) circle ({rK10:.3f});
  \draw[black, line width=0.68pt] (A) -- (B) -- (C) -- cycle;
  \draw[black, line width=0.65pt] (A) -- (H);
  \draw[bookred, line width=0.8pt] (H) -- (E);
  \draw[bookred, line width=0.8pt] (H) -- (F);

  \pic[draw=black!75, angle radius=1.8mm, line width=0.55pt] {{right angle=B--A--C}};
  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=A--H--C}};
  \pic[draw=bookred, angle radius=1.6mm, line width=0.55pt] {{right angle=A--E--H}};
  \pic[draw=bookred, angle radius=1.6mm, line width=0.55pt] {{right angle=A--F--H}};

  \foreach \p/\pos in {{A/above, H/below, B/below left, C/below right, E/left, F/above right, K/left, M/below}} {{
    \fill (\p) circle (1.05pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
\end{{tikzpicture}}
\par\vspace{{1.2mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: $K$ là trung điểm $AH \Rightarrow \widehat{{AEH}} = \widehat{{AFH}} = 90^\circ$.}}}}"""

    p10_fig2 = rf"""\begin{{tikzpicture}}[scale=1.15, font=\footnotesize]
  \coordinate (A) at {fmt(A10)};
  \coordinate (H) at {fmt(H10)};
  \coordinate (B) at {fmt(B10)};
  \coordinate (C) at {fmt(C10)};
  \coordinate (K) at {fmt(K10)};
  \coordinate (E) at {fmt(E10)};
  \coordinate (F) at {fmt(F10)};
  \coordinate (M) at {fmt(M10)};
  \coordinate (N) at {fmt(N10)};

  \draw[black!60, dashed, line width=0.55pt] (K) circle ({rK10:.3f});
  \draw[black, line width=0.68pt] (A) -- (B) -- (C) -- cycle;
  \draw[black!70, line width=0.6pt] (A) -- (H);
  \draw[black!65, line width=0.55pt] (H) -- (E);
  \draw[black!65, line width=0.55pt] (H) -- (F);
  \draw[bookred, line width=0.95pt] (E) -- (F);
  \draw[auxblue, line width=0.95pt] (A) -- (M);

  \pic[draw=black!75, angle radius=1.7mm, line width=0.55pt] {{right angle=A--H--C}};
  \pic[draw=bookred, angle radius=1.7mm, line width=0.6pt] {{right angle=M--N--F}};

  \foreach \p/\pos in {{A/above, H/below, B/below left, C/below right, E/left, F/above right, M/below}} {{
    \fill (\p) circle (1.1pt);
    \node[\pos=1.2pt] at (\p) {{$\p$}};
  }}
  \fill[bookred] (N) circle (1.15pt);
  \node[right=2.5pt, yshift=-1.5pt, text=bookred] at (N) {{$N$}};
  \fill[auxblue] (K) circle (1.0pt);
  \node[left=1.2pt, text=auxblue] at (K) {{$K$}};
\end{{tikzpicture}}
\par\vspace{{1.2mm}}
{{\scriptsize\color{{auxblue}}\textit{{Gợi ý: Gọi $N = AM \cap EF$; cộng hai góc $\widehat{{AFE}} + \widehat{{MAC}} = 90^\circ$.}}}}"""

    problems.append({
        "id": 10,
        "de_bai": r"Cho tam giác $ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Đường tròn đường kính $AH$ cắt $AB, AC$ lần lượt tại $E$ và $F$ ($E, F$ khác $A$). Gọi $M$ là trung điểm của $BC$.",
        "de_a": r"Chứng minh rằng tứ giác $AEHF$ là hình chữ nhật.",
        "de_b": r"\textbf{1)} Chứng minh $AE \cdot AB = AF \cdot AC$. \hspace{6mm}\textbf{2)} Chứng minh $AM \perp EF$.",
        "title_b2": r"Chứng minh $AM \perp EF$.",
        "lines_p1": 16,
        "lines_p2": 28,
        "page1_body": rf"""\noindent
\begin{{minipage}}[c]{{0.62\linewidth}}
\noindent\textbf{{\color{{booknavy}}a) Chứng minh tứ giác $AEHF$ là hình chữ nhật.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 3.0mm]
  \node[fgoal] (a0) {{Tứ giác $AEHF$ là hình chữ nhật}};
  \node[fbox, below=of a0] (a1) {{$\widehat{{EAF}} = \widehat{{AEH}} = \widehat{{AFH}} = 90^\circ$}};
  \node[fbox, below=4.0mm of a1] (a2) {{Gọi $K$ trung điểm $AH$: $KE = KF = KA = KH = \frac{{AH}}{{2}}$\\[-1pt]{{\scriptsize ($\Rightarrow \triangle AEH$ vuông tại $E$, $\triangle AFH$ vuông tại $F$)}}}};
  \draw[farr] (a1.north) -- (a0.south);
  \draw[farr] (a2.north) -- (a1.south);
\end{{tikzpicture}}
\end{{center}}

\vspace{{1.8mm}}
\noindent\textbf{{\color{{booknavy}}b1) Chứng minh $AE \cdot AB = AF \cdot AC$.}}
\vspace{{1.2mm}}
\begin{{center}}
\begin{{tikzpicture}}[node distance=3.6mm and 2.5mm]
  \node[fgoal] (b0) {{$AE \cdot AB = AF \cdot AC$ \; (cùng bằng $AH^2$)}};
  \node[fbox, below=4.0mm of b0, xshift=-26mm] (b1l) {{$AE \cdot AB = AH^2$}};
  \node[fbox, below=4.0mm of b0, xshift=26mm] (b1r) {{$AF \cdot AC = AH^2$}};

  \node[fbox, below=3.8mm of b1l] (b2l) {{$\triangle AEH \backsim \triangle AHB$ (g-g)}};
  \node[fbox, below=3.8mm of b1r] (b2r) {{$\triangle AFH \backsim \triangle AHC$ (g-g)}};

  \node[fbox, below=3.8mm of b2l] (b3l) {{$\widehat{{BAH}}$ chung;\\[-1pt]$\widehat{{AEH}}=\widehat{{AHB}}=90^\circ$}};
  \node[fbox, below=3.8mm of b2r] (b3r) {{$\widehat{{CAH}}$ chung;\\[-1pt]$\widehat{{AFH}}=\widehat{{AHC}}=90^\circ$}};

  \draw[farr] (b1l.north) -- ($(b0.south)+(-1.1,0)$);
  \draw[farr] (b1r.north) -- ($(b0.south)+(1.1,0)$);
  \draw[farr] (b2l.north) -- (b1l.south);
  \draw[farr] (b2r.north) -- (b1r.south);
  \draw[farr] (b3l.north) -- (b2l.south);
  \draw[farr] (b3r.north) -- (b2r.south);
\end{{tikzpicture}}
\end{{center}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.36\linewidth}}
\centering
{p10_fig1}
\end{{minipage}}""",
        "page2_body": rf"""\noindent
\begin{{minipage}}[c]{{0.61\linewidth}}
\centering
\begin{{tikzpicture}}[node distance=4.6mm and 2.5mm]
  \node[fgoal] (c0) {{$AM \perp EF$}};
  \node[fbox, below=of c0] (c1) {{Gọi $N = AM \cap EF$: \; $\widehat{{ANF}} = 90^\circ$}};
  \node[fbox, below=of c1] (c2) {{$\widehat{{AFE}} + \widehat{{MAC}} = 90^\circ$}};

  \node[fbox, below=5.0mm of c2] (c3m) {{$\widehat{{HAC}} + \widehat{{ACB}} = 90^\circ$\\[-1pt]{{\scriptsize ($\triangle AHC$ vuông tại $H$)}}}};
  \node[fbox, left=3.2mm of c3m] (c3l) {{$\widehat{{AFE}} = \widehat{{HAC}}$}};
  \node[fbox, right=3.2mm of c3m] (c3r) {{$\widehat{{MAC}} = \widehat{{ACB}}$}};

  \node[fbox, below=4.8mm of c3l] (c4l) {{$\triangle KAF$ cân tại $K$\\[-1pt]{{\scriptsize ($AEHF$ là HCN $\Rightarrow KA=KF$)}}}};
  \node[fbox, below=4.8mm of c3r] (c4r) {{$\triangle MAC$ cân tại $M$\\[-1pt]{{\scriptsize (trung tuyến $AM = MC = \frac{{BC}}{{2}}$)}}}};

  \draw[farr] (c1.north) -- (c0.south);
  \draw[farr] (c2.north) -- (c1.south);
  \draw[farr] (c3l.north) -- ($(c2.south)+(-1.4,0)$);
  \draw[farr] (c3m.north) -- (c2.south);
  \draw[farr] (c3r.north) -- ($(c2.south)+(1.4,0)$);
  \draw[farr] (c4l.north) -- (c3l.south);
  \draw[farr] (c4r.north) -- (c3r.south);
\end{{tikzpicture}}
\end{{minipage}}%
\hfill
\begin{{minipage}}[c]{{0.37\linewidth}}
\centering
{p10_fig2}
\end{{minipage}}"""
    })

    return problems


def compile_tex(tex_path: Path):
    cmd = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name]
    res = subprocess.run(cmd, cwd=tex_path.parent, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        print(f"COMPILE ERROR in {tex_path.name}:")
        print("\n".join(res.stdout.splitlines()[-30:]))
        return False
    return True


def count_pdf_pages(pdf_path: Path):
    try:
        import pypdf
        return len(pypdf.PdfReader(str(pdf_path)).pages)
    except Exception:
        import fitz
        return len(fitz.open(str(pdf_path)))


def main():
    probs = get_all_problems()

    # 1. Sinh và biên dịch 10 file lẻ
    combined_chunks = []
    ok_all = True
    for idx, p in enumerate(probs):
        pid = f"{p['id']:02d}"
        tex_path = OUT_DIR / f"Vo_So_Do_Tu_Duy_Bai_Hinh_{pid}.tex"
        tex_content = PREAMBLE + build_problem_pages(p, 1, 2) + "\n\\end{document}\n"
        tex_path.write_text(tex_content, encoding="utf-8")

        ok = compile_tex(tex_path)
        pdf_path = tex_path.with_suffix(".pdf")
        pages = count_pdf_pages(pdf_path) if ok and pdf_path.exists() else -1
        status = "OK" if pages == 2 else "WARN"
        if pages != 2:
            ok_all = False
        print(f"[{status}] {pdf_path.name}: {pages} pages")

        # Ghép cho bản tổng hợp (số trang liên tục 1..20)
        p1 = 2 * idx + 1
        p2 = 2 * idx + 2
        chunk = build_problem_pages(p, p1, p2)
        if idx < len(probs) - 1:
            chunk += "\n\\newpage\n"
        combined_chunks.append(chunk)

    # 2. Sinh và biên dịch file tổng hợp trọn bộ 10 bài (20 trang)
    comb_tex = OUT_DIR / "Tong_Hop_Vo_So_Do_Tu_Duy_10_Bai_Hinh_HK1.tex"
    comb_tex.write_text(PREAMBLE + "\n".join(combined_chunks) + "\n\\end{document}\n", encoding="utf-8")
    ok_comb = compile_tex(comb_tex)
    comb_pdf = comb_tex.with_suffix(".pdf")
    comb_pages = count_pdf_pages(comb_pdf) if ok_comb and comb_pdf.exists() else -1
    print(f"[{'OK' if comb_pages == 20 else 'WARN'}] {comb_pdf.name}: {comb_pages} pages")
    if comb_pages != 20:
        ok_all = False

    print("ALL_OK:", ok_all)


if __name__ == "__main__":
    main()
