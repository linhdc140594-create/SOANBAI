# -*- coding: utf-8 -*-
import json
import os
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

def load_data():
    json_path = os.path.join(CUR_DIR, 'data_de_co_ban.json')
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def build_tex(data, ob1=5, ob2=6, vspace_p1="2.0mm", vspace_p2="1.6mm", vspace_item1="1.6mm", vspace_item2="0.8mm"):
    footer_text = data["footer_text"]
    codes = data["codes"]

    preamble = rf'''\documentclass[12pt,a4paper]{{article}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tabularx}}
\usepackage{{tikz}}
\usepackage{{xcolor}}
\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{{geometry}}
\usepackage{{fancyhdr}}
\usepackage[dethi]{{ex_test}}

\setlength{{\parskip}}{{0pt}}

% 4 ô Mã HS chuẩn (TLTT | 14 | 05 | 2013)
\newcommand{{\oMaHS}}{{%
  \begin{{tikzpicture}}[baseline=-0.35em]
    \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
    \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
    \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
    \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
  \end{{tikzpicture}}%
}}

% Dòng kẻ chấm mờ chuẩn viết tay
\newcommand{{\dongke}}[1]{{%
  \begingroup%
  \setlength{{\parskip}}{{0pt}}%
  \baselineskip=18.5pt%
  \vspace{{1.0mm}}%
  \foreach \i in {{1,...,#1}}{{%
    \noindent{{\color{{gray!60}}\dotfill}}\par%
  }}%
  \vspace{{0.6mm}}%
  \endgroup%
}}

\newcommand{{\oBaiTapMot}}[3][5]{{%
  \vspace{{{vspace_item1}}}%
  \noindent\textbf{{#2}} #3\par%
  \dongke{{#1}}%
}}
\newcommand{{\oBaiTapHai}}[3][6]{{%
  \vspace{{{vspace_item2}}}%
  \noindent\textbf{{#2}} #3\par%
  \dongke{{#1}}%
}}

\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{{footer_text}}}}}

\begin{{document}}
'''

    content = [preamble]
    code_list = list(codes.keys())

    for idx, c in enumerate(code_list):
        cd = codes[c]
        q1 = cd["q1"]
        q2 = cd["q2"]

        p1 = rf'''% ==================== MA DE {c} - TRANG 1/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{c} - 1}} \\
\hline
\end{{tabularx}}

\vspace{{{vspace_p1}}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|p{{3.2cm}}|X|}}
\hline
\centering\textbf{{Điểm số}} & \centering\textbf{{Lời nhận xét của thầy cô}} \tabularnewline
\rule{{0pt}}{{1.8cm}} & \tabularnewline
\hline
\end{{tabularx}}

\vspace{{{vspace_p1}}}
\noindent\textbf{{Bài 1 (5,0 điểm). Phân tích các đa thức sau thành nhân tử:}}
\vspace{{0.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTapMot[{ob1}]{{a) (0,5 điểm)}}{{{q1["a"]}}} &
\oBaiTapMot[{ob1}]{{b) (0,5 điểm)}}{{{q1["b"]}}} \\
\hline
\oBaiTapMot[{ob1}]{{c) (0,5 điểm)}}{{{q1["c"]}}} &
\oBaiTapMot[{ob1}]{{d) (0,5 điểm)}}{{{q1["d"]}}} \\
\hline
\oBaiTapMot[{ob1}]{{e) (0,5 điểm)}}{{{q1["e"]}}} &
\oBaiTapMot[{ob1}]{{f) (0,5 điểm)}}{{{q1["f"]}}} \\
\hline
\oBaiTapMot[{ob1}]{{g) (0,5 điểm)}}{{{q1["g"]}}} &
\oBaiTapMot[{ob1}]{{h) (0,5 điểm)}}{{{q1["h"]}}} \\
\hline
\oBaiTapMot[{ob1}]{{i) (0,5 điểm)}}{{{q1["i"]}}} &
\oBaiTapMot[{ob1}]{{j) (0,5 điểm)}}{{{q1["j"]}}} \\
\hline
\end{{tabularx}}

\newpage
'''
        p2 = rf'''% ==================== MA DE {c} - TRANG 2/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{c} - 2}} \\
\hline
\end{{tabularx}}

\vspace{{{vspace_p2}}}
\noindent\textbf{{Bài 2 (5,0 điểm). Rút gọn các biểu thức sau (với điều kiện các phân thức có nghĩa):}}
\vspace{{0.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTapHai[5]{{a) (0,5 điểm)}}{{{q2["a"]}}} &
\oBaiTapHai[5]{{b) (0,5 điểm)}}{{{q2["b"]}}} \\
\hline
\oBaiTapHai[{ob2}]{{c) (0,5 điểm)}}{{{q2["c"]}}} &
\oBaiTapHai[{ob2}]{{d) (0,5 điểm)}}{{{q2["d"]}}} \\
\hline
\oBaiTapHai[{ob2}]{{e) (0,5 điểm)}}{{{q2["e"]}}} &
\oBaiTapHai[{ob2}]{{f) (0,5 điểm)}}{{{q2["f"]}}} \\
\hline
\oBaiTapHai[{ob2}]{{g) (0,5 điểm)}}{{{q2["g"]}}} &
\oBaiTapHai[{ob2}]{{h) (0,5 điểm)}}{{{q2["h"]}}} \\
\hline
\oBaiTapHai[{ob2}]{{i) (0,5 điểm)}}{{{q2["i"]}}} &
\oBaiTapHai[{ob2}]{{j) (0,5 điểm)}}{{{q2["j"]}}} \\
\hline
\end{{tabularx}}
'''
        if idx < len(code_list) - 1:
            p2 += "\n\\newpage\n"

        content.append(p1)
        content.append(p2)

    content.append("\\end{document}\n")
    return "".join(content)

