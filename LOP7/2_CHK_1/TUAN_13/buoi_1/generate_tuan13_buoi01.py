import json
import os
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np
from PIL import Image

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def load_data():
    json_path = os.path.join(CUR_DIR, 'data_de.json')
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def make_tikz(code):
    if code == "101":
        return r'''\begin{tikzpicture}[scale=0.88, line cap=round, line join=round, font=\footnotesize]
  \coordinate (A) at (0, 2.3);
  \coordinate (B) at (-1.5, 0);
  \coordinate (C) at (1.5, 0);
  \coordinate (D) at (0, 0);
  \coordinate (E) at (-0.88, 0.95);
  \coordinate (F) at (0.88, 0.95);
  \draw[thick] (A) -- (B) -- (C) -- cycle;
  \draw[dashed] (A) -- (D);
  \draw (D) -- (E);
  \draw (D) -- (F);
  \fill (A) circle (1.2pt) node[above] {$A$};
  \fill (B) circle (1.2pt) node[below left=-1pt] {$B$};
  \fill (C) circle (1.2pt) node[below right=-1pt] {$C$};
  \fill (D) circle (1.2pt) node[below] {$D$};
  \fill (E) circle (1.2pt) node[left] {$E$};
  \fill (F) circle (1.2pt) node[right] {$F$};
\end{tikzpicture}'''
    elif code == "102":
        return r'''\begin{tikzpicture}[scale=0.88, line cap=round, line join=round, font=\footnotesize]
  \coordinate (M) at (0, 2.3);
  \coordinate (N) at (-1.5, 0);
  \coordinate (P) at (1.5, 0);
  \coordinate (I) at (0, 0);
  \coordinate (E) at (-0.88, 0.95);
  \coordinate (F) at (0.88, 0.95);
  \draw[thick] (M) -- (N) -- (P) -- cycle;
  \draw[dashed] (M) -- (I);
  \draw (I) -- (E);
  \draw (I) -- (F);
  \fill (M) circle (1.2pt) node[above] {$M$};
  \fill (N) circle (1.2pt) node[below left=-1pt] {$N$};
  \fill (P) circle (1.2pt) node[below right=-1pt] {$P$};
  \fill (I) circle (1.2pt) node[below] {$I$};
  \fill (E) circle (1.2pt) node[left] {$E$};
  \fill (F) circle (1.2pt) node[right] {$F$};
\end{tikzpicture}'''
    elif code == "103":
        return r'''\begin{tikzpicture}[scale=0.88, line cap=round, line join=round, font=\footnotesize]
  \coordinate (D) at (0, 2.3);
  \coordinate (E) at (-1.5, 0);
  \coordinate (F) at (1.5, 0);
  \coordinate (M) at (0, 0);
  \coordinate (H) at (-0.88, 0.95);
  \coordinate (K) at (0.88, 0.95);
  \draw[thick] (D) -- (E) -- (F) -- cycle;
  \draw[dashed] (D) -- (M);
  \draw (M) -- (H);
  \draw (M) -- (K);
  \fill (D) circle (1.2pt) node[above] {$D$};
  \fill (E) circle (1.2pt) node[below left=-1pt] {$E$};
  \fill (F) circle (1.2pt) node[below right=-1pt] {$F$};
  \fill (M) circle (1.2pt) node[below] {$M$};
  \fill (H) circle (1.2pt) node[left] {$H$};
  \fill (K) circle (1.2pt) node[right] {$K$};
\end{tikzpicture}'''
    else:  # 104
        return r'''\begin{tikzpicture}[scale=0.88, line cap=round, line join=round, font=\footnotesize]
  \coordinate (H) at (0, 2.3);
  \coordinate (I) at (-1.5, 0);
  \coordinate (K) at (1.5, 0);
  \coordinate (O) at (0, 0);
  \coordinate (P) at (-0.88, 0.95);
  \coordinate (Q) at (0.88, 0.95);
  \draw[thick] (H) -- (I) -- (K) -- cycle;
  \draw[dashed] (H) -- (O);
  \draw (O) -- (P);
  \draw (O) -- (Q);
  \fill (H) circle (1.2pt) node[above] {$H$};
  \fill (I) circle (1.2pt) node[below left=-1pt] {$I$};
  \fill (K) circle (1.2pt) node[below right=-1pt] {$K$};
  \fill (O) circle (1.2pt) node[below] {$O$};
  \fill (P) circle (1.2pt) node[left] {$P$};
  \fill (Q) circle (1.2pt) node[right] {$Q$};
\end{tikzpicture}'''

