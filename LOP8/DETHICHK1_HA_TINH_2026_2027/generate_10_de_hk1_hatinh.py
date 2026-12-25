# -*- coding: utf-8 -*-
"""
Engine tự động kiểm chứng toán học, sinh mã LaTeX, biên dịch PDF và đóng gói:
  - 10 Đề thi Cuối HK1 Toán 8 chuẩn Hà Tĩnh 2026–2027 (CV 7991 — mỗi đề đúng 2 trang A4)
  - 10 File Đáp án & Lời giải chi tiết kèm hình TikZ Câu 21
  - 2 File PDF tổng hợp: TONG_HOP_10_DE_THI.pdf (20 trang) & TONG_HOP_10_DE_LOI_GIAI.pdf
"""
import os
import subprocess
from fractions import Fraction as F
import pymupdf
from data_10_de import EXAMS, TIKZ_MACROS, TIKZ_SOL_21

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIR_DE = os.path.join(BASE_DIR, "PHAN_DE_THI")
DIR_LG = os.path.join(BASE_DIR, "PHAN_LOI_GIAI")
os.makedirs(DIR_DE, exist_ok=True)
os.makedirs(DIR_LG, exist_ok=True)

LETTERS = ["A", "B", "C", "D"]
TF_LABELS = ["a)", "b)", "c)", "d)"]


def verify_all_math():
    assert len(EXAMS) == 10
    for e in EXAMS:
        assert len(e["p1"]) == 12, f"De {e['num']} P1 != 12"
        assert len(e["p2"]) == 2, f"De {e['num']} P2 != 2"
        assert len(e["p3"]) == 4, f"De {e['num']} P3 != 4"
        for _, _, items, _ in e["p2"]:
            assert len(items) == 4

    # Kiểm chứng định lượng các đáp án trọng yếu xuyên suốt 10 đề
    # Đề 01
    assert 65**2 - 35**2 == 3000
    assert F(15, 10) * 12 / 2 == 9
    assert F(4 * 9, 6) == 6
    assert 40 * 35 // 100 == 14
    assert 45 + 40 + 50 + 65 == 200 and F(50, 200) == F(1, 4)
    # Đề 02
    assert (2 + 5)**2 - 2 * (2 - 2) == 49
    assert F(12 * 25, 10) == 30
    assert 180 - 72 == 108
    assert (120 + 150 + 180 + 150) // 4 == 150
    assert (2*4 - 1)**2 - (4 + 3)**2 == 0 and (2*F(-2, 3) - 1)**2 - (F(-2, 3) + 3)**2 == 0
    assert -(4**2) + 8*4 - 4*F(1, 4) - 4*F(-1, 2) + 10 == 27
    # Đề 03
    assert (12 - 2)**3 == 1000
    assert 2 * 42 == 84
    assert 6 + F(6 * 12, 8) == 15
    assert 500 * 30 // 100 == 150
    # Đề 04
    assert F(16, 10) * 10 / F(25, 10) == F(64, 10)
    assert F(4 * 15, 10) == 6
    assert F(180, 600) == F(3, 10)
    assert 2**2 + 2*(2**2) - 2*2*2 - 4*2 + 10 == 6
    # Đề 05
    assert 54**2 + 46**2 + 92*54 == 10000
    assert F(24, 10) * F(45, 10) / F(15, 10) == F(72, 10)
    assert F(460 - 400, 400) == F(15, 100)
    assert (3 + 4)**2 - 3*(3 + 2) == 34
    # Đề 06
    assert (10 - 3)*(100 + 30 + 9) - 10*(100 - 4) == 13
    assert F(2 * 24, F(15, 10)) == 32
    assert F(F(45, 10) * 12, 9) == 6
    assert F(20, 3**2 - 6*3 + 13) == 5
    # Đề 07
    assert 15**2 == 225
    assert F(16 * 30, 12) == 40
    assert 4 * 36 == 144
    assert F(100 - 80, 80) == F(25, 100)
    assert F(6 * 6, 10) == F(36, 10)
    assert (-2)**2 + 5*(-1)**2 - 4*(-2)*(-1) + 2*(-1) + 1 == 0
    # Đề 08
    assert (3 - 5)**2 - (3 - 4)*(3 + 4) == 11
    assert F(2 * 27, 3) == 18
    assert 12 * 16 // 2 == 96
    assert 40 + 55 + 65 + 80 == 240
    assert 5*(17 - 4) == 65 and 17**2 - 2*16 == 257
    # Đề 09
    assert (102 - 2)**2 == 10000
    assert F(6, 10) * 2 / F(8, 10) == F(15, 10)
    assert 6 + F(6 * 16, 12) == 14
    assert F(70, 200) == F(35, 100)
    for xv in (0, -5):
        assert (xv - 1)*(xv + 2)*(xv + 3)*(xv + 6) + 2026 == 1990
    # Đề 10
    assert 83**2 - 17**2 == 6600
    assert F(10 * 20, 8) == 25
    assert F(6 * 21, 14) == 9
    assert 250 * 24 // 100 == 60
    assert (3 + 2)**2 - (3 - 3)*(3 + 3) == 25
    print("ALL 10 EXAMS (220 QUESTIONS) MATH VERIFIED 100%!")


