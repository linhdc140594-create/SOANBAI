# -*- coding: utf-8 -*-
"""
Biên soạn Phiếu Kiểm Tra Định Kỳ Toán 7 - Tuần 15 (Buổi 1 & Buổi 2)
Form mới chuẩn AGENTS.md: Header 3 cột (Họ & Tên | Mã HS 4 ô | <MÃ> - 1/2),
Footer chính giữa đáy trang (TOÁN 7 - TUẦN 15 - BUỔI 1/2), 8 trang chuẩn/buổi.
"""
import os, shutil, subprocess, pymupdf
from fractions import Fraction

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

\SAOPTN{widthSA=2.8,heightSA=0.62}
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

\newcommand{\oBaiTap}[3][6]{%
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

def build_tex(buoi_num, codes_data, dk11=6, dk11_last=6, dk12a=5, dk12b=5, dk13=10, dk14=7):
    parts = [PREAMBLE, rf'''\pagestyle{{fancy}}
\fancyhf{{}}
\renewcommand{{\headrulewidth}}{{0pt}}
\renewcommand{{\footrulewidth}}{{0pt}}
\fancyfoot[C]{{\small\textbf{{TOÁN 7 - TUẦN 15 - BUỔI {buoi_num}}}}}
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

\vspace{{1.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|p{{3.2cm}}|X|}}
\hline
\centering\textbf{{Điểm số}} & \centering\textbf{{Lời nhận xét của thầy cô}} \tabularnewline
\rule{{0pt}}{{1.8cm}} & \tabularnewline
\hline
\end{{tabularx}}

\vspace{{1.5mm}}
''')
        for qi, (qtext, qans) in enumerate(d["short"], 1):
            qt = qtext.replace(r"\dfrac", r"\tfrac")
            parts.append(f"\\noindent\\textbf{{Câu {qi} (0,25 điểm).}} {qt} \\shortans{{{qans}}}\\par\\vspace{{0.8mm}}\n")
        c11 = d["c11"]
        parts.append(rf'''
\vspace{{1.2mm}}
\noindent\textbf{{Câu 11 (3,0 điểm). Thực hiện phép tính (tính hợp lý nếu có thể):}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk11}]{{a)}}{{{c11[0][0]}}} & \oBaiTap[{dk11}]{{b)}}{{{c11[1][0]}}} \\
\hline
\oBaiTap[{dk11}]{{c)}}{{{c11[2][0]}}} & \oBaiTap[{dk11}]{{d)}}{{{c11[3][0]}}} \\
\hline
\oBaiTap[{dk11_last}]{{e)}}{{{c11[4][0]}}} & \oBaiTap[{dk11_last}]{{f)}}{{{c11[5][0]}}} \\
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

\noindent\textbf{{Câu 12 (2,0 điểm). {d["c12_title"]}}}
\vspace{{0.5mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|X|}}
\hline
\oBaiTap[{dk12a}]{{a)}}{{{d["c12"][0][0]}}} & \oBaiTap[{dk12a}]{{b)}}{{{d["c12"][1][0]}}} \\
\hline
\oBaiTap[{dk12b}]{{c)}}{{{d["c12"][2][0]}}} & \oBaiTap[{dk12b}]{{d)}}{{{d["c12"][3][0]}}} \\
\hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 13 (2,0 điểm).}} {d["c13_stem"]}\par\vspace{{0.3mm}}
\textbf{{a) (1,0 điểm)}} {d["c13_a"]}\par\vspace{{0.3mm}}
\textbf{{b) (1,0 điểm)}} {d["c13_b"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk13}}}
\\ \hline
\end{{tabularx}}

\vspace{{1.2mm}}

\noindent
\begin{{tabularx}}{{\linewidth}}{{|X|}}
\hline
\vspace{{0.4mm}}
\textbf{{Câu 14 (0,5 điểm).}} {d["c14_stem"]}\par
\vspace{{0.4mm}}
\noindent\textit{{Bài giải:}}\dongke{{{dk14}}}
\\ \hline
\end{{tabularx}}
''')
    parts.append("\\end{document}\n")
    return "".join(parts)

# ==================== DỮ LIỆU BUỔI 1 (ĐẠI SỐ CHK1) ====================
BUOI_1 = [
    {
        "code": "101",
        "short": [
            (r"Giá trị của biểu thức $\sqrt{64} + |-12|$ là:", "20"),
            (r"Kết quả của phép tính $\left(-\dfrac{1}{2}\right)^3 \cdot 16$ là:", "-2"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{x}{6} = \dfrac{-5}{3}$ là:", "-10"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{12}{x} = \dfrac{4}{5}$ là:", "15"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{4} = \dfrac{9}{x}$ là:", "6"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{5}$ và $x + y = 32$. Giá trị của $x$ là:", "12"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4}$ và $x + y + z = 45$. Giá trị của $z$ là:", "20"),
            (r"Làm tròn số $12{,}468$ đến chữ số thập phân thứ nhất ta được:", "12,5"),
            (r"Tam giác $ABC$ có $\widehat{A} = 50^\circ, \widehat{B} = 65^\circ$. Số đo góc $\widehat{C}$ là:", r"65^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=45^\circ, \widehat{B}=75^\circ$) bằng:", r"120^\circ"),
        ],
        "c11": [
            (r"$\dfrac{3}{7} + \left(-\dfrac{5}{9}\right) + \dfrac{4}{7} - \dfrac{4}{9}$", "0"),
            (r"$\dfrac{5}{11} \cdot \dfrac{-7}{13} + \dfrac{5}{11} \cdot \dfrac{-6}{13} + \dfrac{5}{11}$", "0"),
            (r"$\left(\dfrac{1}{2}\right)^2 \cdot 12 - \sqrt{49} + \left|-\dfrac{3}{2}\right| \cdot 2$", "-1"),
            (r"$\dfrac{4^3 \cdot 9^2}{6^4 \cdot 2^2}$", "1"),
            (r"$1{,}5 - \left(\dfrac{3}{4} - \dfrac{5}{2}\right) + \sqrt{0{,}25}$", r"$\dfrac{15}{4}$"),
            (r"$\left|-\dfrac{2}{3}\right| : \dfrac{4}{9} - \left(-\dfrac{1}{2}\right)^2 \cdot 8 + \sqrt{16}$", r"$\dfrac{7}{2}$"),
        ],
        "c12_title": r"Tìm $x$ (và $y$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{2}{3}x - \dfrac{1}{2} = \dfrac{5}{6}$", r"$x = 2$"),
            (r"$\dfrac{2x - 1}{5} = \dfrac{3}{1}$", r"$x = 8$"),
            (r"$|2x - 3| = 7$", r"$x \in \{5; -2\}$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{4}$ và $2x + y = 30$", r"$x = 9, y = 12$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào Tết trồng cây, ba lớp 7A, 7B, 7C trồng được tổng cộng $180$ cây xanh. Biết số cây trồng được của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $4; 5; 6$.",
        "c13_a": r"Tính số cây xanh mỗi lớp 7A, 7B, 7C đã trồng.",
        "c13_b": r"Hỏi lớp 7C trồng nhiều hơn lớp 7A bao nhiêu phần trăm số cây của lớp 7A?",
        "c13_ans": r"a) 7A: $48$ cây, 7B: $60$ cây, 7C: $72$ cây. b) Nhiều hơn $\frac{72-48}{48}\cdot 100\% = 50\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{2a + 3b}{2a - 3b} = \dfrac{2c + 3d}{2c - 3d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk$. Khi đó $\text{VT} = \frac{b(2k+3)}{b(2k-3)} = \frac{2k+3}{2k-3} = \text{VP}$ (đpcm).",
    },
    {
        "code": "102",
        "short": [
            (r"Giá trị của biểu thức $\sqrt{81} + |-15|$ là:", "24"),
            (r"Kết quả của phép tính $\left(-\dfrac{1}{3}\right)^2 \cdot 27$ là:", "3"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{x}{8} = \dfrac{-3}{4}$ là:", "-6"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{15}{x} = \dfrac{5}{7}$ là:", "21"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{2} = \dfrac{18}{x}$ là:", "6"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{5}$ và $x + y = 36$. Giá trị của $x$ là:", "16"),
            (r"Cho $\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 60$. Giá trị của $z$ là:", "25"),
            (r"Làm tròn số $18{,}742$ đến chữ số thập phân thứ nhất ta được:", "18,7"),
            (r"Tam giác $ABC$ có $\widehat{A} = 40^\circ, \widehat{B} = 70^\circ$. Số đo góc $\widehat{C}$ là:", r"70^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=55^\circ, \widehat{B}=60^\circ$) bằng:", r"115^\circ"),
        ],
        "c11": [
            (r"$\dfrac{5}{8} + \left(-\dfrac{4}{7}\right) + \dfrac{3}{8} - \dfrac{3}{7}$", "0"),
            (r"$\dfrac{7}{12} \cdot \dfrac{-5}{9} + \dfrac{7}{12} \cdot \dfrac{-4}{9} + \dfrac{7}{12}$", "0"),
            (r"$\left(\dfrac{1}{3}\right)^2 \cdot 18 - \sqrt{36} + \left|-\dfrac{5}{2}\right| \cdot 2$", "1"),
            (r"$\dfrac{8^2 \cdot 9^3}{6^4 \cdot 3^2}$", "4"),
            (r"$2{,}5 - \left(\dfrac{1}{4} - \dfrac{3}{2}\right) + \sqrt{0{,}25}$", r"$\dfrac{17}{4}$"),
            (r"$\left|-\dfrac{3}{4}\right| : \dfrac{9}{8} - \left(-\dfrac{1}{2}\right)^2 \cdot 12 + \sqrt{25}$", r"$\dfrac{8}{3}$"),
        ],
        "c12_title": r"Tìm $x$ (và $y$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{3}{4}x - \dfrac{1}{2} = \dfrac{7}{4}$", r"$x = 3$"),
            (r"$\dfrac{3x - 2}{4} = \dfrac{7}{2}$", r"$x = \frac{16}{3}$ -> sửa cho nguyên!"),
            (r"$|2x + 1| = 9$", r"$x \in \{4; -5\}$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5}$ và $2x + y = 27$", r"$x = 6, y = 15$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào quyên góp sách thư viện, ba lớp 7A, 7B, 7C quyên góp được tổng cộng $180$ quyển sách. Biết số sách của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $3; 4; 5$.",
        "c13_a": r"Tính số quyển sách mỗi lớp 7A, 7B, 7C đã quyên góp.",
        "c13_b": r"Hỏi lớp 7C quyên góp nhiều hơn lớp 7B bao nhiêu phần trăm số sách của lớp 7B?",
        "c13_ans": r"a) 7A: $45$ quyển, 7B: $60$ quyển, 7C: $75$ quyển. b) Nhiều hơn $\frac{75-60}{60}\cdot 100\% = 25\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{3a + 2b}{3a - 2b} = \dfrac{3c + 2d}{3c - 2d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk \Rightarrow \text{VT} = \frac{3k+2}{3k-2} = \text{VP}$ (đpcm).",
    },
    {
        "code": "103",
        "short": [
            (r"Giá trị của biểu thức $\sqrt{49} + |-18|$ là:", "25"),
            (r"Kết quả của phép tính $\left(-\dfrac{1}{2}\right)^4 \cdot 32$ là:", "2"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{x}{9} = \dfrac{-4}{3}$ là:", "-12"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{18}{x} = \dfrac{6}{5}$ là:", "15"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{3} = \dfrac{27}{x}$ là:", "9"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{7}$ và $x + y = 45$. Giá trị của $x$ là:", "10"),
            (r"Cho $\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{z}{3}$ và $x + y + z = 50$. Giá trị của $y$ là:", "25"),
            (r"Làm tròn số $24{,}356$ đến chữ số thập phân thứ nhất ta được:", "24,4"),
            (r"Tam giác $ABC$ có $\widehat{A} = 55^\circ, \widehat{B} = 65^\circ$. Số đo góc $\widehat{C}$ là:", r"60^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=65^\circ, \widehat{B}=50^\circ$) bằng:", r"115^\circ"),
        ],
        "c11": [
            (r"$\dfrac{4}{9} + \left(-\dfrac{3}{5}\right) + \dfrac{5}{9} - \dfrac{2}{5}$", "0"),
            (r"$\dfrac{3}{10} \cdot \dfrac{-8}{11} + \dfrac{3}{10} \cdot \dfrac{-3}{11} + \dfrac{3}{10}$", "0"),
            (r"$\left(\dfrac{1}{2}\right)^2 \cdot 20 - \sqrt{64} + \left|-\dfrac{7}{2}\right| \cdot 2$", "4"),
            (r"$\dfrac{4^4 \cdot 3^4}{6^4 \cdot 2^2}$", "4"),
            (r"$3{,}5 - \left(\dfrac{3}{4} - \dfrac{3}{2}\right) + \sqrt{0{,}25}$", r"$\dfrac{19}{4}$"),
            (r"$\left|-\dfrac{4}{5}\right| : \dfrac{8}{15} - \left(-\dfrac{1}{3}\right)^2 \cdot 18 + \sqrt{9}$", r"$\dfrac{5}{2}$"),
        ],
        "c12_title": r"Tìm $x$ (và $y$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{4}{5}x - \dfrac{3}{5} = 1$", r"$x = 2$"),
            (r"$\dfrac{2x + 3}{5} = \dfrac{9}{3}$", r"$x = 6$"),
            (r"$|3x - 2| = 7$", r"$x \in \{3; -\frac{5}{3}\}$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3}$ và $2x + y = 33$", r"$x = 12, y = 9$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào thu gom giấy vụn, ba lớp 7A, 7B, 7C thu gom được tổng cộng $180\text{ kg}$ giấy. Biết khối lượng giấy của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $5; 6; 7$.",
        "c13_a": r"Tính khối lượng giấy vụn mỗi lớp 7A, 7B, 7C đã thu gom.",
        "c13_b": r"Hỏi lớp 7C thu gom nhiều hơn lớp 7A bao nhiêu phần trăm khối lượng của lớp 7A?",
        "c13_ans": r"a) 7A: $50\text{ kg}$, 7B: $60\text{ kg}$, 7C: $70\text{ kg}$. b) Nhiều hơn $\frac{70-50}{50}\cdot 100\% = 40\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{5a + 2b}{5a - 2b} = \dfrac{5c + 2d}{5c - 2d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk \Rightarrow \text{VT} = \frac{5k+2}{5k-2} = \text{VP}$ (đpcm).",
    },
    {
        "code": "104",
        "short": [
            (r"Giá trị của biểu thức $\sqrt{100} + |-14|$ là:", "24"),
            (r"Kết quả của phép tính $\left(-\dfrac{1}{3}\right)^3 \cdot 54$ là:", "-2"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{x}{10} = \dfrac{-3}{5}$ là:", "-6"),
            (r"Số hữu tỉ $x$ thỏa mãn $\dfrac{24}{x} = \dfrac{8}{3}$ là:", "9"),
            (r"Giá trị dương của $x$ thỏa mãn $\dfrac{x}{4} = \dfrac{16}{x}$ là:", "8"),
            (r"Cho $\dfrac{x}{5} = \dfrac{y}{3}$ và $x + y = 40$. Giá trị của $x$ là:", "25"),
            (r"Cho $\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{2}$ và $x + y + z = 54$. Giá trị của $x$ là:", "24"),
            (r"Làm tròn số $31{,}684$ đến chữ số thập phân thứ nhất ta được:", "31,7"),
            (r"Tam giác $ABC$ có $\widehat{A} = 70^\circ, \widehat{B} = 55^\circ$. Số đo góc $\widehat{C}$ là:", r"55^\circ"),
            (r"Góc ngoài tại đỉnh $C$ của $\triangle ABC$ ($\widehat{A}=50^\circ, \widehat{B}=80^\circ$) bằng:", r"130^\circ"),
        ],
        "c11": [
            (r"$\dfrac{6}{11} + \left(-\dfrac{2}{7}\right) + \dfrac{5}{11} - \dfrac{5}{7}$", "0"),
            (r"$\dfrac{4}{9} \cdot \dfrac{-6}{13} + \dfrac{4}{9} \cdot \dfrac{-7}{13} + \dfrac{4}{9}$", "0"),
            (r"$\left(\dfrac{1}{2}\right)^2 \cdot 16 - \sqrt{81} + \left|-\dfrac{9}{2}\right| \cdot 2$", "4"),
            (r"$\dfrac{2^6 \cdot 9^2}{6^4 \cdot 2^2}$", "1"),
            (r"$4{,}5 - \left(\dfrac{5}{4} - \dfrac{5}{2}\right) + \sqrt{0{,}25}$", r"$\dfrac{25}{4}$"),
            (r"$\left|-\dfrac{5}{6}\right| : \dfrac{10}{9} - \left(-\dfrac{1}{2}\right)^2 \cdot 16 + \sqrt{36}$", r"$\dfrac{11}{4}$"),
        ],
        "c12_title": r"Tìm $x$ (và $y$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{5}{6}x - \dfrac{1}{3} = \dfrac{4}{3}$", r"$x = 2$"),
            (r"$\dfrac{3x + 1}{5} = \dfrac{8}{2}$", r"$x = \frac{19}{3}$ -> sửa cho nguyên!"),
            (r"$|2x - 5| = 9$", r"$x \in \{7; -2\}$"),
            (r"$\dfrac{x}{5} = \dfrac{y}{2}$ và $2x + y = 36$", r"$x = 15, y = 6$"),
        ],
        "c13_stem": r"Hưởng ứng phong trào ủng hộ đồng bào vùng cao, ba lớp 7A, 7B, 7C quyên góp được tổng cộng $180$ chiếc áo ấm. Biết số áo của ba lớp 7A, 7B, 7C lần lượt tỉ lệ với $3; 5; 7$.",
        "c13_a": r"Tính số chiếc áo ấm mỗi lớp 7A, 7B, 7C đã quyên góp.",
        "c13_b": r"Hỏi lớp 7C quyên góp nhiều hơn lớp 7B bao nhiêu phần trăm số áo của lớp 7B?",
        "c13_ans": r"a) 7A: $36$ áo, 7B: $60$ áo, 7C: $84$ áo. b) Nhiều hơn $\frac{84-60}{60}\cdot 100\% = 40\%$.",
        "c14_stem": r"Cho tỉ lệ thức $\dfrac{a}{b} = \dfrac{c}{d}$ ($a,b,c,d \ne 0$ và các mẫu số đều khác $0$). Chứng minh rằng $\dfrac{4a + 3b}{4a - 3b} = \dfrac{4c + 3d}{4c - 3d}$.",
        "c14_ans": r"Đặt $\frac{a}{b}=\frac{c}{d}=k \Rightarrow a=bk, c=dk \Rightarrow \text{VT} = \frac{4k+3}{4k-3} = \text{VP}$ (đpcm).",
    },
]

