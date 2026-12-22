import os
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def build_tex(lines_b=18, lines_c=23):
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

% Bảng màu phong cách sách bài tập tinh tế (đồng bộ Bài Hình 01 & 02)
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
    inner xsep=5.5pt,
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
\textbf{\color{booknavy}BÀI HÌNH 03.} Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$). Vẽ đường tròn $(O)$ đường kính $BC$. Đường tròn $(O)$ cắt các cạnh $AB, AC$ lần lượt tại $D$ và $E$ ($D \ne B, E \ne C$). Gọi $H$ là giao điểm của $BE$ và $CD$.\\
\textbf{a)} Chứng minh bốn điểm $A, D, H, E$ cùng nằm trên một đường tròn. Xác định vị trí tâm $I$ của đường tròn đó.\\
\textbf{b)} Chứng minh $AE \cdot AC = AB \cdot AD$ và $\triangle ADE \backsim \triangle ACB$.\\
\textbf{c)} Gọi $I$ là trung điểm của $AH$. Chứng minh $IE$ là tiếp tuyến của đường tròn $(O)$ đường kính $BC$.
\end{tcolorbox}

\vspace{3.0mm}

% ========================== MỤC b) ==========================
\noindent\textbf{\color{booknavy}b) Chứng minh $AE \cdot AC = AB \cdot AD$ và $\triangle ADE \backsim \triangle ACB$.}
\vspace{2.0mm}

\noindent
\begin{minipage}[c]{0.60\linewidth}
\centering
\begin{tikzpicture}[node distance=4.6mm and 3.5mm]
  \node[fgoal] (b0) {$\triangle ADE \backsim \triangle ACB$ (c-g-c) \;\textit{\scriptsize (chú ý thứ tự đỉnh)}};
  \node[fbox, below=of b0] (b1) {$\widehat{BAC}$ chung \; và \; $\dfrac{AD}{AC} = \dfrac{AE}{AB}$};
  \node[fgoal, below=of b1] (b2) {$AE \cdot AC = AB \cdot AD$ \;\textit{\scriptsize (Ý 1)}};
  \node[fbox, below=of b2] (b3) {$\dfrac{AE}{AD} = \dfrac{AB}{AC}$};
  \node[fbox, below=of b3] (b4) {$\triangle AEB \backsim \triangle ADC$ (g-g)};
  \node[fbox, below=of b4] (b5) {$\widehat{BAC}$ chung \; và \; $\widehat{AEB} = \widehat{ADC} = 90^\circ$\\[-0.5pt]{\scriptsize (vì $\widehat{BEC} = \widehat{BDC} = 90^\circ$ — góc nội tiếp chắn nửa $(O)$)}};

  \draw[farr] (b1.north) -- (b0.south);
  \draw[farr] (b2.north) -- (b1.south);
  \draw[farr] (b3.north) -- (b2.south);
  \draw[farr] (b4.north) -- (b3.south);
  \draw[farr] (b5.north) -- (b4.south);
\end{tikzpicture}
\end{minipage}%
\hfill
\begin{minipage}[c]{0.38\linewidth}
\centering
\begin{tikzpicture}[scale=1.15, font=\small]
  \coordinate (O) at (0,0);
  \coordinate (B) at (-1.6,0);
  \coordinate (C) at (1.6,0);
  \coordinate (A) at (-0.55,2.35);
  \coordinate (D) at (-1.067,1.192);
  \coordinate (E) at (0.142,1.594);
  \coordinate (H) at (-0.550,0.961);

  % Đường tròn (O) đường kính BC
  \draw[black!85, line width=0.7pt] (O) circle (1.6);

  % Tô nhẹ tam giác ADE
  \fill[auxblue!10] (A) -- (D) -- (E) -- cycle;

  % Tam giác ABC, đường cao BE, CD và đoạn DE
  \draw[black, line width=0.7pt] (A) -- (B) -- (C) -- cycle;
  \draw[black!75, line width=0.65pt] (B) -- (E);
  \draw[black!75, line width=0.65pt] (C) -- (D);
  \draw[auxblue, line width=0.9pt] (D) -- (E);

  % Ký hiệu góc vuông tại D và E
  \pic[draw=black!75, angle radius=2.0mm, line width=0.55pt] {right angle=A--D--C};
  \pic[draw=black!75, angle radius=2.0mm, line width=0.55pt] {right angle=A--E--B};

  % Điểm & nhãn
  \foreach \p/\pos in {A/above, B/below left, C/below right, D/above left, E/above right} {
    \fill (\p) circle (1.15pt);
    \node[\pos=1.2pt] at (\p) {$\p$};
  }
  \fill (O) circle (1.15pt);
  \node[below=1.5pt] at (O) {$O$};
  \fill (H) circle (1.15pt);
  \node[below=1.5pt] at (H) {$H$};
