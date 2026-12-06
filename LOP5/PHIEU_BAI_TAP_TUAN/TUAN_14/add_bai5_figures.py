# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"
TEX_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan5.tex")

TIKZ_MACROS = r'''
% Hình vẽ Bài 5: Dạng 1 - Hình vuông có hình tròn nội tiếp (tô đậm 4 góc ngoài)
\newcommand{\hinhVuongTron}[1]{%
  \begin{tikzpicture}[scale=0.95, font=\footnotesize]
    \filldraw[fill=gray!28, draw=black, line width=0.75pt] (0,0) rectangle (3.2,3.2);
    \filldraw[fill=white, draw=black, line width=0.75pt] (1.6,1.6) circle (1.6);
    \draw[dashed, black!75, line width=0.6pt] (0,1.6) -- (3.2,1.6);
    \fill (1.6,1.6) circle (1.3pt) node[above=1.5pt] {$O$};
    \node[below=1.5pt] at (1.6,1.6) {#1};
    % Mũi tên kích thước cạnh dưới
    \draw[<->, >=stealth, line width=0.55pt] (0,-0.32) -- (3.2,-0.32);
    \draw[line width=0.45pt] (0,-0.12) -- (0,-0.44);
    \draw[line width=0.45pt] (3.2,-0.12) -- (3.2,-0.44);
    \node[below=1pt] at (1.6,-0.32) {#1};
  \end{tikzpicture}%
}

% Hình vẽ Bài 5: Dạng 2 - Hình vành khuyên đồng tâm (tô đậm phần vành khuyên)
\newcommand{\hinhVanhKhuyen}[3]{%
  \begin{tikzpicture}[scale=0.95, font=\footnotesize]
    \def\Rout{1.72}
    \pgfmathsetmacro{\Rin}{\Rout*#3}
    \filldraw[fill=gray!28, draw=black, line width=0.75pt] (0,0) circle (\Rout);
    \filldraw[fill=white, draw=black, line width=0.75pt] (0,0) circle (\Rin);
    % Bán kính trong (trái trên)
    \draw[->, >=stealth, line width=0.7pt, blue!70!black] (0,0) -- (155:\Rin);
    \node[above=1pt, sloped, font=\scriptsize\bfseries, text=blue!70!black] at (155:0.52*\Rin) {#2};
    % Bán kính ngoài (phải dưới/trên)
    \draw[->, >=stealth, line width=0.7pt, red!70!black] (0,0) -- (-22:\Rout);
    \node[above=1pt, sloped, font=\scriptsize\bfseries, text=red!70!black, fill=white, fill opacity=0.82, text opacity=1, inner sep=1pt, rounded corners=1pt] at (-22:0.58*\Rout) {#1};
    % Tâm O
    \fill (0,0) circle (1.3pt) node[below left=1.5pt] {$O$};
  \end{tikzpicture}%
}
'''

FIGURES = {
    '501': r'\hinhVuongTron{10\,\text{cm}}',
    '502': r'\hinhVuongTron{8\,\text{cm}}',
    '503': r'\hinhVanhKhuyen{6\,\text{cm}}{4\,\text{cm}}{0.667}',
    '504': r'\hinhVuongTron{12\,\text{cm}}',
    '505': r'\hinhVanhKhuyen{5\,\text{cm}}{3\,\text{cm}}{0.600}',
    '506': r'\hinhVuongTron{20\,\text{cm}}',
    '507': r'\hinhVanhKhuyen{10\,\text{cm}}{6\,\text{cm}}{0.600}',
}

