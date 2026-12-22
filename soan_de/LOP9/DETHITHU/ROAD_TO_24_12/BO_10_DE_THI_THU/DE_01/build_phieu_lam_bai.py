# -*- coding: utf-8 -*-
import os
import shutil
import subprocess
import pymupdf
import numpy as np
from PIL import Image

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

def create_tex(lines_p1=33, lines_p2=40):
    tex = rf'''\documentclass[11pt,a4paper]{{article}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tabularx}}
\usepackage{{tikz}}
\usepackage{{xcolor}}
\usepackage[top=0.6cm, bottom=0.6cm, left=0.65cm, right=0.65cm]{{geometry}}

\setlength{{\parskip}}{{0pt}}
\setlength{{\parindent}}{{0pt}}
\setlength{{\fboxsep}}{{3pt}}
\setlength{{\fboxrule}}{{0.5pt}}

% Dòng kẻ chấm mờ chuẩn cự ly viết tay THCS (18.5pt)
\newcommand{{\dongke}}[1]{{%
  \begingroup%
  \setlength{{\parskip}}{{0pt}}%
  \baselineskip=18.5pt%
  \vspace{{0.5mm}}%
  \foreach \i in {{1,...,#1}}{{%
    \noindent{{\color{{gray!55}}\dotfill}}\par%
  }}%
  \vspace{{0.2mm}}%
  \endgroup%
}}

% 4 điểm định vị scan góc trang (Fiducial markers cho app scan)
\newcommand{{\cornerMarker}}{{%
  \tikz\fill[black] (0,0) rectangle (4.5mm, 4.5mm);%
}}

\begin{{document}}
\pagestyle{{empty}}

% =============================================================================
% MÃ ĐỀ 101 -- TRANG 1/2 (MẶT TRƯỚC)
% =============================================================================

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & 
\centering
\textbf{{\large PHIẾU TRẢ LỜI VÀ BÀI LÀM KIỂM TRA TOÁN 9}} \\
\textit{{Kỳ thi thử Tuyển sinh vào Lớp 10 THPT -- Đề số 01 -- \textbf{{MÃ ĐỀ: 101}} (Trang 1/2)}} & 
\cornerMarker
\end{{tabularx}}

\vspace{{1.2mm}}

% Phần 1: Bảng trắc nghiệm 12 cột x 4 dòng
\noindent
\textbf{{\large I. TRẮC NGHIỆM (7,0 điểm)}} \hfill \textit{{\footnotesize (C.1--12: điền A/B/C/D; C.13--14: điền Đ/S; C.15--18: ghi đáp số)}}

\vspace{{0.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|c|*{{12}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\textbf{{Câu}} & \textbf{{1}} & \textbf{{2}} & \textbf{{3}} & \textbf{{4}} & \textbf{{5}} & \textbf{{6}} & \textbf{{7}} & \textbf{{8}} & \textbf{{9}} & \textbf{{10}} & \textbf{{11}} & \textbf{{12}} \\
\hline
\rule[-1.5mm]{{0pt}}{{5.8mm}}\textbf{{Chọn}} & & & & & & & & & & & & \\
\hline\hline
\textbf{{Câu}} & \textbf{{13a}} & \textbf{{13b}} & \textbf{{13c}} & \textbf{{13d}} & \textbf{{14a}} & \textbf{{14b}} & \textbf{{14c}} & \textbf{{14d}} & \textbf{{15}} & \textbf{{16}} & \textbf{{17}} & \textbf{{18}} \\
\hline
\rule[-1.5mm]{{0pt}}{{5.8mm}}\textbf{{Đ/A}} & & & & & & & & & & & & \\
\hline
\end{{tabularx}}

\vspace{{1.8mm}}

% Phần 2: Khung tự luận 2 cột
\noindent
\textbf{{\large II. TỰ LUẬN (3,0 điểm)}} \hfill \textit{{\footnotesize (Thí sinh tự ghi số câu và trình bày bài giải vào 2 cột dưới đây)}}

\vspace{{0.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\dongke{{{lines_p1}}}
&
\dongke{{{lines_p1}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & \hfill\textit{{(Thí sinh lật sang mặt sau để tiếp tục làm bài)}}\hfill & \cornerMarker
\end{{tabularx}}

\newpage

% =============================================================================
% MÃ ĐỀ 101 -- TRANG 2/2 (MẶT SAU)
% =============================================================================

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & 
\centering
\textbf{{BÀI LÀM TỰ LUẬN (TIẾP THEO) -- MÃ ĐỀ: 101 (Trang 2/2)}} & 
\cornerMarker
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\dongke{{{lines_p2}}}
&
\dongke{{{lines_p2}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & \hfill\textbf{{---------- HẾT BÀI LÀM MÃ ĐỀ 101 ----------}}\hfill & \cornerMarker
\end{{tabularx}}

\newpage

% =============================================================================
% MÃ ĐỀ 102 -- TRANG 1/2 (MẶT TRƯỚC)
% =============================================================================

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & 
\centering
\textbf{{\large PHIẾU TRẢ LỜI VÀ BÀI LÀM KIỂM TRA TOÁN 9}} \\
\textit{{Kỳ thi thử Tuyển sinh vào Lớp 10 THPT -- Đề số 01 -- \textbf{{MÃ ĐỀ: 102}} (Trang 1/2)}} & 
\cornerMarker
\end{{tabularx}}

\vspace{{1.2mm}}

% Phần 1: Bảng trắc nghiệm 12 cột x 4 dòng
\noindent
\textbf{{\large I. TRẮC NGHIỆM (7,0 điểm)}} \hfill \textit{{\footnotesize (C.1--12: điền A/B/C/D; C.13--14: điền Đ/S; C.15--18: ghi đáp số)}}

\vspace{{0.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|c|*{{12}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\textbf{{Câu}} & \textbf{{1}} & \textbf{{2}} & \textbf{{3}} & \textbf{{4}} & \textbf{{5}} & \textbf{{6}} & \textbf{{7}} & \textbf{{8}} & \textbf{{9}} & \textbf{{10}} & \textbf{{11}} & \textbf{{12}} \\
\hline
\rule[-1.5mm]{{0pt}}{{5.8mm}}\textbf{{Chọn}} & & & & & & & & & & & & \\
\hline\hline
\textbf{{Câu}} & \textbf{{13a}} & \textbf{{13b}} & \textbf{{13c}} & \textbf{{13d}} & \textbf{{14a}} & \textbf{{14b}} & \textbf{{14c}} & \textbf{{14d}} & \textbf{{15}} & \textbf{{16}} & \textbf{{17}} & \textbf{{18}} \\
\hline
\rule[-1.5mm]{{0pt}}{{5.8mm}}\textbf{{Đ/A}} & & & & & & & & & & & & \\
\hline
\end{{tabularx}}

\vspace{{1.8mm}}

% Phần 2: Khung tự luận 2 cột
\noindent
\textbf{{\large II. TỰ LUẬN (3,0 điểm)}} \hfill \textit{{\footnotesize (Thí sinh tự ghi số câu và trình bày bài giải vào 2 cột dưới đây)}}

\vspace{{0.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\dongke{{{lines_p1}}}
&
\dongke{{{lines_p1}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & \hfill\textit{{(Thí sinh lật sang mặt sau để tiếp tục làm bài)}}\hfill & \cornerMarker
\end{{tabularx}}

\newpage

% =============================================================================
% MÃ ĐỀ 102 -- TRANG 2/2 (MẶT SAU)
% =============================================================================

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & 
\centering
\textbf{{BÀI LÀM TỰ LUẬN (TIẾP THEO) -- MÃ ĐỀ: 102 (Trang 2/2)}} & 
\cornerMarker
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\dongke{{{lines_p2}}}
&
\dongke{{{lines_p2}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}l X r@{{}}}}
\cornerMarker & \hfill\textbf{{---------- HẾT BÀI LÀM MÃ ĐỀ 102 ----------}}\hfill & \cornerMarker
\end{{tabularx}}

\end{{document}}
'''
    return tex