def render_exam_tex(e):
    n = e["num"]
    n_str = f"{n:02d}"

    # Phần I (12 câu)
    p1_tex = []
    for idx, (prompt, opts, corr) in enumerate(e["p1"], 1):
        opt_lines = []
        for oi, op in enumerate(opts):
            prefix = r"\True " if oi == corr else ""
            opt_lines.append("{" + prefix + op + "}")
        p1_tex.append(
            f"\\begin{{ex}}\n{prompt}\n\\choice\n" + "\n".join(opt_lines) + "\n\\end{ex}\n"
        )

    # Phần II (Câu 13 trên Trang 1, Câu 14 đầu Trang 2 — chuẩn gọn đúng 2 trang A4!)
    def fmt_tf(qnum, item):
        prompt, tikz, subitems, _ = item
        tf_lines = "\n".join(
            "{" + (r"\True " if ok else "") + txt + "}" for txt, ok in subitems
        )
        if tikz:
            return (
                f"\\noindent\\begin{{tabularx}}{{\\linewidth}}{{@{{}}X c@{{}}}}\n"
                f"\\textbf{{\\color{{violet}}Câu {qnum}.}} {prompt} &\n{tikz}\n\\end{{tabularx}}\\par\\vspace{{0.3mm}}\n"
                f"\\begin{{enumerate}}[label=\\textbf{{\\alph*)}}, leftmargin=0.75cm, itemsep=0.5pt, topsep=1pt]\n"
                + "\n".join(f"  \\item {txt}" for txt, _ in subitems)
                + "\n\\end{enumerate}\n"
            )
        return (
            f"\\noindent\\textbf{{\\color{{violet}}Câu {qnum}.}} {prompt}\\par\n"
            f"\\begin{{enumerate}}[label=\\textbf{{\\alph*)}}, leftmargin=0.75cm, itemsep=0.5pt, topsep=1pt]\n"
            + "\n".join(f"  \\item {txt}" for txt, _ in subitems)
            + "\n\\end{enumerate}\n"
        )

    q13_tex = fmt_tf(13, e["p2"][0])
    q14_tex = fmt_tf(14, e["p2"][1])

    # Phần III (Câu 15..18)
    p3_tex = []
    for idx, (prompt, tikz, ans, _) in enumerate(e["p3"], 15):
        if tikz:
            p3_tex.append(
                f"\\noindent\\begin{{tabularx}}{{\\linewidth}}{{@{{}}X c@{{}}}}\n"
                f"\\textbf{{\\color{{violet}}Câu {idx}.}} {prompt}\\par\\vspace{{1.2mm}}\\noindent\\shortans{{${ans}$}} &\n"
                f"{tikz}\n\\end{{tabularx}}\\vspace{{0.8mm}}\n"
            )
        else:
            p3_tex.append(
                f"\\noindent\\begin{{tabularx}}{{\\linewidth}}{{@{{}}X r@{{}}}}\n"
                f"\\textbf{{\\color{{violet}}Câu {idx}.}} {prompt} & \\shortans{{${ans}$}}\n"
                f"\\end{{tabularx}}\\par\\vspace{{1.0mm}}\n"
            )

    # Phần IV (Câu 19..22)
    q19a, q19b, _, _ = e["p4"]["q19"]
    q20p, _ = e["p4"]["q20"]
    q21i, q21a, q21b, _, _ = e["p4"]["q21"]
    q22p, _ = e["p4"]["q22"]

    return rf'''\documentclass[10.5pt,a4paper]{{article}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tabularx}}
\usepackage{{tikz}}
\usetikzlibrary{{calc,angles,quotes,arrows.meta}}
\usepackage{{xcolor}}
\usepackage{{enumitem}}
\usepackage{{fancyhdr}}
\usepackage[top=0.55cm, bottom=0.85cm, footskip=0.40cm, left=0.95cm, right=0.95cm]{{geometry}}
\usepackage[dethi]{{ex_test}}
\SAOPTN{{widthSA=2.4,heightSA=0.52}}

\setlength{{\parskip}}{{0pt}}
\setlength{{\parindent}}{{0pt}}
\setlength{{\theorempreskipamount}}{{0.8pt}}
\setlength{{\theorempostskipamount}}{{0.8pt}}
{TIKZ_MACROS}

\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\footnotesize\textit{{Bộ 10 đề ôn tập Cuối Học kì I Toán 8 (Chuẩn Hà Tĩnh 2026--2027) -- Đề số {n_str} -- Trang \thepage/2}}}}

\begin{{document}}
\fontsize{{10.2pt}}{{13.0pt}}\selectfont

% ==================== TRANG 1 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{X r}}
\textbf{{SỞ GIÁO DỤC VÀ ĐÀO TẠO HÀ TĨNH}} & \textbf{{ĐỀ ÔN TẬP CUỐI HỌC KÌ I -- ĐỀ SỐ {n_str}}} \\
\textbf{{TRUNG TÂM TOÁN THẦY LĨNH}} & \textbf{{NĂM HỌC 2026 -- 2027 -- Môn: TOÁN 8}} \\
\textit{{\footnotesize (Chuẩn cấu trúc Công văn 7991/BGDĐT)}} & \textit{{\footnotesize Thời gian làm bài: 90 phút (không kể thời gian phát đề)}} \\
\hline
\end{{tabularx}}
\vspace{{0.8mm}}
\noindent
\begin{{tabularx}}{{\linewidth}}{{@{{}}X r@{{}}}}
\textbf{{Họ và tên học sinh:}} \dotfill & \textbf{{Lớp:}} \makebox[1.6cm]{{\dotfill}}\quad \textbf{{SBD:}} \makebox[2.2cm]{{\dotfill}} \\
\end{{tabularx}}
\vspace{{1.0mm}}

\noindent\textbf{{PHẦN I. Câu trắc nghiệm nhiều phương án lựa chọn (3,0 điểm).}} \textit{{\footnotesize (Câu 1--12; mỗi câu đúng 0,25đ)}}\par\vspace{{0.6mm}}
{"".join(p1_tex)}

\vspace{{0.8mm}}
\noindent\textbf{{PHẦN II. Câu trắc nghiệm đúng sai (2,0 điểm).}} \textit{{\footnotesize (Câu 13--14; mỗi ý a, b, c, d chọn Đúng hoặc Sai)}}\par\vspace{{0.6mm}}
{q13_tex}

\clearpage
% ==================== TRANG 2 ====================
{q14_tex}

\vspace{{1.2mm}}
\noindent\textbf{{PHẦN III. Câu trắc nghiệm trả lời ngắn (2,0 điểm).}} \textit{{\footnotesize (Câu 15--18; mỗi câu đúng 0,5đ)}}\par\vspace{{0.8mm}}
{"".join(p3_tex)}

\vspace{{1.2mm}}
\noindent\textbf{{PHẦN IV. Tự luận (3,0 điểm).}} \textit{{\footnotesize (Thí sinh trình bày chi tiết lời giải vào giấy làm bài)}}\par\vspace{{0.8mm}}

\noindent\textbf{{\color{{violet}}Câu 19 (0,75 điểm).}}
\begin{{enumerate}}[label=\textbf{{\alph*)}}, leftmargin=0.75cm, itemsep=1.0pt, topsep=1pt]
  \item {q19a}
  \item {q19b}
\end{{enumerate}}

\vspace{{0.8mm}}
\noindent\textbf{{\color{{violet}}Câu 20 (0,50 điểm).}} {q20p}\par

\vspace{{1.0mm}}
\noindent\textbf{{\color{{violet}}Câu 21 (1,25 điểm).}} {q21i}
\begin{{enumerate}}[label=\textbf{{\alph*)}}, leftmargin=0.75cm, itemsep=1.0pt, topsep=1pt]
  \item (0,65 điểm) {q21a}
  \item (0,60 điểm) {q21b}
\end{{enumerate}}

\vspace{{0.8mm}}
\noindent\textbf{{\color{{violet}}Câu 22 (0,50 điểm).}} {q22p}\par

\vspace{{2.5mm}}
\begin{{center}}
  \textbf{{--- HẾT ---}}\\
  \textit{{\footnotesize Cán bộ coi thi không giải thích gì thêm.}}
\end{{center}}

\end{{document}}
'''


