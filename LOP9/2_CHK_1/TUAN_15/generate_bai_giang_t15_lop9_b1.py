# -*- coding: utf-8 -*-
"""
Tạo Phiếu Bài Giảng Toán 9 - Tuần 15 - Buổi 1 (Gồm Câu 11 ý b & 2 bài Câu 13, đổi số hoàn toàn khác mã 101--104)
- Chuẩn mẫu BAI_GIANG: đúng 2 trang A4, bỏ họ tên, bỏ lưu ý, bỏ Phần I/II.
- Trang 1: Câu 11b — 6 ý rút gọn biểu thức chứa căn (2 cột x 3 hàng), tự động dãn dòng kín đáy Trang 1.
- Trang 2: 2 bài hình học Câu 13 (Bài 13.1 & Bài 13.2), mỗi bài dùng dòng kẻ 2 cột kín đáy Trang 2.
"""
import math
import os
import subprocess
import pymupdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUB_DIR = os.path.join(BASE_DIR, "buoi_1")

C11B_ITEMS = [
    (
        "a)",
        r"$A = \left(\dfrac{1}{\sqrt{x} + 5} - \dfrac{1}{x + 5\sqrt{x}}\right) : \dfrac{\sqrt{x} - 1}{5\sqrt{x} + 25}$ \mbox{(với $x > 0,\, x \ne 1$).}",
        r"$A = \dfrac{\sqrt{x}-1}{\sqrt{x}(\sqrt{x}+5)} \cdot \dfrac{5(\sqrt{x}+5)}{\sqrt{x}-1} = \dfrac{5}{\sqrt{x}}$",
    ),
    (
        "b)",
        r"$B = \left(\dfrac{1}{\sqrt{x} - 2} - \dfrac{1}{x - 2\sqrt{x}}\right) : \dfrac{\sqrt{x} - 1}{3\sqrt{x} - 6}$ \mbox{(với $x > 0,\, x \ne 1,\, x \ne 4$).}",
        r"$B = \dfrac{\sqrt{x}-1}{\sqrt{x}(\sqrt{x}-2)} \cdot \dfrac{3(\sqrt{x}-2)}{\sqrt{x}-1} = \dfrac{3}{\sqrt{x}}$",
    ),
    (
        "c)",
        r"$C = \left(\dfrac{1}{\sqrt{x} + 3} + \dfrac{1}{x + 3\sqrt{x}}\right) : \dfrac{\sqrt{x} + 1}{2\sqrt{x} + 6}$ \mbox{(với $x > 0$).}",
        r"$C = \dfrac{\sqrt{x}+1}{\sqrt{x}(\sqrt{x}+3)} \cdot \dfrac{2(\sqrt{x}+3)}{\sqrt{x}+1} = \dfrac{2}{\sqrt{x}}$",
    ),
    (
        "d)",
        r"$D = \left(\dfrac{\sqrt{x}}{\sqrt{x} + 2} - \dfrac{4}{x + 2\sqrt{x}}\right) : \dfrac{\sqrt{x} - 2}{x + 2\sqrt{x}}$ \mbox{(với $x > 0,\, x \ne 4$).}",
        r"$D = \dfrac{x-4}{\sqrt{x}(\sqrt{x}+2)} \cdot \dfrac{\sqrt{x}(\sqrt{x}+2)}{\sqrt{x}-2} = \dfrac{(\sqrt{x}-2)(\sqrt{x}+2)}{\sqrt{x}-2} = \sqrt{x} + 2$",
    ),
    (
        "e)",
        r"$E = \left(\dfrac{1}{\sqrt{x} - 3} - \dfrac{1}{\sqrt{x} + 3}\right) : \dfrac{3}{\sqrt{x} + 3}$ \mbox{(với $x \ge 0,\, x \ne 9$).}",
        r"$E = \dfrac{(\sqrt{x}+3)-(\sqrt{x}-3)}{(\sqrt{x}-3)(\sqrt{x}+3)} \cdot \dfrac{\sqrt{x}+3}{3} = \dfrac{6}{3(\sqrt{x}-3)} = \dfrac{2}{\sqrt{x} - 3}$",
    ),
    (
        "f)",
        r"$F = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 1} - \dfrac{1}{x - \sqrt{x}}\right) : \dfrac{\sqrt{x} + 1}{\sqrt{x} - 1}$ \mbox{(với $x > 0,\, x \ne 1$).}",
        r"$F = \dfrac{x-1}{\sqrt{x}(\sqrt{x}-1)} \cdot \dfrac{\sqrt{x}-1}{\sqrt{x}+1} = \dfrac{(\sqrt{x}-1)(\sqrt{x}+1)}{\sqrt{x}(\sqrt{x}+1)} = \dfrac{\sqrt{x} - 1}{\sqrt{x}}$",
    ),
]


