import os
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def build_tex(lines_b1=21, lines_b2=22):
    tex = r'''\documentclass[11.5pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{geometry}
\geometry{a4paper, top=1.0cm, bottom=1.0cm, left=1.1cm, right=1.1cm}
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

% Icon quyển vở & cây bút giống sách bài tập
\newcommand{\notebookicon}{%
  \begin{tikzpicture}[scale=0.38, baseline=-0.5ex]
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

% Dòng kẻ ngang chia 2 cột có vạch phân cách mảnh ở giữa (tiết kiệm giấy, trình bày gọn)
\newcommand{\dongkevoHaiCot}[1]{%
  \par\vspace{1.4mm}%
  \noindent\begin{tikzpicture}
    \foreach \i in {1,...,#1} {
      \draw[rulegray, line width=0.55pt] (0, -\i*0.65cm) -- (0.484\linewidth, -\i*0.65cm);
      \draw[rulegray, line width=0.55pt] (0.516\linewidth, -\i*0.65cm) -- (\linewidth, -\i*0.65cm);
    }
    \draw[rulegray!90, line width=0.6pt] (0.5\linewidth, -0.45cm) -- (0.5\linewidth, -#1*0.65cm - 0.05cm);
  \end{tikzpicture}\par%
}

% Style chung cho các ô sơ đồ phân tích đi lên
\tikzset{
  fbox/.style={
    rectangle,
    draw=boxborder,
    line width=0.65pt,
    fill=white,
    rounded corners=1.2pt,
    inner xsep=6pt,
    inner ysep=4.2pt,
    align=center,
    font=\small
  },
  fgoal/.style={
    fbox,
    draw=booknavy,
    line width=0.95pt,
    fill=softbg,
    font=\small\bfseries
  },
  faux/.style={
    fbox,
    draw=auxblue,
    dashed,
    line width=0.75pt,
    fill=blue!4,
    font=\small
  },
  farr/.style={
    -{Stealth[length=2.3mm, width=1.6mm]},
    draw=bookred,
    line width=0.75pt
  }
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

% =============================================================================
% TRANG 1: ĐỀ BÀI + HÌNH VẼ & SƠ ĐỒ TƯ DUY Ý b1) + TRÌNH BÀY 2 CỘT
% =============================================================================
\noindent
\begin{tikzpicture}
  \node[anchor=west, inner sep=0pt, font=\footnotesize\bfseries\color{bookred!85!black}] at (0,0) {CHUYÊN ĐỀ HÌNH HỌC 9+ \;\textbullet\; PHƯƠNG PHÁP SƠ ĐỒ PHÂN TÍCH ĐI LÊN};
  \node[anchor=east, inner sep=0pt, font=\bfseries\color{bookred}] at (\linewidth,0) {\Large\textbf{+}};
  \draw[bookred!60, line width=0.7pt] (0,-0.25) -- (\linewidth,-0.25);
\end{tikzpicture}

\vspace{2.5mm}

% Khung đề bài
\begin{tcolorbox}[
  colback=softbg,
  colframe=booknavy!55,
  boxrule=0.65pt,
  arc=2pt,
  left=8pt, right=8pt, top=6pt, bottom=6pt
]
\textbf{\color{booknavy}BÀI HÌNH 01.} Cho tam giác $ABC$ vuông tại $A$. Vẽ đường tròn tâm $C$, bán kính $CA$. Từ điểm $B$ kẻ tiếp tuyến $BM$ với đường tròn $(C; CA)$ ($M$ là tiếp điểm, $M$ và $A$ nằm khác phía đối với đường thẳng $BC$).\\
\textbf{a)} Chứng minh tứ giác $ACMB$ nội tiếp một đường tròn.\\
\textbf{b)} Lấy điểm $N$ thuộc đoạn thẳng $AB$ ($N \ne A, N \ne B$). Lấy điểm $P$ thuộc tia đối của tia $MB$ sao cho $MP = AN$.\\
\hspace*{5mm}\textbf{1)} Chứng minh tam giác $CPN$ là tam giác cân tại $C$. \hspace*{6mm} \textbf{2)} Chứng minh đường thẳng $AM$ đi qua trung điểm của đoạn thẳng $NP$.
\end{tcolorbox}

\vspace{4.0mm}

% ========================== MỤC b1) ==========================
\noindent\textbf{\color{booknavy}b1) Chứng minh tam giác $CPN$ là tam giác cân tại $C$.}
\vspace{3.0mm}

\noindent
\begin{minipage}[c]{0.60\linewidth}
\centering
\begin{tikzpicture}[node distance=5.8mm and 4.0mm]
  \node[fgoal] (b0) {$\triangle CPN$ cân tại $C$};
  \node[fbox, below=of b0] (b1) {$CN = CP$};
  \node[fbox, below=of b1] (b2) {$\triangle CAN = \triangle CMP$ (c-g-c)};

  \node[fbox, below=6.2mm of b2] (b3m) {$\widehat{CAN} = \widehat{CMP} = 90^\circ$};
  \node[fbox, left=3.8mm of b3m] (b3l) {$CA = CM$\\[-0.5pt]{\scriptsize (bán kính)}};
  \node[fbox, right=3.8mm of b3m] (b3r) {$AN = MP$\\[-0.5pt]{\scriptsize (giả thiết)}};

  \node[fbox, below=5.5mm of b3m] (b4m) {$\widehat{CMP} = 180^\circ - \widehat{CMB} = 90^\circ$};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2.north) -- (b1.south);
  \draw[farr] (b3l.north) -- ($(b2.south)+(-1.5,0)$);
  \draw[farr] (b3m.north) -- (b2.south);
  \draw[farr] (b3r.north) -- ($(b2.south)+(1.5,0)$);
  \draw[farr] (b4m.north) -- (b3m.south);
\end{tikzpicture}
\end{minipage}%
\hfill
\begin{minipage}[c]{0.38\linewidth}
\centering
\begin{tikzpicture}[scale=1.18, font=\small]
  \coordinate (C) at (0,0);
  \coordinate (A) at (0,1.5);
  \coordinate (B) at (2.5,1.5);
  \coordinate (M) at (1.324,-0.706);
  \coordinate (N) at (1.0,1.5);
  \coordinate (P) at (0.853,-1.588);

  \draw[black!85, line width=0.7pt] (C) circle (1.5);
  \draw[black, line width=0.65pt] (C) -- (A) -- (B) -- (C);
  \draw[black, line width=0.65pt] (B) -- (P);
  \draw[black, line width=0.65pt] (C) -- (M);
  \draw[auxblue, line width=0.85pt] (C) -- (N) -- (P) -- cycle;

  % Ký hiệu góc vuông tại A và M
  \draw[black!75, line width=0.55pt] ($(A)+(0,-0.2)$) -- ($(A)+(0.2,-0.2)$) -- ($(A)+(0.2,0)$);
  \pic[draw=black!75, angle radius=2.1mm, line width=0.55pt] {right angle=C--M--P};

  % Ký hiệu AN = MP bằng 1 gạch
  \draw[bookred, line width=0.75pt] ($(A)!0.5!(N)+(0,-0.08)$) -- ($(A)!0.5!(N)+(0,0.08)$);
  \draw[bookred, line width=0.75pt] ($(M)!0.5!(P)+(-0.07,0.04)$) -- ($(M)!0.5!(P)+(0.07,-0.04)$);

  \foreach \p/\pos in {C/left, A/above left, B/above right, N/above, M/right, P/below} {
    \fill (\p) circle (1.15pt);
    \node[\pos=1.5pt] at (\p) {$\p$};
  }
\end{tikzpicture}
\end{minipage}

\vspace{4.0mm}
\noindent\notebookicon\hspace{2mm}{\small\color{gray!85!black}\textit{Trình bày lời giải xuôi ý b1) (đọc sơ đồ từ dưới lên trên — chia 2 cột):}}
\dongkevoHaiCot{''' + str(lines_b1) + r'''}

\pagefooter{1}

\newpage

% =============================================================================
% TRANG 2: SƠ ĐỒ TƯ DUY, HÌNH VẼ & PHẦN TRÌNH BÀY 2 CỘT Ý b2)
% =============================================================================
\noindent
\begin{tikzpicture}
  \node[anchor=west, inner sep=0pt, font=\footnotesize\bfseries\color{bookred!85!black}] at (0,0) {CHUYÊN ĐỀ HÌNH HỌC 9+ \;\textbullet\; BÀI HÌNH 01 (TIẾP THEO)};
  \node[anchor=east, inner sep=0pt, font=\bfseries\color{bookred}] at (\linewidth,0) {\Large\textbf{+}};
  \draw[bookred!60, line width=0.7pt] (0,-0.25) -- (\linewidth,-0.25);
\end{tikzpicture}

\vspace{3.0mm}

\noindent\textbf{\color{booknavy}b2) Chứng minh đường thẳng $AM$ đi qua trung điểm của đoạn thẳng $NP$.}

\vspace{3.0mm}

\noindent
\begin{minipage}[c]{0.61\linewidth}
\centering
\begin{tikzpicture}[node distance=5.2mm and 3.5mm]
  % Tầng 1: Đích
  \node[fgoal] (n0) {$AM$ đi qua trung điểm $I$ của $NP$};

  % Tầng 2
  \node[fbox, below=of n0] (n1) {$I$ cũng là trung điểm của $KM$ \;\textit{($K \in AM$)}};

  % Tầng 3
  \node[fbox, below=of n1] (n2) {Tứ giác $NKPM$ là hình bình hành};

  % Tầng 4: 2 nhánh NK // MP và NK = MP
  \node[fbox, below=5.8mm of n2, xshift=-24mm] (n3l) {$NK \parallel MP$};
  \node[fbox, below=5.8mm of n2, xshift=24mm] (n3r) {$NK = MP$};

  % Tầng 5
  \node[faux, below=5.5mm of n3l] (n4l) {\textbf{Kẻ đường phụ:}\\[-0.5pt]$NK \parallel BM$ ($K \in AM$)};
  \node[fbox, below=5.5mm of n3r, xshift=-11mm] (n4rl) {$NK = NA$};
  \node[fbox, right=3.8mm of n4rl] (n4rr) {$NA = MP$ (gt)};

  % Tầng 6 (dưới NK = NA)
  \node[fbox, below=5.2mm of n4rl] (n5) {$\triangle ANK$ cân tại $N$};

  % Tầng 7
  \node[fbox, below=5.2mm of n5] (n6) {$\widehat{AKN} = \widehat{BMA} = \widehat{BAM}$};

  % Tầng 8 (Đáy)
  \node[fbox, below=5.5mm of n6, xshift=-19mm] (n7l) {$NK \parallel BM$\\[-0.5pt]{\scriptsize (đồng vị)}};
  \node[fbox, right=4.5mm of n7l] (n7r) {$BA = BM$\\[-0.5pt]{\scriptsize (2 tiếp tuyến cắt nhau)}};

  % Mũi tên đỏ hướng từ dưới lên trên
  \draw[farr] (n1.north) -- (n0.south);
  \draw[farr] (n2.north) -- (n1.south);

  \draw[farr] (n3l.north) -- ($(n2.south)+(-1.1,0)$);
  \draw[farr] (n3r.north) -- ($(n2.south)+(1.1,0)$);

  \draw[farr] (n4l.north) -- (n3l.south);
  \draw[farr] (n4rl.north) -- ($(n3r.south)+(-0.4,0)$);
  \draw[farr] (n4rr.north) -- ($(n3r.south)+(0.4,0)$);

  \draw[farr] (n5.north) -- (n4rl.south);
  \draw[farr] (n6.north) -- (n5.south);

  \draw[farr] (n7l.north) -- ($(n6.south)+(-0.85,0)$);
  \draw[farr] (n7r.north) -- ($(n6.south)+(0.85,0)$);
\end{tikzpicture}
\end{minipage}%
\hfill
\begin{minipage}[c]{0.37\linewidth}
\centering
\begin{tikzpicture}[scale=1.22, font=\small]
  \coordinate (C) at (0,0);
  \coordinate (A) at (0,1.5);
  \coordinate (B) at (2.5,1.5);
  \coordinate (M) at (1.324,-0.706);
  \coordinate (N) at (1.0,1.5);
  \coordinate (P) at (0.853,-1.588);
  \coordinate (I) at (0.926,-0.044);
  \coordinate (K) at (0.529,0.618);

  % Đường tròn (C; CA)
  \draw[black!85, line width=0.7pt] (C) circle (1.5);

  % Nét cơ bản
  \draw[black, line width=0.65pt] (C) -- (A) -- (B) -- (C);
  \draw[black, line width=0.65pt] (B) -- (P);
  \draw[black, line width=0.65pt] (C) -- (M);
  \draw[black!70, line width=0.55pt] (C) -- (N);
  \draw[black!70, line width=0.55pt] (C) -- (P);

  % Hình bình hành NKPM và hai đường chéo NP, AM
  \draw[booknavy, line width=0.85pt] (A) -- (M);
  \draw[booknavy, line width=0.85pt] (N) -- (P);
  \draw[auxblue, dashed, line width=0.95pt] (N) -- (K);
  \draw[auxblue, dotted, line width=0.8pt] (K) -- (P);

  % Ký hiệu góc vuông
  \draw[black!75, line width=0.55pt] ($(A)+(0,-0.2)$) -- ($(A)+(0.2,-0.2)$) -- ($(A)+(0.2,0)$);
  \pic[draw=black!75, angle radius=2.1mm, line width=0.55pt] {right angle=C--M--B};

  % Ký hiệu 1 gạch cho AN = MP = NK
  \draw[bookred, line width=0.7pt] ($(A)!0.5!(N)+(0,-0.08)$) -- ($(A)!0.5!(N)+(0,0.08)$);
  \draw[bookred, line width=0.7pt] ($(M)!0.5!(P)+(-0.07,0.04)$) -- ($(M)!0.5!(P)+(0.07,-0.04)$);
  \draw[bookred, line width=0.7pt] ($(N)!0.5!(K)+(-0.07,0.04)$) -- ($(N)!0.5!(K)+(0.07,-0.04)$);

  % Điểm & nhãn
  \foreach \p/\pos in {C/left, A/above left, B/above right, N/above, M/right, P/below} {
    \fill (\p) circle (1.15pt);
    \node[\pos=1.5pt] at (\p) {$\p$};
  }
  \fill[auxblue] (K) circle (1.3pt);
  \node[right=1.5pt, yshift=1pt, text=auxblue] at (K) {$K$};
  \fill[bookred] (I) circle (1.35pt);
  \node[right=2pt, text=bookred] at (I) {$I$};
\end{tikzpicture}

\vspace{2.5mm}
{\scriptsize\color{auxblue}\textit{Gợi ý: Kẻ đường phụ $NK \parallel BM$ (nét đứt).}}
\end{minipage}

\vspace{3.5mm}

\noindent\notebookicon\hspace{2mm}{\small\color{gray!85!black}\textit{Trình bày lời giải xuôi ý b2) (đi ngược từ đáy sơ đồ lên đỉnh — chia 2 cột):}}
\dongkevoHaiCot{''' + str(lines_b2) + r'''}

\pagefooter{2}

\end{document}
'''
    return tex