def format_math(expr):
    expr = expr.strip()
    if expr.startswith('$') and expr.endswith('$'):
        return expr
    return f"${expr}$"

def build_tex(data, vspace_short="1.5mm", v_box1="1.5mm", v_box2="1.5mm", v_c11="1.5mm", ob11=5, ob12=5, dk13=10, dk14=6):
    t_p1 = data["title_p1"]
    t_p2 = data["title_p2"]
    codes = data["codes"]
    
    preamble = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=0.6cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage[dethi]{ex_test}

\SAOPTN{widthSA=2.6,heightSA=0.62}
\setlength{\parskip}{0pt}

% Dòng kẻ chấm mờ chuẩn viết tay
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

% Khu vực bài làm chia 2 cột có vách ngăn mờ ở giữa
\newcommand{\dongkeHaiCot}[1]{%
  \par\vspace{0.5mm}%
  \noindent%
  \begin{minipage}[t]{0.485\linewidth}%
    \dongke{#1}%
  \end{minipage}%
  \hfill%
  {\color{gray!60}\vrule}%
  \hfill%
  \begin{minipage}[t]{0.485\linewidth}%
    \dongke{#1}%
  \end{minipage}%
}

% Định nghĩa ô bài tập tự luận trong bảng
\newcommand{\oBaiTap}[3][5]{%
  \vspace{1.0mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\begin{document}
\pagestyle{empty}
'''
    content = [preamble]
    code_list = list(codes.keys())
    
    for idx, c in enumerate(code_list):
        cd = codes[c]
        
        # --- TRANG 1 ---
        p1 = f'''% =============================================================================
% ========================= MA DE {c} - MAT TRUOC (TRANG 1/2) =============
% =============================================================================
\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|c|}}
\\hline
\\textbf{{{t_p1}}} & \\textbf{{Mã đề: {c} - Trang 1/2}} \\\\
\\hline
\\end{{tabularx}}

\\vspace{{{v_box1}}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|p{{3.2cm}}|X|}}
\\hline
\\centering\\textbf{{ĐIỂM SỐ}} & \\centering\\textbf{{LỜI NHẬN XÉT CỦA THẦY CÔ}} \\tabularnewline
\\hline
\\rule{{0pt}}{{1.8cm}} & \\tabularnewline
\\hline
\\end{{tabularx}}

\\vspace{{{v_box2}}}
'''
        # 10 câu trả lời ngắn
        for i, q in enumerate(cd["short"], 1):
            p1 += f"\\noindent\\textbf{{Câu {i} (0,25 điểm).}} {q[0]} \\shortans{{{q[1]}}}\\par\\vspace{{{vspace_short}}}\n"
            
        # Câu 11
        q11 = cd["q11"]
        p1 += f'''\\vspace{{{v_c11}}}
\\noindent\\textbf{{Câu 11 (3,0 điểm). Thực hiện phép tính (hợp lý nếu có thể):}}
\\vspace{{0.5mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|X|}}
\\hline
\\oBaiTap[{ob11}]{{a) (0,5 điểm)}}{{{format_math(q11["a"])}}} & 
\\oBaiTap[{ob11}]{{b) (0,5 điểm)}}{{{format_math(q11["b"])}}} \\\\
\\hline
\\oBaiTap[{ob11}]{{c) (0,5 điểm)}}{{{format_math(q11["c"])}}} & 
\\oBaiTap[{ob11}]{{d) (0,5 điểm)}}{{{format_math(q11["d"])}}} \\\\
\\hline
\\oBaiTap[{ob11}]{{e) (0,5 điểm)}}{{{format_math(q11["e"])}}} & 
\\oBaiTap[{ob11}]{{f) (0,5 điểm)}}{{{format_math(q11["f"])}}} \\\\
\\hline
\\end{{tabularx}}

\\newpage
'''
        # --- TRANG 2 ---
        q12 = cd["q12"]
        q13 = cd["q13"]
        q14 = cd["q14"]
        tikz_code = make_tikz(c)
        
        p2 = f'''% =============================================================================
% ========================= MA DE {c} - MAT SAU (TRANG 2/2) ==============
% =============================================================================
\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|}}
\\hline
\\centering\\textbf{{{t_p2} | Mã đề: {c} - Trang 2/2}} \\\\
\\hline
\\end{{tabularx}}

\\vspace{{1.2mm}}