\end{tikzpicture}
\end{minipage}

\vspace{2.5mm}
\noindent\notebookicon\hspace{2mm}{\small\color{gray!85!black}\textit{Trình bày lời giải xuôi câu b) (đọc sơ đồ từ dưới lên trên — chia 2 cột):}}
\dongkevoHaiCot{''' + str(lines_b) + r'''}

\pagefooter{1}

\newpage

% =============================================================================
% TRANG 2: SƠ ĐỒ TƯ DUY, HÌNH VẼ & PHẦN TRÌNH BÀY 2 CỘT CÂU c)
% =============================================================================
\noindent
\begin{tikzpicture}
  \node[anchor=west, inner sep=0pt, font=\footnotesize\bfseries\color{bookred!85!black}] at (0,0) {CHUYÊN ĐỀ HÌNH HỌC 9+ \;\textbullet\; BÀI HÌNH 03 (TIẾP THEO)};
  \node[anchor=east, inner sep=0pt, font=\bfseries\color{bookred}] at (\linewidth,0) {\Large\textbf{+}};
  \draw[bookred!60, line width=0.7pt] (0,-0.25) -- (\linewidth,-0.25);
\end{tikzpicture}

\vspace{3.0mm}

\noindent\textbf{\color{booknavy}c) Gọi $I$ là trung điểm của $AH$. Chứng minh $IE$ là tiếp tuyến của đường tròn $(O)$ đường kính $BC$.}

\vspace{3.0mm}

\noindent
\begin{minipage}[c]{0.63\linewidth}
\centering
\begin{tikzpicture}[node distance=5.2mm and 3.0mm]
  % Tầng 1: Đích
  \node[fgoal] (c0) {$IE$ là tiếp tuyến của đường tròn $(O)$ tại $E$};

  % Tầng 2
  \node[fbox, below=of c0] (c1) {$IE \perp OE$ \;(tức $\widehat{IEO} = 90^\circ$) \; và \; $E \in (O)$};

  % Tầng 3
  \node[fbox, below=of c1] (c2) {$\widehat{IEA} + \widehat{OEC} = 90^\circ$\\[-0.5pt]{\scriptsize (vì $A, E, C$ thẳng hàng; $I, O$ cùng phía $AC$)}};

  % Tầng 4: 2 nhánh đối xứng tách rộng
  \node[fbox, below=5.8mm of c2, xshift=-27mm] (c3l) {$\widehat{IEA} = 90^\circ - \widehat{ACB}$};
  \node[fbox, below=5.8mm of c2, xshift=27mm] (c3r) {$\widehat{OEC} = \widehat{ACB}$};

  % Tầng 5
  \node[fbox, below=5.5mm of c3l] (c4l) {$\widehat{IEA} = \widehat{IAE} = \widehat{FAC}$\\[-0.5pt]{\scriptsize ($\triangle IAE$ cân tại $I$ do $IE = IA = \frac{AH}{2}$)}};
  \node[fbox, below=5.5mm of c3r] (c4r) {$\triangle OEC$ cân tại $O$\\[-0.5pt]{\scriptsize (vì $OE = OC = R$)}};

  % Tầng 6 (Đường phụ: kéo dài AH cắt BC tại F)
  \node[faux, below=5.5mm of c4l] (c5l) {\textbf{Kéo dài $AH$ cắt $BC$ tại $F$:}\\[-0.5pt]$AH \perp BC$ tại $F$ $\Rightarrow \triangle AFC$ vuông tại $F$};

  % Tầng 7
  \node[fbox, below=5.0mm of c5l] (c6l) {$H$ là trực tâm $\triangle ABC$ \;($BE \perp AC, CD \perp AB$)};

  % Mũi tên đỏ hướng từ dưới lên trên
  \draw[farr] (c1.north) -- (c0.south);
  \draw[farr] (c2.north) -- (c1.south);
  \draw[farr] (c3l.north) -- ($(c2.south)+(-1.4,0)$);
  \draw[farr] (c3r.north) -- ($(c2.south)+(1.4,0)$);
  \draw[farr] (c4l.north) -- (c3l.south);
  \draw[farr] (c4r.north) -- (c3r.south);
  \draw[farr] (c5l.north) -- (c4l.south);
  \draw[farr] (c6l.north) -- (c5l.south);
