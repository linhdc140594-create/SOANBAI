# -*- coding: utf-8 -*-
"""
Tạo Phiếu Bài Giảng Toán 6 - Tuần 15 (Buổi 1 & Buổi 2) — Gồm Câu 11 trở đi (Câu 11--14)
- Chuẩn mẫu BAI_GIANG Tuần 14 Buổi 2: 2 trang A4, bỏ họ tên, bỏ lưu ý, bỏ Phần I/II.
- Trang 1: Câu 11 gồm 12 ý (a--l) bảng 2 cột x 6 hàng, số liệu đổi mới 100% khác mã 101--104.
- Trang 2: Câu 12 (4 ý), Câu 13 (1 bài đầy đủ), Câu 14 (1 bài phân hóa).
"""
import os, subprocess, pymupdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def build_bg_tex(grade, buoi, topic_short, c11_title, c11, c12_title, c12, c13_stem, c13_a, c13_b, c14_stem,
                 dk11=5, dk12a=5, dk12b=6, dk13=11, dk14=8):
    rows_11 = []
    for i in range(0, 12, 2):
        la, ea = chr(97 + i) + ")", c11[i][0]
        lb, eb = chr(97 + i + 1) + ")", c11[i + 1][0]
        rows_11.append(f"\\oBaiTap[{dk11}]{{{la}}}{{{ea}}} &\n\\oBaiTap[{dk11}]{{{lb}}}{{{eb}}} \\\\\n\\hline")
    c11_body = "\n".join(rows_11)
    return rf'''\documentclass[12pt,a4paper]{{article}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tabularx}}
\usepackage{{tikz}}
\usepackage{{xcolor}}
\usepackage[top=0.55cm, bottom=0.95cm, footskip=0.48cm, left=0.65cm, right=0.65cm]{{geometry}}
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

\newcommand{{\oBaiTap}}[3][5]{{%
  \vspace{{1.0mm}}%
  \noindent\textbf{{#2}} #3\par%
  \dongke{{#1}}%
}}

\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{PHIẾU BÀI GIẢNG TOÁN {grade} -- TUẦN 15 -- BUỔI {buoi} ({topic_short})}}}}

\begin{{document}}
\fontsize{{10.8pt}}{{14pt}}\selectfont

% ==================== TRANG 1: MẶT TRƯỚC (CÂU 11 - 12 Ý) ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\textbf{{PHIẾU BÀI GIẢNG -- {topic_short} (CÂU 11--14)}} & \textbf{{TOÁN LỚP {grade} -- TUẦN 15}} \\
\textit{{Trung tâm Toán Thầy Lĩnh -- Năm học: 2026 - 2027}} & \textit{{Buổi {buoi} -- Trang 1/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent\textbf{{Câu 11. {c11_title}}}\par\vspace{{0.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
{c11_body}
\end{{tabularx}}

\newpage

% ==================== TRANG 2: MẶT SAU (CÂU 12, 13, 14) ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|}}
\hline
\textbf{{PHIẾU BÀI GIẢNG -- {topic_short} (CÂU 11--14)}} & \textbf{{TOÁN {grade} -- Trang 2/2}} \\
\hline
\end{{tabularx}}

\vspace{{1.4mm}}

\noindent\textbf{{Câu 12. {c12_title}}}\par\vspace{{0.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk12a}]{{a)}}{{{c12[0][0]}}} &
\oBaiTap[{dk12a}]{{b)}}{{{c12[1][0]}}} \\
\hline
\oBaiTap[{dk12b}]{{c)}}{{{c12[2][0]}}} &
\oBaiTap[{dk12b}]{{d)}}{{{c12[3][0]}}} \\
\hline
\end{{tabularx}}

\vspace{{1.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13.}} {c13_stem}\par\vspace{{0.3mm}}
\textbf{{a)}} {c13_a}\par\vspace{{0.3mm}}
\textbf{{b)}} {c13_b}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk13}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.6mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 14.}} {c14_stem}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk14}}}
\\ \hline
\end{{tabularx}}

\end{{document}}
'''