def check_margins(pdf_path):
    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    margins = []
    
    for page_idx in range(total_pages):
        pix = doc[page_idx].get_pixmap(dpi=150)
        p_path = os.path.join(CUR_DIR, f"phieu_2_ma_de_page_{page_idx+1}.png")
        pix.save(p_path)
        if os.path.exists(BRAIN_DIR):
            shutil.copy2(p_path, os.path.join(BRAIN_DIR, f"phieu_2_ma_de_page_{page_idx+1}.png"))
            
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples).convert("L")
        arr = np.array(img)
        h, w = arr.shape
        non_white = np.where(arr < 250)[0]
        if len(non_white) > 0:
            last_row = non_white[-1]
            margin_bottom_px = h - last_row
            margin_bottom_mm = (margin_bottom_px / 150) * 25.4
            margins.append(margin_bottom_mm)
            
    doc.close()
    return total_pages, margins

def main():
    tex_content = create_tex(lines_p1=33, lines_p2=40)
    tex_path = os.path.join(CUR_DIR, "Phieu_Tra_Loi_Va_Lam_Bai_Toan_9_De_01.tex")
    pdf_out = os.path.join(CUR_DIR, "Phieu_Tra_Loi_Va_Lam_Bai_2_Ma_De_101_102.pdf")
    main_pdf = os.path.join(CUR_DIR, "Phieu_Tra_Loi_Va_Lam_Bai_Toan_9_De_01.pdf")
    
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print("Generated TeX file.")
    
    cmd = ["pdflatex", "-interaction=nonstopmode", "-jobname=Phieu_Tra_Loi_Va_Lam_Bai_2_Ma_De_101_102", "Phieu_Tra_Loi_Va_Lam_Bai_Toan_9_De_01.tex"]
    res = subprocess.run(cmd, cwd=CUR_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if res.returncode == 0:
        pages, margins = check_margins(pdf_out)
        print(f"Compilation success! Total Pages: {pages}")
        for idx, m in enumerate(margins):
            print(f"  Page {idx+1} bottom margin: {m:.2f} mm")
        try:
            shutil.copy2(pdf_out, main_pdf)
            print("Also updated Phieu_Tra_Loi_Va_Lam_Bai_Toan_9_De_01.pdf!")
        except Exception:
            pass
    else:
        print(f"Compilation warning/code: {res.returncode}")

if __name__ == "__main__":
    main()