def measure_body_margins(pdf_path):
    doc = pymupdf.open(pdf_path)
    total = len(doc)
    margins = []
    for idx, page in enumerate(doc):
        pix = page.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        gray = np.mean(img, axis=2) if pix.n >= 3 else img[:, :, 0]
        # Exclude bottom 12 mm where centered footer sits
        cut = pix.h - int((12.0 / 25.4) * 150)
        ys = np.where(gray[:cut, :] < 250)[0]
        m = ((pix.h - ys[-1]) / 150.0) * 25.4 if len(ys) else 0.0
        margins.append(m)
    if total >= 2:
        doc[0].get_pixmap(dpi=150).save(os.path.join(CUR_DIR, "page_co_ban_1.png"))
        doc[1].get_pixmap(dpi=150).save(os.path.join(CUR_DIR, "page_co_ban_2.png"))
    doc.close()
    return total, margins

def main():
    data = load_data()
    base_name = data["base_filename"]
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")

    cfg = dict(ob1=5, ob2=6, vspace_p1="2.0mm", vspace_p2="1.6mm", vspace_item1="2.0mm", vspace_item2="0.8mm")
    tex_content = build_tex(data, **cfg)
    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(tex_content)

    for _ in (1, 2):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"], cwd=CUR_DIR, capture_output=True, text=True, errors="replace")
        if res.returncode != 0:
            print("pdflatex error:", res.stdout[-1000:])
            return

    total, margins = measure_body_margins(pdf_path)
    print(f"Config {cfg} -> Total pages: {total} (Target: 8)")
    for i, m in enumerate(margins, 1):
        print(f"  Page {i}: body bottom = {m:.2f} mm (gap above ~10mm footer = {m - 10.0:.2f} mm)")

    for ext in (".aux", ".log", ".thm"):
        p = os.path.join(CUR_DIR, f"{base_name}{ext}")
        if os.path.exists(p):
            os.remove(p)

if __name__ == "__main__":
    main()