def verify_all():
    for x in (2.0, 3.0, 5.0, 7.0, 11.0, 16.0):
        sx = math.sqrt(x)
        assert abs((1 / (sx + 5) - 1 / (x + 5 * sx)) / ((sx - 1) / (5 * sx + 25)) - 5 / sx) < 1e-12
        assert abs((1 / (sx - 2) - 1 / (x - 2 * sx)) / ((sx - 1) / (3 * sx - 6)) - 3 / sx) < 1e-12
        assert abs((1 / (sx + 3) + 1 / (x + 3 * sx)) / ((sx + 1) / (2 * sx + 6)) - 2 / sx) < 1e-12
        assert abs((sx / (sx + 2) - 4 / (x + 2 * sx)) / ((sx - 2) / (x + 2 * sx)) - (sx + 2)) < 1e-12
        assert abs((1 / (sx - 3) - 1 / (sx + 3)) / (3 / (sx + 3)) - 2 / (sx - 3)) < 1e-12
        assert abs((sx / (sx - 1) - 1 / (x - sx)) / ((sx + 1) / (sx - 1)) - (sx - 1) / sx) < 1e-12
    # Bai 13.1 integer verification
    R, OA = 15, 25
    AB = math.isqrt(OA * OA - R * R)
    OH = (R * R) // OA
    BH = math.isqrt(R * R - OH * OH)
    BC = 2 * BH
    assert (AB, OH, BH, BC) == (20, 9, 12, 24)
    print("ALL LOP9 BAI_GIANG BUOI 1 CHECKS PASSED 100%!")