def check_margins(pdf_path):
    doc = pymupdf.open(pdf_path)
    margins = []
    for page in doc:
        pix = page.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        gray = np.mean(img, axis=2) if pix.n >= 3 else img[:,:,0]
        non_white = np.where(gray < 250)
        if len(non_white[0]) > 0:
            last_y = np.max(non_white[0])
            m = ((pix.h - last_y) / 150.0) * 25.4
            margins.append(m)
        else:
            margins.append(0.0)
    doc.close()
    return margins

def main():
    base_name = "Vo_So_Do_Tu_Duy_Bai_Hinh_01"
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")

    tex_content = build_tex(lines_b1=21, lines_b2=22)
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)

    print("Compiling pdflatex (pass 1)...")
    res1 = subprocess.run(["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"], cwd=CUR_DIR, capture_output=True, text=True, errors="replace")
    print("Compiling pdflatex (pass 2)...")
    res2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"], cwd=CUR_DIR, capture_output=True, text=True, errors="replace")

    if not os.path.exists(pdf_path):
        print("FAILED to compile!")
        print(res2.stdout[-2000:])
        return

    reader = pypdf.PdfReader(pdf_path)
    num_pages = len(reader.pages)
    margins = check_margins(pdf_path)
    print(f"Total pages: {num_pages} (Target: 2)")
    for i, m in enumerate(margins, 1):
        print(f"  Page {i} bottom margin: {m:.2f} mm")

    doc = pymupdf.open(pdf_path)
    for i in range(len(doc)):
        out_png = os.path.join(CUR_DIR, f"workbook_page_{i+1}.png")
        doc[i].get_pixmap(dpi=150).save(out_png)
        print(f"Saved {out_png}")
        if os.path.exists(BRAIN_DIR):
            shutil.copy2(out_png, os.path.join(BRAIN_DIR, f"bai_hinh_01_workbook_p{i+1}.png"))
    doc.close()

if __name__ == "__main__":
    main()