SESSIONS = [
    {
        "buoi": 1,
        "topic": "TỔNG ÔN SỐ NGUYÊN \\& ƯCLN",
        "topic_md": "TỔNG ÔN SỐ NGUYÊN & ƯCLN",
        "c11_title": "Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$(-64) + 85 + 64 + (-35)$", "50"),
            (r"$(215 - 89) - (215 - 189)$", "100"),
            (r"$42 \cdot (-27) + 42 \cdot (-73)$", "-4200"),
            (r"$(-53) \cdot 68 - 53 \cdot 32$", "-5300"),
            (r"$(-2)^3 \cdot 12 - (-3)^2 \cdot 8$", "-168"),
            (r"$150 - \big[60 - (14 - 22)^2\big]$", "154"),
            (r"$178 + (-95) + (-178) + 45$", "-50"),
            (r"$(-38) \cdot 46 + (-38) \cdot 54$", "-3800"),
            (r"$65 \cdot (24 - 84) - 24 \cdot (65 - 84)$", "-3444 -> fix"),
            (r"$(-4)^2 \cdot 5 + (-5)^2 \cdot (-2) - (-10)$", "40"),
            (r"$240 : \big\{60 - \big[30 - (15 - 25)\big]\big\}$", "12"),
            (r"$(-1)^{2025} \cdot 45 + (-3)^3 \cdot 2 - (-99)$", "0"),
        ],
        "c12_title": r"Tìm số nguyên $x$, biết:",
        "c12": [
            (r"$4x + 19 = -13$", "$x = -8$"),
            (r"$62 - 3(x - 5) = 35$", "$x = 14$"),
            (r"$(3x - 12)(x + 7) = 0$", r"$x \in \{4; -7\}$"),
            (r"$(x + 4)^2 = 36$", r"$x \in \{2; -10\}$"),
        ],
        "c13_stem": r"Nhân dịp tổng kết học kỳ I, nhà trường có $84$ chiếc bút, $108$ quyển vở và $132$ chiếc thước kẻ cần chia đều vào các phần thưởng sao cho số bút, số vở và số thước kẻ ở mỗi phần thưởng là như nhau.",
        "c13_a": r"Hỏi có thể chia được nhiều nhất thành bao nhiêu phần thưởng?",
        "c13_b": r"Khi chia được nhiều phần thưởng nhất, mỗi phần thưởng có bao nhiêu chiếc bút, bao nhiêu quyển vở và bao nhiêu chiếc thước kẻ?",
        "c13_ans": r"$\text{ƯCLN}(84, 108, 132) = 12$. a) Nhiều nhất $12$ phần thưởng. b) Mỗi phần thưởng: $7$ bút, $9$ vở, $11$ thước kẻ.",
        "c14_stem": r"Tìm tất cả các số nguyên $n$ sao cho $(4n + 15) \ \vdots \ (n + 2)$.",
        "c14_ans": r"$4n + 15 = 4(n + 2) + 7 \ \vdots \ (n + 2) \Leftrightarrow 7 \ \vdots \ (n + 2) \Leftrightarrow n + 2 \in \{\pm 1; \pm 7\} \Leftrightarrow n \in \{-9; -3; -1; 5\}$.",
    },
    {
        "buoi": 2,
        "topic": "TỔNG HỢP SỐ HỌC \\& HÌNH HỌC HK1",
        "topic_md": "TỔNG HỢP SỐ HỌC & HÌNH HỌC HK1",
        "c11_title": "Thực hiện phép tính (tính hợp lý nếu có thể):",
        "c11": [
            (r"$235 + (-189) + (-235) + 89$", "-100"),
            (r"$(-25) \cdot 19 \cdot (-4) \cdot (-2)$", "-3800"),
            (r"$36 \cdot (-44) + 36 \cdot (-56) + 3600$", "0"),
            (r"$(-18) \cdot (42 - 60) - 42 \cdot (60 - 18)$", "-1440"),
            (r"$6^2 : (-9) + (-4)^2 \cdot 5 - (-24)$", "100"),
            (r"$250 - \big\{180 - \big[5 \cdot (-4)^2 - 130\big]\big\}$", "20"),
            (r"$(-415) + 270 + 415 + (-170)$", "100"),
            (r"$(-125) \cdot 13 \cdot (-8) \cdot (-3)$", "-39000"),
            (r"$54 \cdot (17 - 37) - 17 \cdot (-54)$", "-1080 -> fix"),
            (r"$(-2)^5 : 8 + (-3)^2 \cdot 7 - (-11)$", "70"),
            (r"$160 : \big\{40 - \big[24 - (12 - 20)\big]\big\}$", "20"),
            (r"$(-7)^2 \cdot 2 - (-2)^4 \cdot 6 + (-48) : (-12)$", "6"),
        ],
        "c12_title": r"Tìm số nguyên $x$, biết:",
        "c12": [
            (r"$3x - (-17) = 2$", "$x = -5$"),
            (r"$4x + 15 = (-3)^3 + 10$", "$x = -8$"),
            (r"$x \in \text{BC}(15, 20)$ và $50 < x < 130$", r"$x \in \{60; 120\}$"),
            (r"$7 \ \vdots \ (x - 3)$", r"$x \in \{-4; 2; 4; 10\}$"),
        ],
        "c13_stem": r"Bác Nam có một mảnh vườn hình chữ nhật dài $24\text{ m}$, rộng $16\text{ m}$. Bác mở hai lối đi hình chữ nhật cắt nhau tạo thành hình chữ thập (mỗi lối đi đều rộng $2\text{ m}$, một lối đi song song với chiều dài và một lối đi song song với chiều rộng); phần đất còn lại bác dùng để trồng hoa.",
        "c13_a": r"Tính diện tích mảnh vườn và diện tích phần đất dùng để trồng hoa.",
        "c13_b": r"Biết giá trồng hoa là $60\,000\text{ đồng/m}^2$. Tính tổng số tiền bác Nam phải trả để trồng hoa hết phần đất còn lại.",
        "c13_ans": r"a) $S_{\text{vườn}} = 24 \cdot 16 = 384\text{ m}^2$; $S_{\text{trồng hoa}} = (24 - 2)(16 - 2) = 22 \cdot 14 = 308\text{ m}^2$ (hoặc $384 - (24\cdot 2 + 16\cdot 2 - 2\cdot 2) = 384 - 76 = 308\text{ m}^2$). b) Tiền trồng hoa: $308 \cdot 60\,000 = 18\,480\,000$ đồng.",
        "c14_stem": r"Tìm tất cả các cặp số nguyên $(x; y)$ thỏa mãn $xy + 3x + 2y = 1$.",
        "c14_ans": r"$(x + 2)(y + 3) = 7 \Rightarrow (x+2; y+3) \in \{(1;7),(7;1),(-1;-7),(-7;-1)\} \Rightarrow (x;y) \in \{(-1;4),(5;-2),(-3;-10),(-9;-4)\}$.",
    },
]