def build_tex(dk11_top=10, dk11_bot=10, dk13_1=14, dk13_2=14):
    rows_11 = []
    for row_idx, i in enumerate(range(0, 6, 2)):
        dk = dk11_top if row_idx < 2 else dk11_bot
        la, ea, _ = C11B_ITEMS[i]
        lb, eb, _ = C11B_ITEMS[i + 1]
        rows_11.append(
            f"\\oBaiTap[{dk}]{{{la}}}{{{ea}}} &\n\\oBaiTap[{dk}]{{{lb}}}{{{eb}}} \\\\\n\\hline"
        )
    c11_body = "\n".join(rows_11)

    return rf'''\documentclass[12pt,a4paper]{{article}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tabularx}}
\usepackage{{tikz}}
\usepackage{{xcolor}}
\usepackage[top=0.55cm, bottom=0.95cm, footskip=0.48cm, left=0.6cm, right=0.6cm]{{geometry}}
\usepackage{{fancyhdr}}

\setlength{{\parskip}}{{0pt}}
\setlength{{\parindent}}{{0pt}}
\setlength{{\fboxsep}}{{4.5pt}}
\setlength{{\fboxrule}}{{0.55pt}}

\newcommand{{\dongke}}[1]{{%
  \begingroup%
  \setlength{{\parskip}}{{0pt}}%
  \baselineskip=18.5pt%
  \vspace{{0.9mm}}%
  \foreach \i in {{1,...,#1}}{{%
    \noindent{{\color{{gray!60}}\dotfill}}\par%
  }}%
  \vspace{{0.5mm}}%
  \endgroup%
}}

\newcommand{{\dongkeHaiCot}}[1]{{%
  \par\vspace{{0.5mm}}%
  \noindent%
  \begin{{minipage}}[t]{{0.485\linewidth}}%
    \dongke{{#1}}%
  \end{{minipage}}%
  \hfill%
  {{\color{{gray!60}}\vrule}}%
  \hfill%
  \begin{{minipage}}[t]{{0.485\linewidth}}%
    \dongke{{#1}}%
  \end{{minipage}}%
}}

\newcommand{{\oBaiTap}}[3][10]{{%
  \vspace{{1.0mm}}%
  {{\raggedright\noindent\textbf{{#2}} #3\par}}%
  \dongke{{#1}}%
}}

\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{PHIẾU BÀI GIẢNG TOÁN 9 -- TUẦN 15 -- BUỔI 1 (CÂU 11b \& CÂU 13)}}}}

\begin{{document}}
\fontsize{{10.8pt}}{{14pt}}\selectfont

% ==================== TRANG 1: MẶT TRƯỚC (CÂU 11b - RÚT GỌN BIỂU THỨC CHỨA CĂN) ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\textbf{{PHIẾU BÀI GIẢNG -- RÚT GỌN \& TIẾP TUYẾN (11b \& 13)}} & \textbf{{TOÁN LỚP 9 -- TUẦN 15}} \\
\textit{{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027}} & \textit{{Buổi 1 -- Trang 1/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent\textbf{{Câu 11b. Rút gọn các biểu thức chứa căn sau:}}\par\vspace{{0.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
{c11_body}
\end{{tabularx}}

\newpage

% ==================== TRANG 2: MẶT SAU (2 BÀI HÌNH HỌC CÂU 13) ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\textbf{{PHIẾU BÀI GIẢNG -- RÚT GỌN \& TIẾP TUYẾN (11b \& 13)}} & \textbf{{TOÁN 9 -- Trang 2/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.4mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13.1.}} Từ điểm $A$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $AB, AC$ với $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$.\par\vspace{{0.3mm}}
\textbf{{a)}} Chứng minh rằng bốn điểm $A, B, O, C$ cùng thuộc một đường tròn và $OA \perp BC$ tại $H$.\par\vspace{{0.3mm}}
\textbf{{b)}} Chứng minh rằng $OH \cdot OA = R^2$ và $AB^2 = AH \cdot AO$.\par\vspace{{0.3mm}}
\textbf{{c)}} Cho $R = 15\text{{ cm}}$ và $OA = 25\text{{ cm}}$. Tính độ dài các đoạn thẳng $AB, OH$ và $BC$.\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{{dk13_1}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.8mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13.2.}} Từ điểm $E$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $EM, EN$ với $(O)$ ($M, N$ là các tiếp điểm). Gọi $I$ là giao điểm của $OE$ và $MN$.\par\vspace{{0.3mm}}
\textbf{{a)}} Chứng minh rằng bốn điểm $E, M, O, N$ cùng thuộc một đường tròn và $OE \perp MN$ tại $I$.\par\vspace{{0.3mm}}
\textbf{{b)}} Chứng minh rằng $OI \cdot OE = R^2$ và $EM^2 = EI \cdot EO$.\par\vspace{{0.3mm}}
\textbf{{c)}} Kẻ đường kính $MD$ của đường tròn $(O)$. Chứng minh rằng $DN \parallel OE$ và $OE \cdot DN = 2R^2$.\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{{dk13_2}}}
\\ \hline
\end{{tabularx}}

\end{{document}}
'''