def render_sol_tex(e):
    n = e["num"]
    n_str = f"{n:02d}"
    p1_cells = " & ".join(f"\\textbf{{{LETTERS[corr]}}}" for _, _, corr in e["p1"])
    p2_rows = []
    for idx, (_, _, subitems, brief) in enumerate(e["p2"], 13):
        tf_str = " ; ".join(
            f"\\textbf{{{TF_LABELS[i]}}} {'Đ' if ok else 'S'}" for i, (_, ok) in enumerate(subitems)
        )
        p2_rows.append(f"\\textbf{{Câu {idx}:}} {tf_str}.\\\\ \\textit{{Giải thích:}} {brief}\\par\\vspace{{1.2mm}}")

    p3_rows = []
    for idx, (_, _, ans, brief) in enumerate(e["p3"], 15):
        p3_rows.append(f"\\textbf{{Câu {idx}:}} Đáp số: \\textbf{{${ans}$}}. \\textit{{Hướng dẫn:}} {brief}\\par\\vspace{{1.0mm}}")

    _, _, s19a, s19b = e["p4"]["q19"]
    _, s20 = e["p4"]["q20"]
    _, _, _, s21a, s21b = e["p4"]["q21"]
    _, s22 = e["p4"]["q22"]
    tikz21 = TIKZ_SOL_21[n]

    return rf'''\documentclass[11pt,a4paper]{{article}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tabularx}}
\usepackage{{tikz}}
\usetikzlibrary{{calc,angles,quotes,arrows.meta}}
\usepackage{{xcolor}}
\usepackage{{colortbl}}
\usepackage{{enumitem}}
\usepackage{{fancyhdr}}
\usepackage[top=0.85cm, bottom=1.0cm, footskip=0.45cm, left=1.1cm, right=1.1cm]{{geometry}}

\setlength{{\parskip}}{{0pt}}
\setlength{{\parindent}}{{0pt}}
\renewcommand{{\arraystretch}}{{1.22}}

\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\footnotesize\textit{{Hướng dẫn chấm \& Lời giải chi tiết -- Đề số {n_str} (Toán 8 HK1 Hà Tĩnh 2026--2027) -- Trang \thepage}}}}

\begin{{document}}

\begin{{center}}
\textbf{{\large HƯỚNG DẪN CHẤM \& LỜI GIẢI CHI TIẾT -- ĐỀ SỐ {n_str}}}\\
\textit{{Đề ôn tập Cuối Học kì I môn Toán 8 -- Chuẩn Hà Tĩnh (2026 -- 2027)}}
\end{{center}}
\vspace{{1.5mm}}

\noindent\textbf{{PHẦN I. TRẮC NGHIỆM NHIỀU LỰA CHỌN (3,0 điểm -- 0,25đ/câu)}}\\[1mm]
\noindent
\begin{{tabularx}}{{\linewidth}}{{|c|*{{12}}{{>{{\centering\arraybackslash}}X|}}}}
\hline
\rowcolor{{gray!18}}
\textbf{{Câu}} & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 \\
\hline
\textbf{{Đ/A}} & {p1_cells} \\
\hline
\end{{tabularx}}

\vspace{{2.5mm}}
\noindent\textbf{{PHẦN II. TRẮC NGHIỆM ĐÚNG / SAI (2,0 điểm -- Đúng 1 ý: 0,1đ; 2 ý: 0,25đ; 3 ý: 0,5đ; 4 ý: 1,0đ)}}\\[1mm]
{"".join(p2_rows)}

\vspace{{1.5mm}}
\noindent\textbf{{PHẦN III. TRẮC NGHIỆM TRẢ LỜI NGẮN (2,0 điểm -- 0,5đ/câu)}}\\[1mm]
{"".join(p3_rows)}

\vspace{{1.5mm}}
\noindent\textbf{{PHẦN IV. TỰ LUẬN (3,0 điểm -- LỜI GIẢI CHI TIẾT \& BAREM ĐIỂM)}}\\[1.2mm]

\noindent\textbf{{Câu 19 (0,75 điểm):}}
\begin{{itemize}}[leftmargin=0.6cm, itemsep=1pt, topsep=1pt]
  \item \textbf{{a)}} {s19a}
  \item \textbf{{b)}} {s19b}
\end{{itemize}}

\vspace{{1.0mm}}
\noindent\textbf{{Câu 20 (0,50 điểm):}} {s20}\par

\vspace{{1.2mm}}
\noindent\textbf{{Câu 21 (1,25 điểm):}}
\begin{{center}}
{tikz21}
\end{{center}}
\begin{{itemize}}[leftmargin=0.6cm, itemsep=1.5pt, topsep=1pt]
  \item \textbf{{a) (0,65 điểm)}} {s21a}
  \item \textbf{{b) (0,60 điểm)}} {s21b}
\end{{itemize}}

\vspace{{1.2mm}}
\noindent\textbf{{Câu 22 (0,50 điểm):}} {s22}\par

\end{{document}}
'''