\end{tikzpicture}
\end{minipage}%
\hfill
\begin{minipage}[c]{0.35\linewidth}
\centering
\begin{tikzpicture}[scale=1.18, font=\small]
  \coordinate (O) at (0,0);
  \coordinate (B) at (-1.6,0);
  \coordinate (C) at (1.6,0);
  \coordinate (A) at (-0.55,2.35);
  \coordinate (D) at (-1.067,1.192);
  \coordinate (E) at (0.142,1.594);
  \coordinate (H) at (-0.550,0.961);
  \coordinate (I) at (-0.550,1.655);
  \coordinate (F) at (-0.550,0.0);

  % Đường tròn (O) đường kính BC
  \draw[black!85, line width=0.7pt] (O) circle (1.6);

  % Tam giác ABC & đường cao
  \draw[black, line width=0.7pt] (A) -- (B) -- (C) -- cycle;
  \draw[black!65, line width=0.6pt] (B) -- (E);
  \draw[black!65, line width=0.6pt] (C) -- (D);

  % Đường phụ AF (AH kéo dài vuông góc BC tại F)
  \draw[auxblue, dashed, line width=0.8pt] (A) -- (F);

  % Nổi bật tiếp tuyến IE và bán kính OE
  \draw[bookred, line width=0.95pt] (I) -- (E);
  \draw[booknavy, line width=0.85pt] (O) -- (E);

  % Ký hiệu góc vuông tại E (IEO) và tại F
  \draw[auxblue, line width=0.55pt] ($(F)+(0,0.18)$) -- ($(F)+(0.18,0.18)$) -- ($(F)+(0.18,0)$);
  \pic[draw=bookred, angle radius=2.0mm, line width=0.6pt] {right angle=I--E--O};

  % Đánh dấu góc nhọn tại E: góc IEA (xanh) và góc OEC (cam/đỏ)
  \pic[draw=auxblue, angle radius=3.5mm, line width=0.65pt] {angle=A--E--I};
  \pic[draw=amber!90!black, angle radius=3.5mm, line width=0.65pt] {angle=O--E--C};

  % Điểm & nhãn
  \foreach \p/\pos in {A/above, B/below left, C/below right, D/above left, E/above right} {
    \fill (\p) circle (1.15pt);
    \node[\pos=1.2pt] at (\p) {$\p$};
  }
  \fill (O) circle (1.15pt);
  \node[below=1.5pt] at (O) {$O$};
  \fill (H) circle (1.15pt);
  \node[below right=0.5pt and 1.5pt] at (H) {$H$};
  \fill[bookred] (I) circle (1.3pt);
  \node[left=1.5pt, text=bookred] at (I) {$I$};
  \fill[auxblue] (F) circle (1.2pt);
  \node[below=1.5pt, text=auxblue] at (F) {$F$};
\end{tikzpicture}

\vspace{2.0mm}
{\scriptsize\color{auxblue}\textit{Gợi ý: Kéo dài $AH$ cắt $BC$ tại $F$ ($AF \perp BC$).}}
\end{minipage}

\vspace{3.0mm}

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
    base_name = "Vo_So_Do_Tu_Duy_Bai_Hinh_03"
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")

    tex_content = build_tex(lines_b=20, lines_c=23)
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
            shutil.copy2(out_png, os.path.join(BRAIN_DIR, f"bai_hinh_03_workbook_p{i+1}.png"))
    doc.close()

if __name__ == "__main__":
    main()
