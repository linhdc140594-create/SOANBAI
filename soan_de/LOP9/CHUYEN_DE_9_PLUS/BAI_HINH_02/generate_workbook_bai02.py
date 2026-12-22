import os
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def build_tex(lines_b=19, lines_c=23):
    tex = r'''\documentclass[11.5pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{geometry}
\geometry{a4paper, top=1.0cm, bottom=1.0cm, left=1.1cm, right=1.1cm}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{calc, positioning, arrows.meta, angles, quotes}
\usepackage{tabularx}
\usepackage{tcolorbox}
\tcbuselibrary{skins}

\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}

% Bảng màu phong cách sách bài tập tinh tế (đồng bộ Bài Hình 01)
\definecolor{bookred}{RGB}{198, 56, 56}
\definecolor{booknavy}{RGB}{32, 58, 92}
\definecolor{boxborder}{RGB}{115, 125, 138}
\definecolor{auxblue}{RGB}{24, 96, 168}
\definecolor{rulegray}{RGB}{185, 192, 200}
\definecolor{softbg}{RGB}{247, 249, 252}
\definecolor{amber}{RGB}{235, 165, 35}

% Icon quyển vở & cây bút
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

% Dòng kẻ ngang chia 2 cột có vạch phân cách mảnh ở giữa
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
    inner xsep=5.2pt,
    inner ysep=3.8pt,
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
% TRANG 1: ĐỀ BÀI + SƠ ĐỒ TƯ DUY & HÌNH VẼ CÂU b) + TRÌNH BÀY 2 CỘT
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
\textbf{\color{booknavy}BÀI HÌNH 02.} Cho đường tròn $(O)$, bán kính $R$ ($R > 0$) và dây cung $BC$ cố định. Một điểm $A$ chuyển động trên cung lớn $BC$ sao cho tam giác $ABC$ có ba góc nhọn. Kẻ các đường cao $AD, BE$ của tam giác $ABC$ cắt nhau tại $H$.\\
\textbf{a)} Chứng minh rằng tứ giác $DHEC$ nội tiếp một đường tròn.\\
\textbf{b)} Kẻ đường kính $AM$ của đường tròn $(O)$ và $OI$ vuông góc với $BC$ tại $I$. Chứng minh rằng $I$ là trung điểm của $HM$.\\
\textbf{c)} Khi $BC$ cố định, xác định vị trí của $A$ trên đường tròn $(O)$ để tích $DH \cdot DA$ đạt giá trị lớn nhất.
\end{tcolorbox}

\vspace{3.5mm}

% ========================== MỤC b) ==========================
\noindent\textbf{\color{booknavy}b) Chứng minh rằng $I$ là trung điểm của $HM$.}
\vspace{2.5mm}

\noindent
\begin{minipage}[c]{0.62\linewidth}
\centering
\begin{tikzpicture}[node distance=5.2mm and 3.0mm]
  % Tầng 1: Đích
  \node[fgoal] (b0) {$I$ là trung điểm của $HM$};

  % Tầng 2: 2 nhánh (Hình bình hành BHCM & I là trung điểm BC)
  \node[fbox, below=5.8mm of b0, xshift=-21mm] (b1l) {$BHCM$ là hình bình hành};
  \node[fbox, right=5.0mm of b1l] (b1r) {$I$ là trung điểm $BC$};

  % Tầng 3
  \node[fbox, below=5.5mm of b1l, xshift=-16mm] (b2ll) {$BH \parallel MC$};
  \node[fbox, right=4.0mm of b2ll] (b2lr) {$CH \parallel MB$};
  \node[fbox, below=5.5mm of b1r] (b2r) {$\triangle OBC$ cân tại $O$\\[-0.5pt]{\scriptsize ($OB=OC=R, OI \perp BC$)}};

  % Tầng 4
  \node[fbox, below=5.5mm of b2ll] (b3ll) {$BH \perp AC$\\$MC \perp AC$};
  \node[fbox, below=5.5mm of b2lr] (b3lr) {$CH \perp AB$\\$MB \perp AB$};

  % Tầng 5 (Đáy - giả thiết)
  \node[fbox, below=5.2mm of b3ll, xshift=16mm] (b4) {$\widehat{ACM} = \widehat{ABM} = 90^\circ$ {\scriptsize (nội tiếp chắn nửa $(O)$)}\\[-0.5pt]và $H$ là trực tâm $\triangle ABC$};

  % Mũi tên đỏ hướng từ dưới lên trên
  \draw[farr] (b1l.north) -- ($(b0.south)+(-0.6,0)$);
  \draw[farr] (b1r.north) -- ($(b0.south)+(0.6,0)$);

  \draw[farr] (b2ll.north) -- ($(b1l.south)+(-0.7,0)$);
  \draw[farr] (b2lr.north) -- ($(b1l.south)+(0.7,0)$);
  \draw[farr] (b2r.north) -- (b1r.south);

  \draw[farr] (b3ll.north) -- (b2ll.south);
  \draw[farr] (b3lr.north) -- (b2lr.south);

  \draw[farr] ($(b4.north)+(-1.4,0)$) -- (b3ll.south);
  \draw[farr] ($(b4.north)+(1.4,0)$) -- (b3lr.south);
\end{tikzpicture}
\end{minipage}%
\hfill
\begin{minipage}[c]{0.36\linewidth}
\centering
\begin{tikzpicture}[scale=1.22, font=\small]
  \coordinate (O) at (0,0);
  \coordinate (A) at (-0.676,1.450);
  \coordinate (B) at (-1.462,-0.650);
  \coordinate (C) at (1.462,-0.650);
  \coordinate (H) at (-0.676,0.150);
  \coordinate (D) at (-0.676,-0.650);
  \coordinate (E) at (-0.026,0.812);
  \coordinate (M) at (0.676,-1.450);
  \coordinate (I) at (0,-0.650);

  % Đường tròn (O)
  \draw[black!85, line width=0.7pt] (O) circle (1.6);

  % Tam giác ABC & đường cao
  \draw[black, line width=0.7pt] (A) -- (B) -- (C) -- cycle;
  \draw[black!75, line width=0.6pt] (A) -- (D);
  \draw[black!75, line width=0.6pt] (B) -- (E);
  \draw[black!75, line width=0.6pt] (A) -- (M);
  \draw[black!75, line width=0.6pt] (O) -- (I);

  % Nổi bật hình bình hành BHCM và đường chéo HM
  \draw[auxblue, line width=0.85pt] (B) -- (H) -- (C) -- (M) -- cycle;
  \draw[bookred, dashed, line width=0.8pt] (H) -- (M);

  % Ký hiệu góc vuông tại D, E, I
  \draw[black!75, line width=0.55pt] ($(D)+(0,0.18)$) -- ($(D)+(0.18,0.18)$) -- ($(D)+(0.18,0)$);
  \draw[black!75, line width=0.55pt] ($(I)+(0,0.18)$) -- ($(I)+(0.18,0.18)$) -- ($(I)+(0.18,0)$);
  \pic[draw=black!75, angle radius=2.0mm, line width=0.55pt] {right angle=B--E--C};

  % Điểm & nhãn
  \foreach \p/\pos in {A/above left, B/left, C/right, M/below right, E/above right} {
    \fill (\p) circle (1.15pt);
    \node[\pos=1.2pt] at (\p) {$\p$};
  }
  \fill (O) circle (1.15pt);
  \node[right=1.5pt, yshift=2pt] at (O) {$O$};
  \fill (H) circle (1.15pt);
  \node[above left=0.5pt and 1.5pt] at (H) {$H$};
  \fill (D) circle (1.15pt);
  \node[below=1.5pt] at (D) {$D$};
  \fill[bookred] (I) circle (1.3pt);
  \node[below left=1pt and 0.5pt, text=bookred] at (I) {$I$};
\end{tikzpicture}
\end{minipage}

\vspace{3.0mm}
\noindent\notebookicon\hspace{2mm}{\small\color{gray!85!black}\textit{Trình bày lời giải xuôi câu b) (đọc sơ đồ từ dưới lên trên — chia 2 cột):}}
\dongkevoHaiCot{''' + str(lines_b) + r'''}

\pagefooter{1}

\newpage

% =============================================================================
% TRANG 2: SƠ ĐỒ TƯ DUY, HÌNH VẼ & PHẦN TRÌNH BÀY 2 CỘT CÂU c)
% =============================================================================
\noindent
\begin{tikzpicture}
  \node[anchor=west, inner sep=0pt, font=\footnotesize\bfseries\color{bookred!85!black}] at (0,0) {CHUYÊN ĐỀ HÌNH HỌC 9+ \;\textbullet\; BÀI HÌNH 02 (TIẾP THEO)};
  \node[anchor=east, inner sep=0pt, font=\bfseries\color{bookred}] at (\linewidth,0) {\Large\textbf{+}};
  \draw[bookred!60, line width=0.7pt] (0,-0.25) -- (\linewidth,-0.25);
\end{tikzpicture}

\vspace{3.0mm}

\noindent\textbf{\color{booknavy}c) Xác định vị trí của $A$ trên đường tròn $(O)$ để tích $DH \cdot DA$ đạt giá trị lớn nhất.}

\vspace{3.0mm}

\noindent
\begin{minipage}[c]{0.64\linewidth}
\centering
\begin{tikzpicture}[node distance=5.2mm and 3.0mm]
  % Tầng 1: Đích
  \node[fgoal] (c0) {$\max(DH \cdot DA) = \dfrac{BC^2}{4}$ khi $A$ chính giữa cung lớn $BC$};

  % Tầng 2: 2 nhánh tách rộng hoàn toàn không chạm nhau
  \node[fbox, below=6.0mm of c0, xshift=-32mm] (c1l) {$DH \cdot DA = DB \cdot DC$};
  \node[faux, below=6.0mm of c0, xshift=28mm] (c1r) {$DB \cdot DC \le \dfrac{BC^2}{4}$\\[-0.5pt]{\scriptsize (Dấu ``$=$'' $\Leftrightarrow DB = DC$)}};

  % Nhánh trái (Chuyển đổi tích bằng tam giác đồng dạng trực tiếp)
  \node[fbox, below=5.2mm of c1l] (c2l) {$\dfrac{DH}{DC} = \dfrac{DB}{DA}$};
  \node[fbox, below=5.2mm of c2l] (c3l) {$\triangle DBH \backsim \triangle DAC$ (g-g)};
  \node[fbox, below=5.2mm of c3l] (c4l) {$\widehat{BDH} = \widehat{ADC} = 90^\circ$\\$\widehat{DBH} = \widehat{DAC}$ {\scriptsize (cùng phụ $\widehat{ACB}$)}};

  % Nhánh phải (BĐT hằng đẳng thức & điều kiện dấu bằng)
  \node[fbox, below=5.5mm of c1r] (c2r) {$4DB\cdot DC = BC^2 - (DB-DC)^2 \le BC^2$\\[-0.5pt]{\scriptsize (vì $DB + DC = BC$ và $(DB-DC)^2 \ge 0$)}};
  \node[fbox, below=5.5mm of c2r] (c3r) {Dấu ``$=$'' $\Leftrightarrow DB = DC \Leftrightarrow D \equiv I$\\[-0.5pt]$\Leftrightarrow AB = AC$ {\scriptsize ($\triangle ABC$ cân, 3 góc nhọn)}};

  % Mũi tên đỏ hướng từ dưới lên trên
  \draw[farr] (c1l.north) -- ($(c0.south)+(-1.6,0)$);
  \draw[farr] (c1r.north) -- ($(c0.south)+(1.6,0)$);

  \draw[farr] (c2l.north) -- (c1l.south);
  \draw[farr] (c3l.north) -- (c2l.south);
  \draw[farr] (c4l.north) -- (c3l.south);

  \draw[farr] (c2r.north) -- (c1r.south);
  \draw[farr] (c3r.north) -- (c2r.south);
\end{tikzpicture}
\end{minipage}%
\hfill
\begin{minipage}[c]{0.34\linewidth}
\centering
\begin{tikzpicture}[scale=1.12, font=\small]
  \coordinate (O) at (0,0);
  \coordinate (A) at (-0.676,1.450);
  \coordinate (B) at (-1.462,-0.650);
  \coordinate (C) at (1.462,-0.650);
  \coordinate (H) at (-0.676,0.150);
  \coordinate (D) at (-0.676,-0.650);
  \coordinate (E) at (-0.026,0.812);
  \coordinate (I) at (0,-0.650);

  % Tô nhẹ tam giác đồng dạng DBH
  \fill[auxblue!12] (D) -- (B) -- (H) -- cycle;

  % Đường tròn (O)
  \draw[black!85, line width=0.7pt] (O) circle (1.6);

  % Tam giác ABC & đường cao
  \draw[black, line width=0.7pt] (A) -- (B) -- (C) -- cycle;
  \draw[auxblue, line width=0.9pt] (A) -- (D);
  \draw[black!75, line width=0.65pt] (B) -- (E);
  \draw[black!60, dashed, line width=0.6pt] (O) -- (I);
  \draw[bookred, line width=0.95pt] (B) -- (C);

  % Ký hiệu góc vuông tại D, E
  \draw[black!75, line width=0.55pt] ($(D)+(0,0.18)$) -- ($(D)+(0.18,0.18)$) -- ($(D)+(0.18,0)$);
  \pic[draw=black!75, angle radius=2.0mm, line width=0.55pt] {right angle=B--E--C};

  % Đánh dấu 2 góc bằng nhau: góc DBH và góc DAC (cùng phụ góc ACB)
  \pic[draw=bookred, angle radius=4.2mm, line width=0.7pt] {angle=D--B--H};
  \pic[draw=bookred, angle radius=4.2mm, line width=0.7pt] {angle=D--A--C};

  % Điểm & nhãn
  \foreach \p/\pos in {A/above left, B/left, C/right, E/above right} {
    \fill (\p) circle (1.15pt);
    \node[\pos=1.2pt] at (\p) {$\p$};
  }
  \fill (O) circle (1.15pt);
  \node[right=1.5pt, yshift=1pt] at (O) {$O$};
  \fill (H) circle (1.15pt);
  \node[left=2pt, yshift=3pt] at (H) {$H$};
  \fill[auxblue] (D) circle (1.25pt);
  \node[below=1.5pt, text=auxblue] at (D) {$D$};
  \fill (I) circle (1.15pt);
  \node[below=1.5pt] at (I) {$I$};
\end{tikzpicture}

\vspace{2.0mm}
{\scriptsize\color{auxblue}\textit{Gợi ý: $\widehat{DBH} = \widehat{DAC}$ (cùng phụ $\widehat{ACB}$).}}
\end{minipage}

\vspace{3.5mm}

\noindent\notebookicon\hspace{2mm}{\small\color{gray!85!black}\textit{Trình bày lời giải xuôi câu c) (đi ngược từ đáy sơ đồ lên đỉnh — chia 2 cột):}}
\dongkevoHaiCot{''' + str(lines_c) + r'''}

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
    base_name = "Vo_So_Do_Tu_Duy_Bai_Hinh_02"
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")

    tex_content = build_tex(lines_b=21, lines_c=26)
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
            shutil.copy2(out_png, os.path.join(BRAIN_DIR, f"bai_hinh_02_workbook_p{i+1}.png"))
    doc.close()

if __name__ == "__main__":
    main()