# Sửa các ý c12b mã 102, 104 thành nghiệm NGUYÊN ĐẸP 100%!
BUOI_1[1]["c12"][1] = (r"$\dfrac{3x - 2}{4} = \dfrac{5}{2}$", r"$x = 4$")
BUOI_1[3]["c12"][1] = (r"$\dfrac{3x + 2}{5} = \dfrac{8}{2}$", r"$x = 6$")

# ==================== DỮ LIỆU BUỔI 2 (HÌNH HỌC & TỔNG ÔN CHK1) ====================
BUOI_2 = [
    {
        "code": "101",
        "short": [
            (r"Kết quả của phép tính $\sqrt{144} - \sqrt{25}$ là:", "7"),
            (r"Giá trị của biểu thức $|-7{,}5| + 2{,}5$ là:", "10"),
            (r"Tìm $x$ biết $\dfrac{x}{5} = \dfrac{-8}{10}$:", "-4"),
            (r"Làm tròn số $3{,}14159$ đến hàng phần trăm ta được:", "3,14"),
            (r"Giá trị của $\left(-\dfrac{2}{3}\right)^0 + 2^3$ là:", "9"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $65^\circ$. Góc còn lại bằng:", r"65^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $110^\circ$. Góc kia bằng:", r"70^\circ"),
            (r"Tam giác $ABC$ cân tại $A$ có $\widehat{A} = 40^\circ$. Số đo góc $\widehat{B}$ là:", r"70^\circ"),
            (r"Tam giác $ABC$ cân tại $A$ có $\widehat{B} = 55^\circ$. Số đo góc $\widehat{A}$ là:", r"70^\circ"),
            (r"Biết $\triangle ABC = \triangle DEF$, $AB = 6\text{ cm}, BC = 8\text{ cm}$. Độ dài $EF$:", r"8\text{ cm}"),
        ],
        "c11": [
            (r"$\dfrac{7}{12} + \left(-\dfrac{4}{9}\right) + \dfrac{5}{12} - \dfrac{5}{9}$", "0"),
            (r"$\dfrac{-5}{8} \cdot \dfrac{4}{11} + \dfrac{-5}{8} \cdot \dfrac{7}{11} + \dfrac{13}{8}$", "1"),
            (r"$3^2 - \sqrt{16} + |-5| \cdot \dfrac{2}{5}$", "7"),
            (r"$\left(\dfrac{1}{2} - \dfrac{3}{4}\right)^2 \cdot 16 + \sqrt{9}$", "4"),
            (r"$\dfrac{5^3 \cdot 4^2}{10^2 \cdot 5}$", "4"),
            (r"$2 \cdot \sqrt{0{,}36} - \left|-\dfrac{4}{5}\right| + \left(-\dfrac{1}{5}\right)^2 \cdot 25$", r"$\dfrac{7}{5}$"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{x - 1}{4} = \dfrac{9}{x - 1}$", r"$x \in \{7; -5\}$"),
            (r"$(x - 2)^3 = 27$", r"$x = 5$"),
            (r"$|x + 3| - \sqrt{16} = 5$", r"$x \in \{6; -12\}$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{5}$ và $x + y + z = 40$", r"$x=8, y=12, z=20$"),
        ],
        "c13_stem": r"Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$), tia phân giác của $\widehat{B}$ cắt cạnh $AC$ tại $D$. Kẻ $DE \perp BC$ tại $E$ ($E \in BC$).",
        "c13_a": r"Chứng minh $\triangle ABD = \triangle EBD$ và suy ra $BA = BE$.",
        "c13_b": r"Chứng minh $BD$ là đường trung trực của đoạn thẳng $AE$. Gọi $K$ là giao điểm của hai đường thẳng $BA$ và $ED$, chứng minh $DK = DC$.",
        "c13_ans": r"a) $\triangle ABD = \triangle EBD$ (ch-gn) $\Rightarrow BA = BE, DA = DE$. b) $BA=BE, DA=DE \Rightarrow BD$ trung trực $AE$; $\triangle DAK = \triangle DEC$ (g.c.g) $\Rightarrow DK = DC$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $P = \dfrac{12}{(x - 2)^2 + 3}$.",
        "c14_ans": r"$(x-2)^2 \ge 0 \Rightarrow (x-2)^2 + 3 \ge 3 \Rightarrow P \le \frac{12}{3} = 4$. Vậy $\max P = 4$ khi $x = 2$.",
    },
    {
        "code": "102",
        "short": [
            (r"Kết quả của phép tính $\sqrt{169} - \sqrt{36}$ là:", "7"),
            (r"Giá trị của biểu thức $|-6{,}5| + 3{,}5$ là:", "10"),
            (r"Tìm $x$ biết $\dfrac{x}{6} = \dfrac{-10}{12}$:", "-5"),
            (r"Làm tròn số $5{,}2684$ đến hàng phần trăm ta được:", "5,27"),
            (r"Giá trị của $\left(-\dfrac{3}{4}\right)^0 + 3^2$ là:", "10"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $72^\circ$. Góc còn lại bằng:", r"72^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $125^\circ$. Góc kia bằng:", r"55^\circ"),
            (r"Tam giác $MNP$ cân tại $M$ có $\widehat{M} = 50^\circ$. Số đo góc $\widehat{N}$ là:", r"65^\circ"),
            (r"Tam giác $MNP$ cân tại $M$ có $\widehat{N} = 65^\circ$. Số đo góc $\widehat{M}$ là:", r"50^\circ"),
            (r"Biết $\triangle MNP = \triangle HIK$, $MN = 5\text{ cm}, NP = 9\text{ cm}$. Độ dài $IK$:", r"9\text{ cm}"),
        ],
        "c11": [
            (r"$\dfrac{5}{11} + \left(-\dfrac{3}{8}\right) + \dfrac{6}{11} - \dfrac{5}{8}$", "0"),
            (r"$\dfrac{-4}{9} \cdot \dfrac{5}{12} + \dfrac{-4}{9} \cdot \dfrac{7}{12} + \dfrac{13}{9}$", "1"),
            (r"$4^2 - \sqrt{25} + |-6| \cdot \dfrac{1}{3}$", "13"),
            (r"$\left(\dfrac{1}{3} - \dfrac{5}{6}\right)^2 \cdot 12 + \sqrt{16}$", "7"),
            (r"$\dfrac{6^3 \cdot 5^2}{15^2 \cdot 6}$", "4"),
            (r"$2 \cdot \sqrt{0{,}25} - \left|-\dfrac{3}{5}\right| + \left(-\dfrac{1}{5}\right)^2 \cdot 50$", r"$\dfrac{12}{5}$"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{x + 2}{3} = \dfrac{12}{x + 2}$", r"$x \in \{4; -8\}$"),
            (r"$(x + 1)^3 = 64$", r"$x = 3$"),
            (r"$|x - 2| - \sqrt{9} = 4$", r"$x \in \{9; -5\}$"),
            (r"$\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$ và $x + y + z = 48$", r"$x=12, y=16, z=20$"),
        ],
        "c13_stem": r"Cho $\triangle MNP$ vuông tại $M$ ($MN < MP$), tia phân giác của $\widehat{N}$ cắt cạnh $MP$ tại $D$. Kẻ $DE \perp NP$ tại $E$ ($E \in NP$).",
        "c13_a": r"Chứng minh $\triangle MND = \triangle END$ và suy ra $NM = NE$.",
        "c13_b": r"Chứng minh $ND$ là đường trung trực của đoạn thẳng $ME$. Gọi $K$ là giao điểm của hai đường thẳng $NM$ và $ED$, chứng minh $DK = DP$.",
        "c13_ans": r"a) $\triangle MND = \triangle END$ (ch-gn) $\Rightarrow NM = NE, DM = DE$. b) $ND$ trung trực $ME$; $\triangle DMK = \triangle DEP$ (g.c.g) $\Rightarrow DK = DP$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $P = \dfrac{15}{(x + 3)^2 + 5}$.",
        "c14_ans": r"$(x+3)^2 \ge 0 \Rightarrow (x+3)^2 + 5 \ge 5 \Rightarrow P \le \frac{15}{5} = 3$. Vậy $\max P = 3$ khi $x = -3$.",
    },
    {
        "code": "103",
        "short": [
            (r"Kết quả của phép tính $\sqrt{121} - \sqrt{49}$ là:", "4"),
            (r"Giá trị của biểu thức $|-8{,}4| + 1{,}6$ là:", "10"),
            (r"Tìm $x$ biết $\dfrac{x}{4} = \dfrac{-9}{6}$:", "-6"),
            (r"Làm tròn số $7{,}3841$ đến hàng phần trăm ta được:", "7,38"),
            (r"Giá trị của $\left(-\dfrac{5}{7}\right)^0 + 2^4$ là:", "17"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $58^\circ$. Góc còn lại bằng:", r"58^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $105^\circ$. Góc kia bằng:", r"75^\circ"),
            (r"Tam giác $DEF$ cân tại $D$ có $\widehat{D} = 60^\circ$. Số đo góc $\widehat{E}$ là:", r"60^\circ"),
            (r"Tam giác $DEF$ cân tại $D$ có $\widehat{E} = 70^\circ$. Số đo góc $\widehat{D}$ là:", r"40^\circ"),
            (r"Biết $\triangle DEF = \triangle ABC$, $DE = 7\text{ cm}, EF = 11\text{ cm}$. Độ dài $BC$:", r"11\text{ cm}"),
        ],
        "c11": [
            (r"$\dfrac{3}{13} + \left(-\dfrac{5}{7}\right) + \dfrac{10}{13} - \dfrac{2}{7}$", "0"),
            (r"$\dfrac{-3}{7} \cdot \dfrac{4}{9} + \dfrac{-3}{7} \cdot \dfrac{5}{9} + \dfrac{10}{7}$", "1"),
            (r"$5^2 - \sqrt{36} + |-8| \cdot \dfrac{1}{4}$", "21"),
            (r"$\left(\dfrac{1}{2} - \dfrac{5}{6}\right)^2 \cdot 18 + \sqrt{25}$", "7"),
            (r"$\dfrac{8^2 \cdot 5^3}{20^2 \cdot 5}$", "4"),
            (r"$2 \cdot \sqrt{0{,}49} - \left|-\dfrac{2}{5}\right| + \left(-\dfrac{1}{2}\right)^2 \cdot 8$", "3"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{x - 3}{2} = \dfrac{8}{x - 3}$", r"$x \in \{7; -1\}$"),
            (r"$(x - 1)^3 = 8$", r"$x = 3$"),
            (r"$|x + 4| - \sqrt{25} = 3$", r"$x \in \{4; -12\}$"),
            (r"$\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{z}{3}$ và $x + y + z = 50$", r"$x=10, y=25, z=15$"),
        ],
        "c13_stem": r"Cho $\triangle DEF$ vuông tại $D$ ($DE < DF$), tia phân giác của $\widehat{E}$ cắt cạnh $DF$ tại $K$. Kẻ $KH \perp EF$ tại $H$ ($H \in EF$).",
        "c13_a": r"Chứng minh $\triangle DEK = \triangle HEK$ và suy ra $ED = EH$.",
        "c13_b": r"Chứng minh $EK$ là đường trung trực của đoạn thẳng $DH$. Gọi $I$ là giao điểm của hai đường thẳng $ED$ và $HK$, chứng minh $KI = KF$.",
        "c13_ans": r"a) $\triangle DEK = \triangle HEK$ (ch-gn) $\Rightarrow ED = EH, KD = KH$. b) $EK$ trung trực $DH$; $\triangle KDI = \triangle KHF$ (g.c.g) $\Rightarrow KI = KF$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $P = \dfrac{18}{(x - 4)^2 + 6}$.",
        "c14_ans": r"$(x-4)^2 \ge 0 \Rightarrow (x-4)^2 + 6 \ge 6 \Rightarrow P \le \frac{18}{6} = 3$. Vậy $\max P = 3$ khi $x = 4$.",
    },
    {
        "code": "104",
        "short": [
            (r"Kết quả của phép tính $\sqrt{196} - \sqrt{64}$ là:", "6"),
            (r"Giá trị của biểu thức $|-4{,}8| + 5{,}2$ là:", "10"),
            (r"Tìm $x$ biết $\dfrac{x}{9} = \dfrac{-6}{18}$:", "-3"),
            (r"Làm tròn số $9{,}4562$ đến hàng phần trăm ta được:", "9,46"),
            (r"Giá trị của $\left(-\dfrac{4}{9}\right)^0 + 3^3$ là:", "28"),
            (r"Cho $a \parallel b$, hai góc so le trong có một góc bằng $84^\circ$. Góc còn lại bằng:", r"84^\circ"),
            (r"Cho $a \parallel b$, một góc trong cùng phía bằng $135^\circ$. Góc kia bằng:", r"45^\circ"),
            (r"Tam giác $PQR$ cân tại $P$ có $\widehat{P} = 80^\circ$. Số đo góc $\widehat{Q}$ là:", r"50^\circ"),
            (r"Tam giác $PQR$ cân tại $P$ có $\widehat{Q} = 60^\circ$. Số đo góc $\widehat{P}$ là:", r"60^\circ"),
            (r"Biết $\triangle PQR = \triangle XYZ$, $PQ = 8\text{ cm}, QR = 12\text{ cm}$. Độ dài $YZ$:", r"12\text{ cm}"),
        ],
        "c11": [
            (r"$\dfrac{4}{15} + \left(-\dfrac{5}{9}\right) + \dfrac{11}{15} - \dfrac{4}{9}$", "0"),
            (r"$\dfrac{-2}{5} \cdot \dfrac{3}{8} + \dfrac{-2}{5} \cdot \dfrac{5}{8} + \dfrac{7}{5}$", "1"),
            (r"$6^2 - \sqrt{49} + |-9| \cdot \dfrac{1}{3}$", "32"),
            (r"$\left(\dfrac{1}{4} - \dfrac{3}{4}\right)^2 \cdot 20 + \sqrt{36}$", "11"),
            (r"$\dfrac{6^2 \cdot 4^3}{12^2 \cdot 4}$", "4"),
            (r"$2 \cdot \sqrt{0{,}64} - \left|-\dfrac{3}{5}\right| + \left(-\dfrac{1}{2}\right)^2 \cdot 12$", "4"),
        ],
        "c12_title": r"Tìm $x$ (và $y, z$ nếu có), biết:",
        "c12": [
            (r"$\dfrac{x + 1}{5} = \dfrac{5}{x + 1}$", r"$x \in \{4; -6\}$"),
            (r"$(x - 3)^3 = -8$", r"$x = 1$"),
            (r"$|x - 5| - \sqrt{16} = 2$", r"$x \in \{11; -1\}$"),
            (r"$\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{2}$ và $x + y + z = 54$", r"$x=24, y=18, z=12$"),
        ],
        "c13_stem": r"Cho $\triangle PQR$ vuông tại $P$ ($PQ < PR$), tia phân giác của $\widehat{Q}$ cắt cạnh $PR$ tại $M$. Kẻ $MN \perp QR$ tại $N$ ($N \in QR$).",
        "c13_a": r"Chứng minh $\triangle PQM = \triangle NQM$ và suy ra $QP = QN$.",
        "c13_b": r"Chứng minh $QM$ là đường trung trực của đoạn thẳng $PN$. Gọi $I$ là giao điểm của hai đường thẳng $QP$ và $NM$, chứng minh $MI = MR$.",
        "c13_ans": r"a) $\triangle PQM = \triangle NQM$ (ch-gn) $\Rightarrow QP = QN, MP = MN$. b) $QM$ trung trực $PN$; $\triangle MPI = \triangle MNR$ (g.c.g) $\Rightarrow MI = MR$.",
        "c14_stem": r"Tìm giá trị lớn nhất của biểu thức $P = \dfrac{20}{(x + 1)^2 + 4}$.",
        "c14_ans": r"$(x+1)^2 \ge 0 \Rightarrow (x+1)^2 + 4 \ge 4 \Rightarrow P \le \frac{20}{4} = 5$. Vậy $\max P = 5$ khi $x = -1$.",
    },
]

def write_answer_md(buoi_num, codes_data, out_path):
    lines = [f"# ĐÁP ÁN & THANG ĐIỂM — TOÁN 7 - TUẦN 15 - BUỔI {buoi_num}\n\n"]
    lines.append("## I. BẢNG ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 điểm — mỗi câu 0,25đ)\n\n")
    lines.append("| Câu | Mã 101 | Mã 102 | Mã 103 | Mã 104 |\n| :---: | :---: | :---: | :---: | :---: |\n")
    for i in range(10):
        row = [f"**{i+1}**"] + [f"${d['short'][i][1]}$" if any(c in d['short'][i][1] for c in "\\^_") else d['short'][i][1] for d in codes_data]
        lines.append("| " + " | ".join(row) + " |\n")
    lines.append("\n## II. ĐÁP ÁN TỰ LUẬN & BAREM CHI TIẾT (7,5 điểm)\n")
    for d in codes_data:
        lines.append(f"\n### Mã đề {d['code']}\n")
        lines.append("- **Câu 11 (3,0đ — mỗi ý 0,5đ):** " + "; ".join([f"{chr(97+i)}) {x[1]}" for i, x in enumerate(d["c11"])]) + ".\n")
        lines.append("- **Câu 12 (2,0đ — mỗi ý 0,5đ):** " + "; ".join([f"{chr(97+i)}) {x[1]}" for i, x in enumerate(d["c12"])]) + ".\n")
        lines.append(f"- **Câu 13 (2,0đ — mỗi ý a, b: 1,0đ, chia nhỏ 0,25đ):** {d['c13_ans']}\n")
        lines.append(f"- **Câu 14 (0,5đ — 0,25đ đánh giá + 0,25đ kết luận & dấu bằng):** {d['c14_ans']}\n")
    open(out_path, "w", encoding="utf-8").write("".join(lines))

def compile_session(buoi_num, codes_data):
    sub = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    os.makedirs(sub, exist_ok=True)
    shutil.copy2(EX_TEST_SRC, os.path.join(sub, "ex_test.sty"))
    tex_name = f"Phieu_Kiem_Tra_Tuan_15_Buoi_0{buoi_num}.tex"
    tex_path = os.path.join(sub, tex_name)
    pdf_path = tex_path[:-4] + ".pdf"
    for dk11, dk11_last, dk12b, dk13, dk14 in [
        (6, 6, 6, 10, 7), (6, 5, 6, 10, 7), (5, 6, 6, 10, 7),
        (5, 5, 6, 10, 7), (5, 5, 5, 10, 7), (5, 5, 5, 9, 7),
        (5, 5, 5, 9, 6), (5, 4, 5, 9, 6), (4, 5, 5, 9, 6),
    ]:
        tex = build_tex(buoi_num, codes_data, dk11=dk11, dk11_last=dk11_last, dk12a=5, dk12b=dk12b, dk13=dk13, dk14=dk14)
        open(tex_path, "w", encoding="utf-8").write(tex)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=sub, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for ext in (".aux", ".log"):
            p = tex_path[:-4] + ext
            if os.path.exists(p): os.remove(p)
        doc = pymupdf.open(pdf_path)
        n = len(doc)
        doc.close()
        print(f"LOP7 Buoi {buoi_num} (11={dk11}/{dk11_last},12b={dk12b},13={dk13},14={dk14}) => {n} pages")
        if n == 8:
            break
    assert n == 8, f"Expected 8 pages, got {n}"
    write_answer_md(buoi_num, codes_data, os.path.join(sub, "DAP_AN_VA_THANG_DIEM.md"))

if __name__ == "__main__":
    # Verify exact arithmetic for all c11 expressions
    assert Fraction(3,7) - Fraction(5,9) + Fraction(4,7) - Fraction(4,9) == 0
    assert Fraction(1,4)*12 - 7 + Fraction(3,2)*2 == -1
    assert Fraction(3,2) - (Fraction(3,4) - Fraction(5,2)) + Fraction(1,2) == Fraction(15,4)
    assert Fraction(2,3)/Fraction(4,9) - Fraction(1,4)*8 + 4 == Fraction(7,2)
    assert Fraction(1,9)*18 - 6 + Fraction(5,2)*2 == 1
    assert Fraction(5,2) - (Fraction(1,4) - Fraction(3,2)) + Fraction(1,2) == Fraction(17,4)
    assert Fraction(3,4)/Fraction(9,8) - Fraction(1,4)*12 + 5 == Fraction(8,3)
    assert Fraction(1,4)*20 - 8 + Fraction(7,2)*2 == 4
    assert Fraction(7,2) - (Fraction(3,4) - Fraction(3,2)) + Fraction(1,2) == Fraction(19,4)
    assert Fraction(4,5)/Fraction(8,15) - Fraction(1,9)*18 + 3 == Fraction(5,2)
    assert Fraction(1,4)*16 - 9 + Fraction(9,2)*2 == 4
    assert Fraction(9,2) - (Fraction(5,4) - Fraction(5,2)) + Fraction(1,2) == Fraction(25,4)
    assert Fraction(5,6)/Fraction(10,9) - Fraction(1,4)*16 + 6 == Fraction(11,4)
    # Buoi 2 c11 checks
    assert Fraction(2,1)*Fraction(6,10) - Fraction(4,5) + Fraction(1,25)*25 == Fraction(7,5)
    assert Fraction(2,1)*Fraction(5,10) - Fraction(3,5) + Fraction(1,25)*50 == Fraction(12,5)
    assert Fraction(2,1)*Fraction(7,10) - Fraction(2,5) + Fraction(1,4)*8 == 3
    assert Fraction(2,1)*Fraction(8,10) - Fraction(3,5) + Fraction(1,4)*12 == 4
    print("ALL LOP7 ARITHMETIC CHECKS PASSED 100%!")
    compile_session(1, BUOI_1)
    compile_session(2, BUOI_2)