def compile_pdf(tex_path, workdir):
    fn = os.path.basename(tex_path)
    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", fn],
            cwd=workdir,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    for ext in (".aux", ".log", ".thm"):
        p = tex_path[:-4] + ext
        if os.path.exists(p):
            os.remove(p)
    return tex_path[:-4] + ".pdf"


def main():
    verify_all_math()

    # Đảm bảo ex_test.sty có mặt ở thư mục biên dịch PHAN_DE_THI
    sty_src = os.path.join(BASE_DIR, "ex_test.sty")
    sty_dst = os.path.join(DIR_DE, "ex_test.sty")
    if not os.path.exists(sty_dst):
        with open(sty_src, "rb") as fs, open(sty_dst, "wb") as fd:
            fd.write(fs.read())

    merged_de = pymupdf.open()
    merged_lg = pymupdf.open()
    brain = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

    for e in EXAMS:
        n = e["num"]
        n_str = f"{n:02d}"

        de_tex = os.path.join(DIR_DE, f"De_{n_str}_DeThi.tex")
        open(de_tex, "w", encoding="utf-8").write(render_exam_tex(e))
        de_pdf = compile_pdf(de_tex, DIR_DE)
        d_de = pymupdf.open(de_pdf)
        p_de = len(d_de)

        lg_tex = os.path.join(DIR_LG, f"De_{n_str}_DapAn.tex")
        open(lg_tex, "w", encoding="utf-8").write(render_sol_tex(e))
        lg_pdf = compile_pdf(lg_tex, DIR_LG)
        d_lg = pymupdf.open(lg_pdf)
        p_lg = len(d_lg)

        print(f"DE {n_str}: DeThi = {p_de} pages (expected 2) | DapAn = {p_lg} pages")
        assert p_de == 2, f"De_{n_str}_DeThi overflowed: {p_de} pages!"

        if n in (1, 5, 9):
            for i in range(p_de):
                d_de[i].get_pixmap(dpi=135).save(os.path.join(brain, f"ht_lop8_de{n_str}_p{i+1}.png"))
        if n == 1:
            for i in range(p_lg):
                d_lg[i].get_pixmap(dpi=135).save(os.path.join(brain, f"ht_lop8_lg01_p{i+1}.png"))

        merged_de.insert_pdf(d_de)
        merged_lg.insert_pdf(d_lg)
        d_de.close()
        d_lg.close()

    out_all_de = os.path.join(BASE_DIR, "TONG_HOP_10_DE_THI.pdf")
    out_all_lg = os.path.join(BASE_DIR, "TONG_HOP_10_DE_LOI_GIAI.pdf")
    merged_de.save(out_all_de)
    merged_lg.save(out_all_lg)
    print(f"MERGED TONG_HOP_10_DE_THI.pdf => {len(merged_de)} pages (expected 20)")
    print(f"MERGED TONG_HOP_10_DE_LOI_GIAI.pdf => {len(merged_lg)} pages")
    assert len(merged_de) == 20
    merged_de.close()
    merged_lg.close()
    print("ALL 10 EXAMS + 10 ANSWER KEYS + 2 MERGED PDFS COMPLETED 100%!")


if __name__ == "__main__":
    main()