def write_answer_md():
    lines = [
        "# ĐÁP ÁN CHI TIẾT PHIẾU BÀI GIẢNG — TOÁN 9 - TUẦN 15 - BUỔI 1 (CÂU 11b & CÂU 13)\n\n",
        "## Câu 11b. Rút gọn biểu thức chứa căn (6 ý đổi số)\n\n",
    ]
    for label, _, ans in C11B_ITEMS:
        lines.append(f"- **{label}** {ans}\n")

    lines.append(
        r"""
---

## Câu 13.1 (Hình học đường tròn — Bộ số nguyên đẹp $15 - 20 - 25$)

**a) Chứng minh 4 điểm $A, B, O, C$ cùng thuộc một đường tròn và $OA \perp BC$ tại $H$:**
- Vì $AB, AC$ là hai tiếp tuyến của $(O)$ nên $AB \perp OB$ và $AC \perp OC \Rightarrow \widehat{OBA} = \widehat{OCA} = 90^\circ$.
- Gọi $K$ là trung điểm của $OA$.
  - $\triangle OBA$ vuông tại $B$ có trung tuyến $BK$ ứng với cạnh huyền $OA \Rightarrow KB = KO = KA = \dfrac{OA}{2}$.
  - $\triangle OCA$ vuông tại $C$ có trung tuyến $CK$ ứng với cạnh huyền $OA \Rightarrow KC = KO = KA = \dfrac{OA}{2}$.
  - Suy ra $KA = KB = KO = KC$, nên 4 điểm $A, B, O, C$ cùng thuộc đường tròn tâm $K$, đường kính $OA$.
- Ta có $AB = AC$ (tính chất hai tiếp tuyến cắt nhau) và $OB = OC = R \Rightarrow OA$ là đường trung trực của đoạn thẳng $BC$.
- Vì $H = OA \cap BC$ nên $OA \perp BC$ tại $H$ và $H$ là trung điểm của $BC$.

**b) Chứng minh $OH \cdot OA = R^2$ và $AB^2 = AH \cdot AO$ (chuẩn GDPT 2018 dùng tam giác đồng dạng):**
- Xét $\triangle OHB$ và $\triangle OBA$: $\widehat{OHB} = \widehat{OBA} = 90^\circ$ và $\widehat{BOA}$ chung $\Rightarrow \triangle OHB \sim \triangle OBA$ (g.g).
  $$\Rightarrow \dfrac{OH}{OB} = \dfrac{OB}{OA} \Rightarrow OH \cdot OA = OB^2 = R^2.$$
- Xét $\triangle AHB$ và $\triangle ABO$: $\widehat{AHB} = \widehat{ABO} = 90^\circ$ và $\widehat{BAO}$ chung $\Rightarrow \triangle AHB \sim \triangle ABO$ (g.g).
  $$\Rightarrow \dfrac{AH}{AB} = \dfrac{AB}{AO} \Rightarrow AB^2 = AH \cdot AO.$$

**c) Tính $AB, OH, BC$ với $R = 15\text{ cm}, OA = 25\text{ cm}$:**
- Áp dụng định lí Pythagore trong $\triangle OBA$ vuông tại $B$:
  $$AB = \sqrt{OA^2 - OB^2} = \sqrt{25^2 - 15^2} = \sqrt{400} = 20\text{ cm}.$$
- Từ câu b): $OH \cdot OA = R^2 \Rightarrow OH = \dfrac{R^2}{OA} = \dfrac{15^2}{25} = \dfrac{225}{25} = 9\text{ cm}$.
- Áp dụng định lí Pythagore trong $\triangle OHB$ vuông tại $H$:
  $$BH = \sqrt{OB^2 - OH^2} = \sqrt{15^2 - 9^2} = \sqrt{144} = 12\text{ cm}.$$
- Vì $H$ là trung điểm của $BC$ nên $BC = 2BH = 2 \cdot 12 = 24\text{ cm}$.

---

## Câu 13.2 (Hình học đường tròn — Mở rộng đường kính & đường trung bình)

**a) Chứng minh 4 điểm $E, M, O, N$ cùng thuộc một đường tròn và $OE \perp MN$ tại $I$:**
- Tương tự Câu 13.1a: $\widehat{OME} = \widehat{ONE} = 90^\circ$ (tính chất tiếp tuyến) $\Rightarrow$ trung điểm $P$ của $OE$ cách đều $E, M, O, N$ ($PE = PM = PO = PN = \dfrac{OE}{2}$) $\Rightarrow$ bốn điểm $E, M, O, N$ cùng thuộc đường tròn đường kính $OE$.
- Ta có $EM = EN$ (tính chất hai tiếp tuyến cắt nhau) và $OM = ON = R \Rightarrow OE$ là đường trung trực của $MN \Rightarrow OE \perp MN$ tại $I$ và $I$ là trung điểm của $MN$.

**b) Chứng minh $OI \cdot OE = R^2$ và $EM^2 = EI \cdot EO$:**
- $\triangle OIM \sim \triangle OME$ (g.g) $\Rightarrow \dfrac{OI}{OM} = \dfrac{OM}{OE} \Rightarrow OI \cdot OE = OM^2 = R^2$.
- $\triangle EIM \sim \triangle EMO$ (g.g) $\Rightarrow \dfrac{EI}{EM} = \dfrac{EM}{EO} \Rightarrow EM^2 = EI \cdot EO$.

**c) Chứng minh $DN \parallel OE$ và $OE \cdot DN = 2R^2$ (không cần dùng góc nội tiếp):**
- Lưu ý: $D \ne N$ (vì nếu $D \equiv N$ thì $MN$ là đường kính, hai tiếp tuyến tại $M, N$ song song, mâu thuẫn với việc chúng cắt nhau tại $E$), nên $\triangle MND$ tồn tại.
- Xét $\triangle MND$: $O$ là trung điểm của đường kính $MD$, $I$ là trung điểm của $MN$ (câu a).
- Suy ra $OI$ là đường trung bình của $\triangle MND$:
  $$OI \parallel DN \quad \text{và} \quad OI = \dfrac{1}{2}DN \Rightarrow DN = 2OI.$$
- Vì $O, I, E$ thẳng hàng nên $DN \parallel OE$.
- Nhân hai vế $DN = 2OI$ với $OE$ và kết hợp $OI \cdot OE = R^2$ (câu b), ta được:
  $$OE \cdot DN = OE \cdot (2OI) = 2(OI \cdot OE) = 2R^2 \quad (\text{đpcm}).$$
"""
    )
    out = os.path.join(SUB_DIR, "DAP_AN_BAI_GIANG.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("".join(lines))
    print("Wrote", out)


def compile_and_check(tex_str):
    tex_path = os.path.join(SUB_DIR, "BAI_GIANG.tex")
    pdf_path = os.path.join(SUB_DIR, "BAI_GIANG.pdf")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_str)
    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "BAI_GIANG.tex"],
            cwd=SUB_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    for ext in (".aux", ".log"):
        p = tex_path[:-4] + ext
        if os.path.exists(p):
            os.remove(p)
    doc = pymupdf.open(pdf_path)
    n = len(doc)
    # Also check how many pages page 1 and page 2 occupy by checking where Câu 13.1 appears
    p1_text = doc[0].get_text() if n >= 1 else ""
    p2_text = doc[1].get_text() if n >= 2 else ""
    doc.close()
    return n, ("Câu 13.1" in p2_text and "Câu 13.2" in p2_text and "Câu 11b" in p1_text)