def main():
    with open(TEX_PATH, "r", encoding="utf-8") as f:
        txt = f.read()

    # Insert macros into preamble if not already present
    if r'\newcommand{\hinhVuongTron}' not in txt:
        txt = txt.replace(r'\begin{document}', TIKZ_MACROS + '\n\\begin{document}', 1)

    # Split by code sections
    parts = re.split(r'(% =+\s*\n% =+ MÃ ĐỀ: \d+ =+\s*\n% =+)', txt)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        header = parts[i]
        code = re.search(r'MÃ ĐỀ:\s*(\d+)', header).group(1)
        body = parts[i + 1]

        # Replace Bài 5 block cleanly with 2-column minipage (left: đề + dòng kẻ, right: TikZ figure)
        m = re.search(r'(% BÀI 5:[^\n]*\n)\\khungBaiTap\{(.*?)\n\}', body, re.S)
        assert m, f"Bai 5 not found in {code}"
        inner = m.group(2)
        # Extract prompt line
        mp = re.search(r'(\\textbf\{Bài 5 \(1,0 điểm\)\.\}[^\n]+)', inner)
        assert mp, f"Bai 5 prompt not found in {code}"
        prompt_line = mp.group(1).strip()

        fig_cmd = FIGURES[code]
        new_b5 = (
            f"{m.group(1)}"
            "\\khungBaiTap{%\n"
            "  \\noindent\n"
            "  \\begin{minipage}[t]{0.72\\linewidth}\n"
            "    \\vspace{0pt}\n"
            f"    {prompt_line}\n"
            "    \\par\\vspace{0.4mm}%\n"
            "    \\noindent\\textit{Bài làm:}\n"
            "    \\dongke{10}\n"
            "  \\end{minipage}\\hfill\n"
            "  \\begin{minipage}[t]{0.26\\linewidth}\n"
            "    \\vspace{4mm}\\centering\n"
            f"    {fig_cmd}\n"
            "  \\end{minipage}\n"
            "}"
        )
        body = body[:m.start()] + new_b5 + body[m.end():]
        out.append(header)
        out.append(body)

    with open(TEX_PATH, "w", encoding="utf-8") as f:
        f.write("".join(out))
    print("Updated Phieu_Bai_Tap_Tuan_14_Toan5.tex with TikZ figures for all 7 codes!")

    print("Compiling pdflatex (pass 1)...")
    res1 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_14_Toan5.tex"], cwd=CUR_DIR, capture_output=True, text=True, errors="replace")
    print("Compiling pdflatex (pass 2)...")
    res2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_14_Toan5.tex"], cwd=CUR_DIR, capture_output=True, text=True, errors="replace")

    pdf_path = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan5.pdf")
    reader = pypdf.PdfReader(pdf_path)
    num_pages = len(reader.pages)
    print(f"Total PDF pages: {num_pages} (Target: 14)")

    doc = pymupdf.open(pdf_path)
    for idx, page in enumerate(doc):
        pix = page.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        gray = np.mean(img, axis=2)
        ys = np.where(gray < 250)[0]
        m_bot = ((pix.h - ys[-1]) / 150.0) * 25.4 if len(ys) else 0
        print(f"  Page {idx+1:02d}: bottom margin = {m_bot:.2f} mm")

    # Render Page 2 (Mã 501 - Hình vuông + tròn nội tiếp) and Page 6 (Mã 503 - Hình vành khuyên)
    p2_path = os.path.join(CUR_DIR, "page_2_ma501.png")
    p6_path = os.path.join(CUR_DIR, "page_2_ma503.png")
    doc[1].get_pixmap(dpi=150).save(p2_path)
    doc[5].get_pixmap(dpi=150).save(p6_path)
    # Also refresh page_2.png
    doc[1].get_pixmap(dpi=150).save(os.path.join(CUR_DIR, "page_2.png"))
    if os.path.exists(BRAIN_DIR):
        shutil.copy2(p2_path, os.path.join(BRAIN_DIR, "lop5_tuan14_bai5_vuong_tron.png"))
        shutil.copy2(p6_path, os.path.join(BRAIN_DIR, "lop5_tuan14_bai5_vanh_khuyen.png"))
    doc.close()
    print(f"Exported previews: {p2_path} and {p6_path}")

if __name__ == "__main__":
    main()
