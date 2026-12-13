# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 9 - Tuần 15 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md + chuẩn riêng Toán 9 (đồng bộ Tuần 14):
- Header 3 cột (Họ & Tên | Mã HS 4 ô | <MÃ> - 1/2), Footer căn giữa đáy trang.
- 10 câu \shortans 1 dòng thẳng cột.
- Trang 1: Câu 11 (2,5đ) bảng 2 cột (11a: Hệ PT; 11b: Rút gọn căn thuần túy).
- Trang 2: Câu 12 (2,5đ) Lập hệ PT 2 cột \dongkeHaiCot + Câu 13 (2,5đ) Hình học Đường tròn KHÔNG vẽ hình 2 cột \dongkeHaiCot.
- Chính xác 8 trang PDF / buổi.
"""
import os, shutil, subprocess, pymupdf, sympy as sp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EX_TEST_SRC = r"d:\GitHub\SOANBAI-main\LOP6\2_CHK_1\TUAN_15\buoi_1\ex_test.sty"

PREAMBLE = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage{fancyhdr}
\usepackage[dethi]{ex_test}

\SAOPTN{widthSA=2.6,heightSA=0.62}
\setlength{\parskip}{0pt}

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

\newcommand{\oBaiTap}[3][19]{%
  \vspace{1.0mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\newcommand{\oMaHS}{%
  \begin{tikzpicture}[baseline=-0.35em]
    \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
    \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
    \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
    \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
  \end{tikzpicture}%
}

\begin{document}
'''

def build_tex(buoi_num, codes_data, dk11=19, dk12=15, dk13=15):
    parts = [PREAMBLE, rf'''\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{TOÁN 9 - TUẦN 15 - BUỔI {buoi_num}}}}}
''']
    for idx, d in enumerate(codes_data):
        code = d["code"]
        if idx > 0:
            parts.append("\\newpage\n")
        parts.append(rf'''% ==================== MA DE {code} - TRANG 1/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 1}} \\
\hline
\end{{tabularx}}

\vspace{{1.0mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|p{{3.2cm}}|X|}}
\hline
\centering\textbf{{ĐIỂM SỐ}} & \centering\textbf{{LỜI NHẬN XÉT CỦA THẦY CÔ}} \tabularnewline
\hline
\rule{{0pt}}{{1.8cm}} & \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.0mm}}
''')
        for qi, (qtext, qans) in enumerate(d["short"], 1):
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qtext} \\shortans{{{qans}}}\\par\\vspace{{0.7mm}}\n")
        parts.append(rf'''\vspace{{0.8mm}}
\noindent\textbf{{Câu 11 (2,5 điểm).}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk11}]{{a) (1,25 điểm)}}{{{d["c11a_q"]}}} &
\oBaiTap[{dk11}]{{b) (1,25 điểm)}}{{{d["c11b_q"]}}} \tabularnewline
\hline
\end{{tabularx}}

\newpage
% ==================== MA DE {code} - TRANG 2/2 ====================
\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|c|c|}}
\hline
\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{code} - 2}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 12 (2,5 điểm).}} {d["c12_q"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{{dk12}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13 (2,5 điểm).}} {d["c13_stem"]}\par\vspace{{0.3mm}}
\textbf{{a) (1,25 điểm)}} {d["c13_a"]}\par\vspace{{0.3mm}}
\textbf{{b) (1,25 điểm)}} {d["c13_b"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongkeHaiCot{{{dk13}}}
\\ \hline
\end{{tabularx}}
''')
    parts.append("\\end{document}\n")
    return "".join(parts)

# ==================== BUỔI 1: CĂN THỨC, HỆ PT, VƯỢT MỨC % & TIẾP TUYẾN OH·OM=R² ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{2x - 6}$ là:", r"x \ge 3"),
            (r"Giá trị của biểu thức $\sqrt{(3 - \sqrt{5})^2} + \sqrt[3]{-8}$ là:", r"1 - \sqrt{5}"),
            (r"Nghiệm lớn của phương trình $(x - 4)(2x + 3) = 0$ là:", "4"),
            (r"Nghiệm của bất phương trình $3x - 12 \le 0$ là:", r"x \le 4"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 6, AC = 8$. Giá trị $\sin B$ là:", r"\dfrac{4}{5}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 10\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"5\text{ cm}"),
            (r"Trong $(O; 5\text{ cm})$, dây $AB$ cách $O$ là $3\text{ cm}$. Độ dài dây $AB$ là:", r"8\text{ cm}"),
            (r"$(O; 6\text{ cm})$ và đường thẳng $d$ cách $O$ là $4\text{ cm}$ có mấy điểm chung?", "2"),
            (r"Độ dài cung tròn $60^\circ$ của đường tròn $(O; 6\text{ cm})$ là:", r"2\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $60^\circ$ bán kính $R = 6\text{ cm}$ là:", r"6\pi\text{ cm}^2"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} 2x + y = 8 \\ 3x - y = 7 \end{cases}$",
        "c11a_a": r"$(x; y) = (3; 2)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} + 2} - \dfrac{1}{x + 2\sqrt{x}}\right) : \dfrac{\sqrt{x} - 1}{2\sqrt{x} + 4}$ với $x > 0, x \ne 1$.",
        "c11b_a": r"$P = \dfrac{2}{\sqrt{x}}$",
        "c12_q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $600$ sản phẩm. Khi thực hiện, tổ I vượt mức $10\%$ và tổ II vượt mức $20\%$ so với kế hoạch nên cả hai tổ làm được $680$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
        "c12_a": r"Hệ $\begin{cases} x + y = 600 \\ 1{,}1x + 1{,}2y = 680 \end{cases} \Rightarrow x = 400, y = 200$ (sản phẩm).",
        "c13_stem": r"Từ điểm $M$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $MA, MB$ với $(O)$ ($A, B$ là các tiếp điểm). Gọi $H$ là giao điểm của $OM$ và $AB$.",
        "c13_a": r"Chứng minh rằng bốn điểm $M, A, O, B$ cùng thuộc một đường tròn và $OM \perp AB$ tại $H$.",
        "c13_b": r"Chứng minh rằng $OH \cdot OM = R^2$ và $MA^2 = MH \cdot MO$.",
        "c13_a_sol": r"a) $\widehat{MAO}=\widehat{MBO}=90^\circ \Rightarrow M, A, O, B$ cùng thuộc đường tròn đường kính $OM$; $MA=MB, OA=OB \Rightarrow OM$ là trung trực $AB \Rightarrow OM \perp AB$ tại $H$. b) $\triangle OHA \backsim \triangle OAM$ (g.g) $\Rightarrow OH \cdot OM = OA^2 = R^2$; $\triangle MHA \backsim \triangle MAO$ (g.g) $\Rightarrow MA^2 = MH \cdot MO$.",
    },
    {
        "code": "102",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{3x - 12}$ là:", r"x \ge 4"),
            (r"Giá trị của biểu thức $\sqrt{(4 - \sqrt{7})^2} + \sqrt[3]{-27}$ là:", r"1 - \sqrt{7}"),
            (r"Nghiệm lớn của phương trình $(x - 5)(3x + 2) = 0$ là:", "5"),
            (r"Nghiệm của bất phương trình $2x - 10 \le 0$ là:", r"x \le 5"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 8, AC = 6$. Giá trị $\sin B$ là:", r"\dfrac{3}{5}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 12\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"6\text{ cm}"),
            (r"Trong $(O; 10\text{ cm})$, dây $AB$ cách $O$ là $6\text{ cm}$. Độ dài dây $AB$ là:", r"16\text{ cm}"),
            (r"$(O; 5\text{ cm})$ và đường thẳng $d$ cách $O$ là $5\text{ cm}$ có mấy điểm chung?", "1"),
            (r"Độ dài cung tròn $90^\circ$ của đường tròn $(O; 8\text{ cm})$ là:", r"4\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $90^\circ$ bán kính $R = 8\text{ cm}$ là:", r"16\pi\text{ cm}^2"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} 3x + y = 10 \\ 2x - y = 5 \end{cases}$",
        "c11a_a": r"$(x; y) = (3; 1)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} + 1} - \dfrac{1}{x + \sqrt{x}}\right) : \dfrac{\sqrt{x} - 1}{2\sqrt{x} + 2}$ với $x > 0, x \ne 1$.",
        "c11b_a": r"$P = \dfrac{2}{\sqrt{x}}$",
        "c12_q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $700$ sản phẩm. Khi thực hiện, tổ I vượt mức $10\%$ và tổ II vượt mức $15\%$ so với kế hoạch nên cả hai tổ làm được $790$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
        "c12_a": r"Hệ $\begin{cases} x + y = 700 \\ 1{,}1x + 1{,}15y = 790 \end{cases} \Rightarrow x = 300, y = 400$ (sản phẩm).",
        "c13_stem": r"Từ điểm $S$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $SA, SB$ với $(O)$ ($A, B$ là các tiếp điểm). Gọi $K$ là giao điểm của $OS$ và $AB$.",
        "c13_a": r"Chứng minh rằng bốn điểm $S, A, O, B$ cùng thuộc một đường tròn và $OS \perp AB$ tại $K$.",
        "c13_b": r"Chứng minh rằng $OK \cdot OS = R^2$ và $SA^2 = SK \cdot SO$.",
        "c13_a_sol": r"a) $S, A, O, B$ cùng thuộc đường tròn đường kính $OS$; $OS \perp AB$ tại $K$. b) $\triangle OKA \backsim \triangle OAS \Rightarrow OK \cdot OS = R^2$; $\triangle SKA \backsim \triangle SAO \Rightarrow SA^2 = SK \cdot SO$.",
    },
    {
        "code": "103",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{4x - 20}$ là:", r"x \ge 5"),
            (r"Giá trị của biểu thức $\sqrt{(5 - \sqrt{6})^2} + \sqrt[3]{-64}$ là:", r"1 - \sqrt{6}"),
            (r"Nghiệm lớn của phương trình $(x - 6)(2x + 5) = 0$ là:", "6"),
            (r"Nghiệm của bất phương trình $4x - 12 \le 0$ là:", r"x \le 3"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 5, AC = 12$. Giá trị $\sin B$ là:", r"\dfrac{12}{13}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 14\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"7\text{ cm}"),
            (r"Trong $(O; 13\text{ cm})$, dây $AB$ cách $O$ là $5\text{ cm}$. Độ dài dây $AB$ là:", r"24\text{ cm}"),
            (r"$(O; 4\text{ cm})$ và đường thẳng $d$ cách $O$ là $6\text{ cm}$ có mấy điểm chung?", "0"),
            (r"Độ dài cung tròn $120^\circ$ của đường tròn $(O; 6\text{ cm})$ là:", r"4\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $120^\circ$ bán kính $R = 6\text{ cm}$ là:", r"12\pi\text{ cm}^2"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} 4x + y = 11 \\ x - y = 4 \end{cases}$",
        "c11a_a": r"$(x; y) = (3; -1)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} + 3} - \dfrac{1}{x + 3\sqrt{x}}\right) : \dfrac{\sqrt{x} - 1}{3\sqrt{x} + 9}$ với $x > 0, x \ne 1$.",
        "c11b_a": r"$P = \dfrac{3}{\sqrt{x}}$",
        "c12_q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $800$ sản phẩm. Khi thực hiện, tổ I vượt mức $15\%$ và tổ II vượt mức $20\%$ so với kế hoạch nên cả hai tổ làm được $940$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
        "c12_a": r"Hệ $\begin{cases} x + y = 800 \\ 1{,}15x + 1{,}2y = 940 \end{cases} \Rightarrow x = 400, y = 400$ (sản phẩm).",
        "c13_stem": r"Từ điểm $P$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $PC, PD$ với $(O)$ ($C, D$ là các tiếp điểm). Gọi $I$ là giao điểm của $OP$ và $CD$.",
        "c13_a": r"Chứng minh rằng bốn điểm $P, C, O, D$ cùng thuộc một đường tròn và $OP \perp CD$ tại $I$.",
        "c13_b": r"Chứng minh rằng $OI \cdot OP = R^2$ và $PC^2 = PI \cdot PO$.",
        "c13_a_sol": r"a) $P, C, O, D$ cùng thuộc đường tròn đường kính $OP$; $OP \perp CD$ tại $I$. b) $\triangle OIC \backsim \triangle OCP \Rightarrow OI \cdot OP = R^2$; $\triangle PIC \backsim \triangle PCO \Rightarrow PC^2 = PI \cdot PO$.",
    },
    {
        "code": "104",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{5x - 10}$ là:", r"x \ge 2"),
            (r"Giá trị của biểu thức $\sqrt{(3 - \sqrt{2})^2} + \sqrt[3]{-1}$ là:", r"2 - \sqrt{2}"),
            (r"Nghiệm lớn của phương trình $(x - 7)(4x + 1) = 0$ là:", "7"),
            (r"Nghiệm của bất phương trình $5x - 30 \le 0$ là:", r"x \le 6"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 12, AC = 5$. Giá trị $\sin B$ là:", r"\dfrac{5}{13}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 16\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"8\text{ cm}"),
            (r"Trong $(O; 5\text{ cm})$, dây $AB$ cách $O$ là $4\text{ cm}$. Độ dài dây $AB$ là:", r"6\text{ cm}"),
            (r"$(O; 7\text{ cm})$ và đường thẳng $d$ cách $O$ là $5\text{ cm}$ có mấy điểm chung?", "2"),
            (r"Độ dài cung tròn $45^\circ$ của đường tròn $(O; 8\text{ cm})$ là:", r"2\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $45^\circ$ bán kính $R = 8\text{ cm}$ là:", r"8\pi\text{ cm}^2"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} x + 2y = 8 \\ 3x - 2y = 8 \end{cases}$",
        "c11a_a": r"$(x; y) = (4; 2)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{1}{\sqrt{x} + 4} - \dfrac{1}{x + 4\sqrt{x}}\right) : \dfrac{\sqrt{x} - 1}{4\sqrt{x} + 16}$ với $x > 0, x \ne 1$.",
        "c11b_a": r"$P = \dfrac{4}{\sqrt{x}}$",
        "c12_q": r"Theo kế hoạch, hai tổ sản xuất phải làm tổng cộng $900$ sản phẩm. Khi thực hiện, tổ I vượt mức $10\%$ và tổ II vượt mức $20\%$ so với kế hoạch nên cả hai tổ làm được $1030$ sản phẩm. Tính số sản phẩm mỗi tổ phải làm theo kế hoạch.",
        "c12_a": r"Hệ $\begin{cases} x + y = 900 \\ 1{,}1x + 1{,}2y = 1030 \end{cases} \Rightarrow x = 500, y = 400$ (sản phẩm).",
        "c13_stem": r"Từ điểm $K$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $KE, KF$ với $(O)$ ($E, F$ là các tiếp điểm). Gọi $M$ là giao điểm của $OK$ và $EF$.",
        "c13_a": r"Chứng minh rằng bốn điểm $K, E, O, F$ cùng thuộc một đường tròn và $OK \perp EF$ tại $M$.",
        "c13_b": r"Chứng minh rằng $OM \cdot OK = R^2$ và $KE^2 = KM \cdot KO$.",
        "c13_a_sol": r"a) $K, E, O, F$ cùng thuộc đường tròn đường kính $OK$; $OK \perp EF$ tại $M$. b) $\triangle OME \backsim \triangle OEK \Rightarrow OM \cdot OK = R^2$; $\triangle KME \backsim \triangle KEO \Rightarrow KE^2 = KM \cdot KO$.",
    },
]

# ==================== BUỔI 2: CĂN MẪU x-k², CANÔ XUÔI/NGƯỢC & TIẾP TUYẾN SONG SONG ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Trục căn thức ở mẫu biểu thức $\dfrac{6}{\sqrt{3}}$ ta được:", r"2\sqrt{3}"),
            (r"Giá trị của biểu thức $\sqrt[3]{27} - \sqrt[3]{-64}$ là:", "7"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 7 \\ x - y = 3 \end{cases}$ là:", "(5; 2)"),
            (r"Nghiệm của bất phương trình $-2x + 8 > 0$ là:", r"x < 4"),
            (r"Giá trị của $\tan 45^\circ + \cos 60^\circ$ là:", r"\dfrac{3}{2}"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 6\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $BC$ là:", r"12\text{ cm}"),
            (r"$(O; 5\text{ cm})$ và $(O'; 3\text{ cm})$ tiếp xúc ngoài thì $OO'$ bằng:", r"8\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 60^\circ$. Số đo $\widehat{AOB}$ là:", r"120^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 5\text{ cm})$ và $(O; 3\text{ cm})$ là:", r"16\pi\text{ cm}^2"),
            (r"Góc ở tâm chắn cung $AB$ là $80^\circ$. Góc nội tiếp chắn cung $AB$ là:", r"40^\circ"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} 2x + 3y = 12 \\ x - y = 1 \end{cases}$",
        "c11a_a": r"$(x; y) = (3; 2)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{2}{\sqrt{x} - 2} - \dfrac{\sqrt{x} + 4}{x - 4}\right) : \dfrac{\sqrt{x}}{\sqrt{x} + 2}$ với $x > 0, x \ne 4$.",
        "c11b_a": r"$P = \dfrac{1}{\sqrt{x} - 2}$",
        "c12_q": r"Một ca nô chạy trên sông xuôi dòng $60\text{ km}$ và ngược dòng $60\text{ km}$ hết tổng thời gian $5$ giờ. Cũng trên khúc sông đó, ca nô chạy xuôi dòng $90\text{ km}$ và ngược dòng $40\text{ km}$ hết tổng thời gian $5$ giờ. Tính vận tốc riêng của ca nô và vận tốc dòng nước.",
        "c12_a": r"$v_{\text{xuôi}} = 30\text{ km/h}, v_{\text{ngược}} = 20\text{ km/h} \Rightarrow v_{\text{canô}} = 25\text{ km/h},\; v_{\text{nước}} = 5\text{ km/h}$.",
        "c13_stem": r"Cho nửa đường tròn tâm $O$ đường kính $AB = 2R$. Kẻ hai tiếp tuyến $Ax, By$ với nửa đường tròn ($Ax, By$ cùng thuộc nửa mặt phẳng bờ $AB$ chứa nửa đường tròn). Lấy điểm $M$ thuộc nửa đường tròn ($M \ne A, B$), tiếp tuyến tại $M$ cắt $Ax, By$ lần lượt tại $C$ và $D$.",
        "c13_a": r"Chứng minh rằng $\widehat{COD} = 90^\circ$ và $CD = AC + BD$.",
        "c13_b": r"Chứng minh rằng $AC \cdot BD = R^2$ và đường tròn đường kính $CD$ tiếp xúc với $AB$ tại $O$.",
        "c13_a_sol": r"a) $OC, OD$ là phân giác hai góc kề bù $\widehat{AOM}, \widehat{MOB} \Rightarrow \widehat{COD}=90^\circ$; $CM=AC, DM=BD$ và $M$ giữa $C, D \Rightarrow CD=AC+BD$. b) $\triangle ACO \backsim \triangle BOD$ (g.g) $\Rightarrow AC\cdot BD = AO\cdot BO = R^2$; gọi $I$ trung điểm $CD \Rightarrow IO = \frac{CD}{2} \Rightarrow O \in (I; \frac{CD}{2})$ và $OI$ đường trung bình hình thang $ACDB \Rightarrow OI \parallel AC \perp AB \Rightarrow$ tiếp xúc $AB$ tại $O$.",
    },
    {
        "code": "102",
        "short": [
            (r"Trục căn thức ở mẫu biểu thức $\dfrac{10}{\sqrt{5}}$ ta được:", r"2\sqrt{5}"),
            (r"Giá trị của biểu thức $\sqrt[3]{64} - \sqrt[3]{-27}$ là:", "7"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 9 \\ x - y = 1 \end{cases}$ là:", "(5; 4)"),
            (r"Nghiệm của bất phương trình $-3x + 15 > 0$ là:", r"x < 5"),
            (r"Giá trị của $\tan 45^\circ + \sin 30^\circ$ là:", r"\dfrac{3}{2}"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 7\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $BC$ là:", r"14\text{ cm}"),
            (r"$(O; 7\text{ cm})$ và $(O'; 4\text{ cm})$ tiếp xúc ngoài thì $OO'$ bằng:", r"11\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 70^\circ$. Số đo $\widehat{AOB}$ là:", r"110^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 6\text{ cm})$ và $(O; 4\text{ cm})$ là:", r"20\pi\text{ cm}^2"),
            (r"Góc ở tâm chắn cung $AB$ là $100^\circ$. Góc nội tiếp chắn cung $AB$ là:", r"50^\circ"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} 3x + 2y = 14 \\ x - y = 3 \end{cases}$",
        "c11a_a": r"$(x; y) = (4; 1)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{2}{\sqrt{x} - 3} - \dfrac{\sqrt{x} + 6}{x - 9}\right) : \dfrac{\sqrt{x}}{\sqrt{x} + 3}$ với $x > 0, x \ne 9$.",
        "c11b_a": r"$P = \dfrac{1}{\sqrt{x} - 3}$",
        "c12_q": r"Một ca nô chạy trên sông xuôi dòng $48\text{ km}$ và ngược dòng $54\text{ km}$ hết tổng thời gian $5$ giờ. Cũng trên khúc sông đó, ca nô chạy xuôi dòng $72\text{ km}$ và ngược dòng $36\text{ km}$ hết tổng thời gian $5$ giờ. Tính vận tốc riêng của ca nô và vận tốc dòng nước.",
        "c12_a": r"$v_{\text{xuôi}} = 24\text{ km/h}, v_{\text{ngược}} = 18\text{ km/h} \Rightarrow v_{\text{canô}} = 21\text{ km/h},\; v_{\text{nước}} = 3\text{ km/h}$.",
        "c13_stem": r"Cho nửa đường tròn tâm $O$ đường kính $MN = 2R$. Kẻ hai tiếp tuyến $Mx, Ny$ với nửa đường tròn ($Mx, Ny$ cùng thuộc nửa mặt phẳng bờ $MN$ chứa nửa đường tròn). Lấy điểm $K$ thuộc nửa đường tròn ($K \ne M, N$), tiếp tuyến tại $K$ cắt $Mx, Ny$ lần lượt tại $P$ và $Q$.",
        "c13_a": r"Chứng minh rằng $\widehat{POQ} = 90^\circ$ và $PQ = MP + NQ$.",
        "c13_b": r"Chứng minh rằng $MP \cdot NQ = R^2$ và đường tròn đường kính $PQ$ tiếp xúc với $MN$ tại $O$.",
        "c13_a_sol": r"a) $\widehat{POQ}=90^\circ$ và $PQ = PK + KQ = MP + NQ$. b) $\triangle PMO \backsim \triangle ONQ \Rightarrow MP \cdot NQ = R^2$; gọi $I$ trung điểm $PQ \Rightarrow IO = \frac{PQ}{2}$ và $OI \perp MN$ tại $O$.",
    },
    {
        "code": "103",
        "short": [
            (r"Trục căn thức ở mẫu biểu thức $\dfrac{8}{\sqrt{2}}$ ta được:", r"4\sqrt{2}"),
            (r"Giá trị của biểu thức $\sqrt[3]{125} - \sqrt[3]{-8}$ là:", "7"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 8 \\ x - y = 4 \end{cases}$ là:", "(6; 2)"),
            (r"Nghiệm của bất phương trình $-4x + 12 > 0$ là:", r"x < 3"),
            (r"Giá trị của $\cot 45^\circ + \cos 60^\circ$ là:", r"\dfrac{3}{2}"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 8\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $BC$ là:", r"16\text{ cm}"),
            (r"$(O; 9\text{ cm})$ và $(O'; 5\text{ cm})$ tiếp xúc trong thì $OO'$ bằng:", r"4\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 50^\circ$. Số đo $\widehat{AOB}$ là:", r"130^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 5\text{ cm})$ và $(O; 2\text{ cm})$ là:", r"21\pi\text{ cm}^2"),
            (r"Góc ở tâm chắn cung $AB$ là $120^\circ$. Góc nội tiếp chắn cung $AB$ là:", r"60^\circ"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} 2x + 5y = 16 \\ x - y = 1 \end{cases}$",
        "c11a_a": r"$(x; y) = (3; 2)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{2}{\sqrt{x} - 1} - \dfrac{\sqrt{x} + 2}{x - 1}\right) : \dfrac{\sqrt{x}}{\sqrt{x} + 1}$ với $x > 0, x \ne 1$.",
        "c11b_a": r"$P = \dfrac{1}{\sqrt{x} - 1}$",
        "c12_q": r"Một ca nô chạy trên sông xuôi dòng $50\text{ km}$ và ngược dòng $45\text{ km}$ hết tổng thời gian $5$ giờ. Cũng trên khúc sông đó, ca nô chạy xuôi dòng $75\text{ km}$ và ngược dòng $30\text{ km}$ hết tổng thời gian $5$ giờ. Tính vận tốc riêng của ca nô và vận tốc dòng nước.",
        "c12_a": r"$v_{\text{xuôi}} = 25\text{ km/h}, v_{\text{ngược}} = 15\text{ km/h} \Rightarrow v_{\text{canô}} = 20\text{ km/h},\; v_{\text{nước}} = 5\text{ km/h}$.",
        "c13_stem": r"Cho nửa đường tròn tâm $O$ đường kính $EF = 2R$. Kẻ hai tiếp tuyến $Ex, Fy$ với nửa đường tròn ($Ex, Fy$ cùng thuộc nửa mặt phẳng bờ $EF$ chứa nửa đường tròn). Lấy điểm $H$ thuộc nửa đường tròn ($H \ne E, F$), tiếp tuyến tại $H$ cắt $Ex, Fy$ lần lượt tại $A$ và $B$.",
        "c13_a": r"Chứng minh rằng $\widehat{AOB} = 90^\circ$ và $AB = EA + FB$.",
        "c13_b": r"Chứng minh rằng $EA \cdot FB = R^2$ và đường tròn đường kính $AB$ tiếp xúc với $EF$ tại $O$.",
        "c13_a_sol": r"a) $\widehat{AOB}=90^\circ$ và $AB = AH + HB = EA + FB$. b) $\triangle AEO \backsim \triangle OFB \Rightarrow EA \cdot FB = R^2$; gọi $I$ trung điểm $AB \Rightarrow IO = \frac{AB}{2}$ và $OI \perp EF$ tại $O$.",
    },
    {
        "code": "104",
        "short": [
            (r"Trục căn thức ở mẫu biểu thức $\dfrac{12}{\sqrt{6}}$ ta được:", r"2\sqrt{6}"),
            (r"Giá trị của biểu thức $\sqrt[3]{8} - \sqrt[3]{-125}$ là:", "7"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 10 \\ x - y = 2 \end{cases}$ là:", "(6; 4)"),
            (r"Nghiệm của bất phương trình $-5x + 30 > 0$ là:", r"x < 6"),
            (r"Giá trị của $\cot 45^\circ + \sin 30^\circ$ là:", r"\dfrac{3}{2}"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 9\text{ cm}, \widehat{B} = 60^\circ$. Độ dài $BC$ là:", r"18\text{ cm}"),
            (r"$(O; 10\text{ cm})$ và $(O'; 3\text{ cm})$ tiếp xúc trong thì $OO'$ bằng:", r"7\text{ cm}"),
            (r"Hai tiếp tuyến $MA, MB$ của $(O)$ có $\widehat{AMB} = 80^\circ$. Số đo $\widehat{AOB}$ là:", r"100^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 7\text{ cm})$ và $(O; 5\text{ cm})$ là:", r"24\pi\text{ cm}^2"),
            (r"Góc ở tâm chắn cung $AB$ là $70^\circ$. Góc nội tiếp chắn cung $AB$ là:", r"35^\circ"),
        ],
        "c11a_q": r"Giải hệ phương trình: $\begin{cases} 3x + 4y = 20 \\ x - y = 2 \end{cases}$",
        "c11a_a": r"$(x; y) = (4; 2)$",
        "c11b_q": r"Rút gọn biểu thức $P = \left(\dfrac{2}{\sqrt{x} - 4} - \dfrac{\sqrt{x} + 8}{x - 16}\right) : \dfrac{\sqrt{x}}{\sqrt{x} + 4}$ với $x > 0, x \ne 16$.",
        "c11b_a": r"$P = \dfrac{1}{\sqrt{x} - 4}$",
        "c12_q": r"Một ca nô chạy trên sông xuôi dòng $72\text{ km}$ và ngược dòng $72\text{ km}$ hết tổng thời gian $5$ giờ. Cũng trên khúc sông đó, ca nô chạy xuôi dòng $108\text{ km}$ và ngược dòng $48\text{ km}$ hết tổng thời gian $5$ giờ. Tính vận tốc riêng của ca nô và vận tốc dòng nước.",
        "c12_a": r"$v_{\text{xuôi}} = 36\text{ km/h}, v_{\text{ngược}} = 24\text{ km/h} \Rightarrow v_{\text{canô}} = 30\text{ km/h},\; v_{\text{nước}} = 6\text{ km/h}$.",
        "c13_stem": r"Cho nửa đường tròn tâm $O$ đường kính $PQ = 2R$. Kẻ hai tiếp tuyến $Px, Qy$ với nửa đường tròn ($Px, Qy$ cùng thuộc nửa mặt phẳng bờ $PQ$ chứa nửa đường tròn). Lấy điểm $I$ thuộc nửa đường tròn ($I \ne P, Q$), tiếp tuyến tại $I$ cắt $Px, Qy$ lần lượt tại $C$ và $D$.",
        "c13_a": r"Chứng minh rằng $\widehat{COD} = 90^\circ$ và $CD = PC + QD$.",
        "c13_b": r"Chứng minh rằng $PC \cdot QD = R^2$ và đường tròn đường kính $CD$ tiếp xúc với $PQ$ tại $O$.",
        "c13_a_sol": r"a) $\widehat{COD}=90^\circ$ và $CD = CI + ID = PC + QD$. b) $\triangle CPO \backsim \triangle OQD \Rightarrow PC \cdot QD = R^2$; gọi $K$ trung điểm $CD \Rightarrow KO = \frac{CD}{2}$ và $OK \perp PQ$ tại $O$.",
    },
]

def write_answer_md(buoi_num, codes_data, out_path):
    lines = [f"# ĐÁP ÁN & THANG ĐIỂM — TOÁN 9 - TUẦN 15 - BUỔI {buoi_num}\n\n"]
    lines.append("## I. BẢNG ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 điểm — mỗi câu 0,25đ)\n\n")
    lines.append("| Câu | Mã 101 | Mã 102 | Mã 103 | Mã 104 |\n| :---: | :---: | :---: | :---: | :---: |\n")
    for i in range(10):
        row = [f"**{i+1}**"] + [f"${d['short'][i][1]}$" if any(c in d['short'][i][1] for c in "\\^_x") else d['short'][i][1] for d in codes_data]
        lines.append("| " + " | ".join(row) + " |\n")
    lines.append("\n## II. ĐÁP ÁN TỰ LUẬN & BAREM CHI TIẾT (7,5 điểm)\n")
    for d in codes_data:
        lines.append(f"\n### Mã đề {d['code']}\n")
        lines.append(f"- **Câu 11 (2,5đ):** a) (1,25đ) {d['c11a_a']}; b) (1,25đ) {d['c11b_a']}.\n")
        lines.append(f"- **Câu 12 (2,5đ — lập hệ & giải chi tiết, chia nhỏ 0,25đ):** {d['c12_a']}\n")
        lines.append(f"- **Câu 13 (2,5đ — Hình học chuẩn GDPT 2018, mỗi ý 1,25đ = 5 ý × 0,25đ):** {d['c13_a_sol']}\n")
    open(out_path, "w", encoding="utf-8").write("".join(lines))

def compile_session(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    os.makedirs(sub, exist_ok=True)
    shutil.copy2(EX_TEST_SRC, os.path.join(sub, "ex_test.sty"))
    tex_name = f"Phieu_Kiem_Tra_Tuan_15_Buoi_0{buoi_num}.tex"
    tex_path = os.path.join(sub, tex_name)
    pdf_path = tex_path[:-4] + ".pdf"
    for dk11, dk12, dk13 in [(20, 15, 15), (19, 15, 15), (19, 15, 14), (19, 14, 14), (18, 14, 14), (18, 13, 13)]:
        tex = build_tex(buoi_num, codes_data, dk11=dk11, dk12=dk12, dk13=dk13)
        open(tex_path, "w", encoding="utf-8").write(tex)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext in (".aux", ".log"):
            p = tex_path[:-4] + ext
            if os.path.exists(p): os.remove(p)
        doc = pymupdf.open(pdf_path)
        n = len(doc)
        doc.close()
        print(f"LOP9 Buoi {buoi_num} (11={dk11},12={dk12},13={dk13}) => {n} pages")
        if n == 8:
            break
    assert n == 8, f"Expected 8 pages, got {n}"
    write_answer_md(buoi_num, codes_data, os.path.join(sub, "DAP_AN_VA_THANG_DIEM.md"))

if __name__ == "__main__":
    # Verify SymPy radical simplifications for all 8 test codes!
    t = sp.Symbol("t", positive=True) # t = sqrt(x)
    for k, coeff in [(2, 2), (1, 2), (3, 3), (4, 4)]:
        e1 = sp.simplify((1/(t + k) - 1/(t**2 + k*t)) / ((t - 1)/(coeff*t + coeff*k)))
        assert e1 == coeff / t, f"B1 failed k={k}: {e1}"
    for k in (2, 3, 1, 4):
        e2 = sp.simplify((2/(t - k) - (t + 2*k)/(t**2 - k**2)) / (t/(t + k)))
        assert e2 == 1 / (t - k), f"B2 failed k={k}: {e2}"
    # Verify B2 canoe systems
    for (d1x, d1n, d2x, d2n, vc, vn) in [(60,60,90,40,25,5), (48,54,72,36,21,3), (50,45,75,30,20,5), (72,72,108,48,30,6)]:
        vx, vng = vc + vn, vc - vn
        assert abs(d1x/vx + d1n/vng - 5) < 1e-9 and abs(d2x/vx + d2n/vng - 5) < 1e-9
    print("ALL LOP9 SYMPY & CANOE CHECKS PASSED 100%!")
    compile_session(1, BUOI_1)
    compile_session(2, BUOI_2)