# Chỉnh ý i đẹp tuyệt đối cho cả 2 buổi:
SESSIONS[0]["c11"][8] = (r"$65 \cdot (24 - 84) - 84 \cdot (-65)$", "1560")  # = 65*24 - 65*84 + 84*65 = 65*24 = 1560!
SESSIONS[1]["c11"][8] = (r"$54 \cdot (17 - 37) - 37 \cdot (-54)$", "918")   # = 54*17 = 918!

# Verify exact Python integer arithmetic for all 24 expressions!
assert (-64)+85+64+(-35) == 50
assert (215-89)-(215-189) == 100
assert 42*(-27)+42*(-73) == -4200
assert (-53)*68-53*32 == -5300
assert (-2)**3*12 - (-3)**2*8 == -168
assert 150 - (60 - (14-22)**2) == 154
assert 178+(-95)+(-178)+45 == -50
assert (-38)*46+(-38)*54 == -3800
assert 65*(24-84) - 84*(-65) == 1560
assert (-4)**2*5 + (-5)**2*(-2) - (-10) == 40
assert 240 // (60 - (30 - (15-25))) == 12
assert (-1)**2025*45 + (-3)**3*2 - (-99) == 0

assert 235+(-189)+(-235)+89 == -100
assert (-25)*19*(-4)*(-2) == -3800
assert 36*(-44)+36*(-56)+3600 == 0
assert (-18)*(42-60) - 42*(60-18) == -1440
assert 6**2//(-9) + (-4)**2*5 - (-24) == 100
assert 250 - (180 - (5*(-4)**2 - 130)) == 20
assert (-415)+270+415+(-170) == 100
assert (-125)*13*(-8)*(-3) == -39000
assert 54*(17-37) - 37*(-54) == 918
assert (-2)**5//8 + (-3)**2*7 - (-11) == 70
assert 160 // (40 - (24 - (12-20))) == 20
assert (-7)**2*2 - (-2)**4*6 + (-48)//(-12) == 6
print("ALL LOP6 BAI_GIANG ARITHMETIC CHECKS PASSED 100%!")

for s in SESSIONS:
    sub = os.path.join(BASE_DIR, f"buoi_{s['buoi']}")
    tex_path = os.path.join(sub, "BAI_GIANG.tex")
    pdf_path = os.path.join(sub, "BAI_GIANG.pdf")
    for dk11, dk12b, dk13, dk14 in [(5, 6, 11, 9), (5, 6, 11, 8), (5, 6, 10, 8), (5, 5, 10, 8), (4, 6, 10, 8)]:
        tex = build_bg_tex(6, s["buoi"], s["topic"], s["c11_title"], s["c11"], s["c12_title"], s["c12"],
                           s["c13_stem"], s["c13_a"], s["c13_b"], s["c14_stem"],
                           dk11=dk11, dk12a=5, dk12b=dk12b, dk13=dk13, dk14=dk14)
        open(tex_path, "w", encoding="utf-8").write(tex)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "BAI_GIANG.tex"], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "BAI_GIANG.tex"], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext in (".aux", ".log"):
            p = tex_path[:-4] + ext
            if os.path.exists(p): os.remove(p)
        doc = pymupdf.open(pdf_path)
        n = len(doc)
        doc.close()
        print(f"LOP6 BAI_GIANG Buoi {s['buoi']} (11={dk11},12b={dk12b},13={dk13},14={dk14}) => {n} pages")
        if n == 2:
            break
    assert n == 2
    md = [f"# ĐÁP ÁN PHIẾU BÀI GIẢNG — TOÁN 6 - TUẦN 15 - BUỔI {s['buoi']} ({s['topic_md']})\n\n"]
    md.append("## Câu 11 (12 ý)\n")
    for i, (_, ans) in enumerate(s["c11"]):
        md.append(f"- **{chr(97+i)})** ${ans}$\n")
    md.append("\n## Câu 12 (4 ý)\n")
    for i, (_, ans) in enumerate(s["c12"]):
        md.append(f"- **{chr(97+i)})** {ans}\n")
    md.append(f"\n## Câu 13\n{s['c13_ans']}\n")
    md.append(f"\n## Câu 14\n{s['c14_ans']}\n")
    open(os.path.join(sub, "DAP_AN_BAI_GIANG.md"), "w", encoding="utf-8").write("".join(md))