\\noindent\\textbf{{Câu 12 (2,0 điểm). Tìm số hữu tỉ $x$, biết:}}
\\vspace{{0.5mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|X|}}
\\hline
\\oBaiTap[{ob12}]{{a) (0,5 điểm)}}{{{format_math(q12["a"])}}} & 
\\oBaiTap[{ob12}]{{b) (0,5 điểm)}}{{{format_math(q12["b"])}}} \\\\
\\hline
\\oBaiTap[{ob12}]{{c) (0,5 điểm)}}{{{format_math(q12["c"])}}} & 
\\oBaiTap[{ob12}]{{d) (0,5 điểm)}}{{{format_math(q12["d"])}}} \\\\
\\hline
\\end{{tabularx}}

\\vspace{{1.2mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|}}
\\hline
\\vspace{{0.5mm}}
\\begin{{minipage}}[t]{{0.63\\linewidth}}
\\vspace{{0pt}}
\\textbf{{Câu 13 (2,0 điểm).}} {q13["de"]}\\par\\vspace{{0.3mm}}
\\textbf{{a) (1,0 điểm)}} {q13["a"]}\\par\\vspace{{0.3mm}}
\\textbf{{b) (1,0 điểm)}} {q13["b"]}
\\end{{minipage}}\\hfill
\\begin{{minipage}}[t]{{0.35\\linewidth}}
\\vspace{{0pt}}\\centering
{tikz_code}
\\end{{minipage}}\\par
\\vspace{{0.4mm}}
\\noindent\\textit{{Bài giải:}}\\dongkeHaiCot{{{dk13}}}
\\\\ \\hline
\\end{{tabularx}}

\\vspace{{1.2mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|}}
\\hline
\\vspace{{0.5mm}}
\\textbf{{Câu 14 (0,5 điểm).}} {q14["de"]}\\par
\\vspace{{0.4mm}}
\\noindent\\textit{{Bài giải:}}\\dongkeHaiCot{{{dk14}}}
\\\\ \\hline
\\end{{tabularx}}
'''
        if idx < len(code_list) - 1:
            p2 += "\n\\newpage\n"
            
        content.append(p1)
        content.append(p2)
        
    content.append("\\end{document}\n")
    return "".join(content)

def check_pdf_margins(pdf_path):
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

def run_pipeline():
    data = load_data()
    base_name = data["base_filename"]
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")
    
    cfg = {
        "vspace_short": "1.5mm",
        "v_box1": "1.5mm",
        "v_box2": "1.5mm",
        "v_c11": "1.5mm",
        "ob11": 5,
        "ob12": 5,
        "dk13": 10,
        "dk14": 6
    }
    
    print(f"Generating TeX with config: {cfg}...")
    tex_content = build_tex(data, **cfg)
    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(tex_content)
        
    print("Compiling LaTeX to PDF (Pass 1)...")
    subprocess.run(["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"], cwd=CUR_DIR, capture_output=False)
    print("Compiling LaTeX to PDF (Pass 2)...")
    subprocess.run(["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"], cwd=CUR_DIR, capture_output=False)
    
    if not os.path.exists(pdf_path):
        print("Compilation failed! Log tail:")
        print(res.stdout[-1500:])
        return False
        
    reader = pypdf.PdfReader(pdf_path)
    num_pages = len(reader.pages)
    print(f"Total PDF pages: {num_pages} (Target: 8 pages)")
    
    margins = check_pdf_margins(pdf_path)
    all_ok = True
    for p_num, m in enumerate(margins, 1):
        status = "OK" if 10.0 <= m <= 15.5 else "WARN"
        if not (10.0 <= m <= 15.5):
            all_ok = False
        print(f"  Page {p_num} bottom margin: {m:.1f} mm [{status}]")
        
    # Render preview images
    doc = pymupdf.open(pdf_path)
    if len(doc) >= 2:
        p1_path = os.path.join(CUR_DIR, "page_1.png")
        p2_path = os.path.join(CUR_DIR, "page_2.png")
        doc[0].get_pixmap(dpi=150).save(p1_path)
        doc[1].get_pixmap(dpi=150).save(p2_path)
        print(f"Exported {p1_path} and {p2_path}")
        
        if os.path.exists(BRAIN_DIR):
            brain_p1 = os.path.join(BRAIN_DIR, "page_1_lop7_tuan13_buoi01.png")
            brain_p2 = os.path.join(BRAIN_DIR, "page_2_lop7_tuan13_buoi01.png")
            shutil.copy2(p1_path, brain_p1)
            shutil.copy2(p2_path, brain_p2)
            print(f"Copied preview images to BRAIN_DIR: {brain_p1}, {brain_p2}")
    doc.close()
    
    return num_pages == 8 and all_ok

if __name__ == "__main__":
    success = run_pipeline()
    print("Pipeline result:", "SUCCESS" if success else "ATTENTION NEEDED")