if __name__ == "__main__":
    verify_all()
    # Find largest dotted-line counts that keep strictly 2 pages (Page 1 = C11b, Page 2 = C13.1 & C13.2)
    best_11 = None
    for dk_top, dk_bot in [(11, 11), (10, 11), (10, 10), (9, 10), (9, 9), (8, 9), (8, 8)]:
        n, ok = compile_and_check(build_tex(dk11_top=dk_top, dk11_bot=dk_bot, dk13_1=10, dk13_2=10))
        print(f"Probe P1 (11={dk_top}/{dk_bot}) => {n} pages, split_ok={ok}")
        if n == 2 and ok:
            best_11 = (dk_top, dk_bot)
            break
    assert best_11 is not None

    best_13 = None
    for d1, d2 in [(16, 16), (15, 16), (15, 15), (14, 15), (14, 14), (13, 14), (13, 13), (12, 13), (12, 12)]:
        n, ok = compile_and_check(build_tex(dk11_top=best_11[0], dk11_bot=best_11[1], dk13_1=d1, dk13_2=d2))
        print(f"Probe P2 (11={best_11[0]}/{best_11[1]}, 13={d1}/{d2}) => {n} pages, split_ok={ok}")
        if n == 2 and ok:
            best_13 = (d1, d2)
            break
    assert best_13 is not None
    write_answer_md()
    print(f"FINAL LOP9 BUOI 1 BAI_GIANG: 11={best_11}, 13={best_13} => STRICTLY 2 PAGES!")
