# -*- coding: utf-8 -*-
import os
import subprocess
import pymupdf
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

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

\newcommand{\oBaiTap}[3][15]{%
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
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
'''

def build_session_tex(buoi_num, codes_data, dk11=19, dk12=15, dk13=15):
    parts = [PREAMBLE, rf"\fancyfoot[C]{{\small\textbf{{TOÁN 9 - TUẦN 14 - BUỔI {buoi_num}}}}}" + "\n"]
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
\oBaiTap[{dk11}]{{a) (1,25 điểm)}}{{{d["c11a_de"]}}} &
\oBaiTap[{dk11}]{{b) (1,25 điểm)}}{{{d["c11b_de"]}}} \tabularnewline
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
\textbf{{Câu 12 (2,5 điểm).}} {d["c12_de"]}\par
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

def build_dap_an_md(buoi_num, topic, codes_data):
    lines = [
        f"# ĐÁP ÁN & BAREM THANG ĐIỂM -- TOÁN 9 TUẦN 14 BUỔI {buoi_num:02d}",
        f"## Chủ đề: {topic}",
        "",
        "## A. BẢNG ĐÁP ÁN TRẢ LỜI NGẮN (2,5 điểm -- 0,25đ/câu)",
        "",
        "| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 | Mã đề 104 |",
        "| :---: | :---: | :---: | :---: | :---: |",
    ]
    for qi in range(10):
        row = [f"**Câu {qi+1}**"] + [f"${d['short'][qi][1]}$" if not any(w in d['short'][qi][1] for w in ['Cắt','Tiếp','Ngoài']) else d['short'][qi][1] for d in codes_data]
        lines.append("| " + " | ".join(row) + " |")
    lines.extend(["", "---", "", "## B. HƯỚNG DẪN CHẤM TỰ LUẬN (7,5 điểm)", ""])
    for d in codes_data:
        lines.append(f"### MÃ ĐỀ: {d['code']}")
        lines.append(f"- **Câu 11a (1,25đ):** {d['c11a_sol']}")
        lines.append(f"- **Câu 11b (1,25đ):** {d['c11b_sol']}")
        lines.append(f"- **Câu 12 (2,5đ):** {d['c12_sol']}")
        lines.append(f"- **Câu 13 (2,5đ):** {d['c13_sol']}")
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)

# =============================================================================
# TOÁN 9 - BUỔI 01: CUNG TRÒN, QUẠT TRÒN & TIẾP TUYẾN - CÁT TUYẾN (MA^2=MD.MC)
# =============================================================================
B1_DATA = [
    {
        "code": "101",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{2x - 8}$ là:", r"x \ge 4"),
            (r"Giá trị của biểu thức $\sqrt{32} - \sqrt{18} + \sqrt{8}$ là:", r"3\sqrt{2}"),
            (r"Nghiệm của bất phương trình $3x - 9 > 0$ là:", r"x > 3"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 5 \\ x - y = 1 \end{cases}$ là:", "(3; 2)"),
            (r"Giá trị của $\sin 30^\circ + \cos 60^\circ$ bằng:", "1"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 3\text{ cm}, AC = 4\text{ cm}$. Giá trị $\tan B$ là:", r"\dfrac{4}{3}"),
            (r"Đường tròn $(O; 5\text{ cm})$ và đường thẳng $d$ cách $O$ là $5\text{ cm}$ có vị trí:", "Tiếp xúc"),
            (r"$(O; 6\text{ cm})$ và $(O'; 2\text{ cm})$ có $OO' = 8\text{ cm}$. Vị trí hai đường tròn là:", "Tiếp xúc ngoài"),
            (r"Độ dài cung tròn $90^\circ$ của đường tròn $(O; 4\text{ cm})$ là:", r"2\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $90^\circ$ bán kính $R = 4\text{ cm}$ là:", r"4\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 2x + y = 7 \\ 3x - y = 3 \end{cases}$",
        "c11a_sol": r"Cộng 2 PT: $5x = 10 \Rightarrow x = 2 \Rightarrow y = 3$. Nghiệm $\mathbf{(x; y) = (2; 3)}$.",
        "c11b_de": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}-2} - \dfrac{4}{x - 2\sqrt{x}}\right) : \dfrac{\sqrt{x}+2}{\sqrt{x}-2}$ với $x > 0, x \ne 4$.",
        "c11b_sol": r"$P = \dfrac{x - 4}{\sqrt{x}(\sqrt{x}-2)} \cdot \dfrac{\sqrt{x}-2}{\sqrt{x}+2} = \mathbf{\dfrac{\sqrt{x}-2}{\sqrt{x}}}$.",
        "c12_de": r"Một cửa hàng niêm yết tổng giá hai sản phẩm A và B là $700$ nghìn đồng. Nhân dịp khuyến mãi, sản phẩm A giảm giá $10\%$, sản phẩm B giảm giá $20\%$ nên bác Lan chỉ phải trả tổng cộng $590$ nghìn đồng khi mua cả hai sản phẩm. Tính giá niêm yết của mỗi sản phẩm.",
        "c12_sol": r"Gọi giá niêm yết A, B là $x, y > 0$ (nghìn đồng). Hệ: $\begin{cases} x + y = 700 \\ 0{,}9x + 0{,}8y = 590 \end{cases} \Leftrightarrow \mathbf{x = 300, y = 400}$ (nghìn đồng).",
        "c13_stem": r"Từ điểm $M$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $MA, MB$ với $(O)$ ($A, B$ là các tiếp điểm). Kẻ đường kính $AC$ của đường tròn $(O)$, đoạn thẳng $MC$ cắt đường tròn $(O)$ tại điểm thứ hai là $D$ ($D \ne C$).",
        "c13_a": r"Chứng minh rằng bốn điểm $M, A, O, B$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $\widehat{ADC} = 90^\circ$ và $MA^2 = MD \cdot MC$.",
        "c13_sol": r"a) $\widehat{MAO} = \widehat{MBO} = 90^\circ$ nên $A, B$ cùng thuộc đường tròn đường kính $MO \Rightarrow M, A, O, B$ cùng thuộc đường tròn đường kính $MO$ *(1,25đ)*. b) $\widehat{ADC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn đường kính $AC$) $\Rightarrow AD \perp MC$ *(0,5đ)*. Trong $\triangle MAC$ vuông tại $A$, đường cao $AD$ (hoặc $\triangle MAD \backsim \triangle MCA$): $MA^2 = MD \cdot MC$ *(0,75đ)*.",
    },
    {
        "code": "102",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{3x - 15}$ là:", r"x \ge 5"),
            (r"Giá trị của biểu thức $\sqrt{50} - \sqrt{18} + \sqrt{2}$ là:", r"3\sqrt{2}"),
            (r"Nghiệm của bất phương trình $4x - 12 > 0$ là:", r"x > 3"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 7 \\ x - y = 1 \end{cases}$ là:", "(4; 3)"),
            (r"Giá trị của $\tan 45^\circ + \cot 45^\circ$ bằng:", "2"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 5\text{ cm}, AC = 12\text{ cm}$. Giá trị $\tan B$ là:", r"\dfrac{12}{5}"),
            (r"Đường tròn $(O; 6\text{ cm})$ và đường thẳng $d$ cách $O$ là $4\text{ cm}$ có vị trí:", "Cắt nhau"),
            (r"$(O; 7\text{ cm})$ và $(O'; 3\text{ cm})$ có $OO' = 4\text{ cm}$. Vị trí hai đường tròn là:", "Tiếp xúc trong"),
            (r"Độ dài cung tròn $60^\circ$ của đường tròn $(O; 6\text{ cm})$ là:", r"2\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $60^\circ$ bán kính $R = 6\text{ cm}$ là:", r"6\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 3x + y = 11 \\ 2x - y = 4 \end{cases}$",
        "c11a_sol": r"Cộng 2 PT: $5x = 15 \Rightarrow x = 3 \Rightarrow y = 2$. Nghiệm $\mathbf{(x; y) = (3; 2)}$.",
        "c11b_de": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}-3} - \dfrac{9}{x - 3\sqrt{x}}\right) : \dfrac{\sqrt{x}+3}{\sqrt{x}-3}$ với $x > 0, x \ne 9$.",
        "c11b_sol": r"$P = \dfrac{x - 9}{\sqrt{x}(\sqrt{x}-3)} \cdot \dfrac{\sqrt{x}-3}{\sqrt{x}+3} = \mathbf{\dfrac{\sqrt{x}-3}{\sqrt{x}}}$.",
        "c12_de": r"Một cửa hàng niêm yết tổng giá hai sản phẩm A và B là $800$ nghìn đồng. Nhân dịp khuyến mãi, sản phẩm A giảm giá $15\%$, sản phẩm B giảm giá $20\%$ nên bác Hoa chỉ phải trả tổng cộng $665$ nghìn đồng khi mua cả hai sản phẩm. Tính giá niêm yết của mỗi sản phẩm.",
        "c12_sol": r"Hệ: $\begin{cases} x + y = 800 \\ 0{,}85x + 0{,}8y = 665 \end{cases} \Leftrightarrow \mathbf{x = 500, y = 300}$ (nghìn đồng).",
        "c13_stem": r"Từ điểm $E$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $EA, EB$ với $(O)$ ($A, B$ là các tiếp điểm). Kẻ đường kính $AD$ của đường tròn $(O)$, đoạn thẳng $ED$ cắt đường tròn $(O)$ tại điểm thứ hai là $F$ ($F \ne D$).",
        "c13_a": r"Chứng minh rằng bốn điểm $E, A, O, B$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $\widehat{AFD} = 90^\circ$ và $EA^2 = EF \cdot ED$.",
        "c13_sol": r"a) $\widehat{EAO} = \widehat{EBO} = 90^\circ \Rightarrow E, A, O, B$ cùng thuộc đường tròn đường kính $EO$ *(1,25đ)*. b) $\widehat{AFD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn $AD$); $\triangle EAD$ vuông tại $A$, đường cao $AF \Rightarrow EA^2 = EF \cdot ED$ *(1,25đ)*.",
    },
    {
        "code": "103",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{4x - 24}$ là:", r"x \ge 6"),
            (r"Giá trị của biểu thức $\sqrt{27} + \sqrt{12} - \sqrt{3}$ là:", r"4\sqrt{3}"),
            (r"Nghiệm của bất phương trình $5x - 10 < 0$ là:", r"x < 2"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 9 \\ x - y = 3 \end{cases}$ là:", "(6; 3)"),
            (r"Giá trị của $2\sin 30^\circ + \tan 45^\circ$ bằng:", "2"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 6\text{ cm}, AC = 8\text{ cm}$. Giá trị $\sin B$ là:", r"\dfrac{4}{5}"),
            (r"Đường tròn $(O; 5\text{ cm})$ và đường thẳng $d$ cách $O$ là $7\text{ cm}$ có vị trí:", "Không giao nhau"),
            (r"$(O; 8\text{ cm})$ và $(O'; 3\text{ cm})$ có $OO' = 11\text{ cm}$. Vị trí hai đường tròn là:", "Tiếp xúc ngoài"),
            (r"Độ dài cung tròn $120^\circ$ của đường tròn $(O; 3\text{ cm})$ là:", r"2\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $120^\circ$ bán kính $R = 3\text{ cm}$ là:", r"3\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 4x + y = 11 \\ x - y = 4 \end{cases}$",
        "c11a_sol": r"Cộng 2 PT: $5x = 15 \Rightarrow x = 3 \Rightarrow y = -1$. Nghiệm $\mathbf{(x; y) = (3; -1)}$.",
        "c11b_de": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}+2} - \dfrac{4}{x + 2\sqrt{x}}\right) : \dfrac{\sqrt{x}-2}{\sqrt{x}+2}$ với $x > 0, x \ne 4$.",
        "c11b_sol": r"$P = \dfrac{x - 4}{\sqrt{x}(\sqrt{x}+2)} \cdot \dfrac{\sqrt{x}+2}{\sqrt{x}-2} = \mathbf{\dfrac{\sqrt{x}+2}{\sqrt{x}}}$.",
        "c12_de": r"Một cửa hàng niêm yết tổng giá hai sản phẩm A và B là $900$ nghìn đồng. Nhân dịp khuyến mãi, sản phẩm A giảm giá $10\%$, sản phẩm B giảm giá $25\%$ nên anh Nam chỉ phải trả tổng cộng $750$ nghìn đồng khi mua cả hai sản phẩm. Tính giá niêm yết của mỗi sản phẩm.",
        "c12_sol": r"Hệ: $\begin{cases} x + y = 900 \\ 0{,}9x + 0{,}75y = 750 \end{cases} \Leftrightarrow \mathbf{x = 500, y = 400}$ (nghìn đồng).",
        "c13_stem": r"Từ điểm $S$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $SA, SB$ với $(O)$ ($A, B$ là các tiếp điểm). Kẻ đường kính $AK$ của đường tròn $(O)$, đoạn thẳng $SK$ cắt đường tròn $(O)$ tại điểm thứ hai là $E$ ($E \ne K$).",
        "c13_a": r"Chứng minh rằng bốn điểm $S, A, O, B$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $\widehat{AEK} = 90^\circ$ và $SA^2 = SE \cdot SK$.",
        "c13_sol": r"a) $\widehat{SAO} = \widehat{SBO} = 90^\circ \Rightarrow S, A, O, B$ cùng thuộc đường tròn đường kính $SO$ *(1,25đ)*. b) $\widehat{AEK} = 90^\circ$; $\triangle SAK$ vuông tại $A$, đường cao $AE \Rightarrow SA^2 = SE \cdot SK$ *(1,25đ)*.",
    },
    {
        "code": "104",
        "short": [
            (r"Điều kiện xác định của căn thức $\sqrt{5x - 35}$ là:", r"x \ge 7"),
            (r"Giá trị của biểu thức $\sqrt{45} - \sqrt{20} + \sqrt{5}$ là:", r"2\sqrt{5}"),
            (r"Nghiệm của bất phương trình $2x - 14 \ge 0$ là:", r"x \ge 7"),
            (r"Nghiệm $(x; y)$ của hệ $\begin{cases} x + y = 8 \\ x - y = 2 \end{cases}$ là:", "(5; 3)"),
            (r"Giá trị của $\sin^2 35^\circ + \cos^2 35^\circ$ bằng:", "1"),
            (r"$\triangle ABC$ vuông tại $A$ có $AB = 8\text{ cm}, AC = 6\text{ cm}$. Giá trị $\cos B$ là:", r"\dfrac{4}{5}"),
            (r"Đường tròn $(O; 7\text{ cm})$ và đường thẳng $d$ cách $O$ là $7\text{ cm}$ có vị trí:", "Tiếp xúc"),
            (r"$(O; 9\text{ cm})$ và $(O'; 4\text{ cm})$ có $OO' = 5\text{ cm}$. Vị trí hai đường tròn là:", "Tiếp xúc trong"),
            (r"Độ dài cung tròn $180^\circ$ của đường tròn $(O; 5\text{ cm})$ là:", r"5\pi\text{ cm}"),
            (r"Diện tích hình quạt tròn $90^\circ$ bán kính $R = 6\text{ cm}$ là:", r"9\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 3x - y = 5 \\ 2x + y = 5 \end{cases}$",
        "c11a_sol": r"Cộng 2 PT: $5x = 10 \Rightarrow x = 2 \Rightarrow y = 1$. Nghiệm $\mathbf{(x; y) = (2; 1)}$.",
        "c11b_de": r"Rút gọn biểu thức $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}+3} - \dfrac{9}{x + 3\sqrt{x}}\right) : \dfrac{\sqrt{x}-3}{\sqrt{x}+3}$ với $x > 0, x \ne 9$.",
        "c11b_sol": r"$P = \dfrac{x - 9}{\sqrt{x}(\sqrt{x}+3)} \cdot \dfrac{\sqrt{x}+3}{\sqrt{x}-3} = \mathbf{\dfrac{\sqrt{x}+3}{\sqrt{x}}}$.",
        "c12_de": r"Một cửa hàng niêm yết tổng giá hai sản phẩm A và B là $600$ nghìn đồng. Nhân dịp khuyến mãi, sản phẩm A giảm giá $10\%$, sản phẩm B giảm giá $15\%$ nên chị Mai chỉ phải trả tổng cộng $520$ nghìn đồng khi mua cả hai sản phẩm. Tính giá niêm yết của mỗi sản phẩm.",
        "c12_sol": r"Hệ: $\begin{cases} x + y = 600 \\ 0{,}9x + 0{,}85y = 520 \end{cases} \Leftrightarrow \mathbf{x = 200, y = 400}$ (nghìn đồng).",
        "c13_stem": r"Từ điểm $P$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $PA, PB$ với $(O)$ ($A, B$ là các tiếp điểm). Kẻ đường kính $AQ$ của đường tròn $(O)$, đoạn thẳng $PQ$ cắt đường tròn $(O)$ tại điểm thứ hai là $N$ ($N \ne Q$).",
        "c13_a": r"Chứng minh rằng bốn điểm $P, A, O, B$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $\widehat{ANQ} = 90^\circ$ và $PA^2 = PN \cdot PQ$.",
        "c13_sol": r"a) $\widehat{PAO} = \widehat{PBO} = 90^\circ \Rightarrow P, A, O, B$ cùng thuộc đường tròn đường kính $PO$ *(1,25đ)*. b) $\widehat{ANQ} = 90^\circ$; $\triangle PAQ$ vuông tại $A$, đường cao $AN \Rightarrow PA^2 = PN \cdot PQ$ *(1,25đ)*.",
    },
]

# =============================================================================
# TOÁN 9 - BUỔI 02: VÀNH KHUYÊN, HAI ĐƯỜNG TRÒN & TỔNG ÔN ĐƯỜNG TRÒN HK1
# =============================================================================
B2_DATA = [
    {
        "code": "101",
        "short": [
            (r"Giá trị của $\sqrt[3]{-27} + \sqrt{25}$ là:", "2"),
            (r"Rút gọn biểu thức $\sqrt{(2 - \sqrt{5})^2} + 2$ ta được:", r"\sqrt{5}"),
            (r"Nghiệm của bất phương trình $-2x + 6 \ge 0$ là:", r"x \le 3"),
            (r"Trục căn thức ở mẫu của $\dfrac{6}{\sqrt{3}}$ ta được kết quả là:", r"2\sqrt{3}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 10\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"5\text{ cm}"),
            (r"Đường tròn $(O; 5\text{ cm})$, dây $AB$ cách $O$ là $3\text{ cm}$. Độ dài dây $AB$ là:", r"8\text{ cm}"),
            (r"Góc ở tâm $\widehat{AOB} = 80^\circ$. Số đo cung lớn $AB$ bằng:", r"280^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 5\text{ cm})$ và $(O; 3\text{ cm})$ là:", r"16\pi\text{ cm}^2"),
            (r"$(O; 7\text{ cm})$ và $(O'; 4\text{ cm})$ có $OO' = 5\text{ cm}$. Vị trí hai đường tròn là:", "Cắt nhau"),
            (r"Diện tích hình tròn có đường kính $10\text{ cm}$ là:", r"25\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 2x + 3y = 8 \\ x - y = -1 \end{cases}$",
        "c11a_sol": r"Từ PT(2): $x = y - 1 \Rightarrow 2(y - 1) + 3y = 8 \Rightarrow 5y = 10 \Rightarrow y = 2, x = 1$. Nghiệm $\mathbf{(1; 2)}$.",
        "c11b_de": r"Rút gọn biểu thức $A = \left(\dfrac{1}{\sqrt{x}-1} - \dfrac{1}{\sqrt{x}+1}\right) \cdot \dfrac{x - 1}{2\sqrt{x}}$ với $x > 0, x \ne 1$.",
        "c11b_sol": r"$A = \dfrac{2}{x - 1} \cdot \dfrac{x - 1}{2\sqrt{x}} = \mathbf{\dfrac{1}{\sqrt{x}}}$.",
        "c12_de": r"Một mảnh vườn hình chữ nhật có chu vi bằng $60\text{ m}$. Nếu tăng chiều dài thêm $4\text{ m}$ và giảm chiều rộng đi $2\text{ m}$ thì diện tích mảnh vườn tăng thêm $4\text{ m}^2$. Tính chiều dài và chiều rộng ban đầu của mảnh vườn.",
        "c12_sol": r"Gọi chiều dài $x$, rộng $y$ ($x > y > 2$). Hệ: $\begin{cases} x + y = 30 \\ (x + 4)(y - 2) = xy + 4 \end{cases} \Leftrightarrow \begin{cases} x + y = 30 \\ -x + 2y = 6 \end{cases} \Leftrightarrow \mathbf{x = 18\text{ m}, y = 12\text{ m}}$.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $AB$. Lấy điểm $C$ thuộc đường tròn $(O)$ ($C \ne A, C \ne B$). Tiếp tuyến tại $A$ và tiếp tuyến tại $C$ của đường tròn $(O)$ cắt nhau tại $M$.",
        "c13_a": r"Chứng minh rằng bốn điểm $M, A, O, C$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $OM \perp AC$ tại trung điểm $H$ của $AC$ và $OM \parallel BC$.",
        "c13_sol": r"a) $\widehat{MAO} = \widehat{MCO} = 90^\circ \Rightarrow M, A, O, C$ cùng thuộc đường tròn đường kính $MO$ *(1,25đ)*. b) $MA = MC$ (tính chất 2 tiếp tuyến cắt nhau) và $OA = OC \Rightarrow OM$ là trung trực của $AC \Rightarrow OM \perp AC$ tại trung điểm $H$ của $AC$ *(0,75đ)*. Lại có $\widehat{ACB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow BC \perp AC \Rightarrow OM \parallel BC$ *(0,5đ)*.",
    },
    {
        "code": "102",
        "short": [
            (r"Giá trị của $\sqrt[3]{-64} + \sqrt{49}$ là:", "3"),
            (r"Rút gọn biểu thức $\sqrt{(3 - \sqrt{10})^2} + 3$ ta được:", r"\sqrt{10}"),
            (r"Nghiệm của bất phương trình $-3x + 12 \ge 0$ là:", r"x \le 4"),
            (r"Trục căn thức ở mẫu của $\dfrac{10}{\sqrt{5}}$ ta được kết quả là:", r"2\sqrt{5}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 12\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"6\text{ cm}"),
            (r"Đường tròn $(O; 10\text{ cm})$, dây $AB$ cách $O$ là $6\text{ cm}$. Độ dài dây $AB$ là:", r"16\text{ cm}"),
            (r"Góc ở tâm $\widehat{AOB} = 110^\circ$. Số đo cung lớn $AB$ bằng:", r"250^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 6\text{ cm})$ và $(O; 4\text{ cm})$ là:", r"20\pi\text{ cm}^2"),
            (r"$(O; 8\text{ cm})$ và $(O'; 5\text{ cm})$ có $OO' = 6\text{ cm}$. Vị trí hai đường tròn là:", "Cắt nhau"),
            (r"Diện tích hình tròn có đường kính $12\text{ cm}$ là:", r"36\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 3x + 2y = 12 \\ x - y = -1 \end{cases}$",
        "c11a_sol": r"Từ PT(2): $x = y - 1 \Rightarrow 5y = 15 \Rightarrow y = 3, x = 2$. Nghiệm $\mathbf{(2; 3)}$.",
        "c11b_de": r"Rút gọn biểu thức $A = \left(\dfrac{1}{\sqrt{x}-2} - \dfrac{1}{\sqrt{x}+2}\right) \cdot \dfrac{x - 4}{4\sqrt{x}}$ với $x > 0, x \ne 4$.",
        "c11b_sol": r"$A = \dfrac{4}{x - 4} \cdot \dfrac{x - 4}{4\sqrt{x}} = \mathbf{\dfrac{1}{\sqrt{x}}}$.",
        "c12_de": r"Một mảnh vườn hình chữ nhật có chu vi bằng $70\text{ m}$. Nếu tăng chiều dài thêm $3\text{ m}$ và giảm chiều rộng đi $2\text{ m}$ thì diện tích mảnh vườn giảm đi $6\text{ m}^2$. Tính chiều dài và chiều rộng ban đầu của mảnh vườn.",
        "c12_sol": r"Hệ: $\begin{cases} x + y = 35 \\ (x + 3)(y - 2) = xy - 6 \end{cases} \Leftrightarrow \begin{cases} x + y = 35 \\ 2x = 3y \end{cases} \Leftrightarrow \mathbf{x = 21\text{ m}, y = 14\text{ m}}$.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $MN$. Lấy điểm $P$ thuộc đường tròn $(O)$ ($P \ne M, P \ne N$). Tiếp tuyến tại $M$ và tiếp tuyến tại $P$ của đường tròn $(O)$ cắt nhau tại $K$.",
        "c13_a": r"Chứng minh rằng bốn điểm $K, M, O, P$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $OK \perp MP$ tại trung điểm $I$ của $MP$ và $OK \parallel NP$.",
        "c13_sol": r"a) $\widehat{KMO} = \widehat{KPO} = 90^\circ \Rightarrow K, M, O, P$ cùng thuộc đường tròn đường kính $KO$ *(1,25đ)*. b) $KM = KP, OM = OP \Rightarrow OK$ là trung trực $MP \Rightarrow OK \perp MP$ tại trung điểm $I$; $\widehat{MPN} = 90^\circ \Rightarrow NP \perp MP \Rightarrow OK \parallel NP$ *(1,25đ)*.",
    },
    {
        "code": "103",
        "short": [
            (r"Giá trị của $\sqrt[3]{-8} + \sqrt{36}$ là:", "4"),
            (r"Rút gọn biểu thức $\sqrt{(4 - \sqrt{17})^2} + 4$ ta được:", r"\sqrt{17}"),
            (r"Nghiệm của bất phương trình $-4x + 20 \ge 0$ là:", r"x \le 5"),
            (r"Trục căn thức ở mẫu của $\dfrac{14}{\sqrt{7}}$ ta được kết quả là:", r"2\sqrt{7}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 14\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"7\text{ cm}"),
            (r"Đường tròn $(O; 13\text{ cm})$, dây $AB$ cách $O$ là $5\text{ cm}$. Độ dài dây $AB$ là:", r"24\text{ cm}"),
            (r"Góc ở tâm $\widehat{AOB} = 100^\circ$. Số đo cung lớn $AB$ bằng:", r"260^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 7\text{ cm})$ và $(O; 5\text{ cm})$ là:", r"24\pi\text{ cm}^2"),
            (r"$(O; 6\text{ cm})$ và $(O'; 3\text{ cm})$ có $OO' = 12\text{ cm}$. Vị trí hai đường tròn là:", "Ngoài nhau"),
            (r"Diện tích hình tròn có đường kính $14\text{ cm}$ là:", r"49\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 2x + 5y = 14 \\ x - y = 0 \end{cases}$",
        "c11a_sol": r"$x = y \Rightarrow 7x = 14 \Rightarrow \mathbf{(x; y) = (2; 2)}$.",
        "c11b_de": r"Rút gọn biểu thức $A = \left(\dfrac{1}{\sqrt{x}-3} - \dfrac{1}{\sqrt{x}+3}\right) \cdot \dfrac{x - 9}{6\sqrt{x}}$ với $x > 0, x \ne 9$.",
        "c11b_sol": r"$A = \dfrac{6}{x - 9} \cdot \dfrac{x - 9}{6\sqrt{x}} = \mathbf{\dfrac{1}{\sqrt{x}}}$.",
        "c12_de": r"Một mảnh vườn hình chữ nhật có chu vi bằng $80\text{ m}$. Nếu giảm chiều dài đi $4\text{ m}$ và tăng chiều rộng thêm $2\text{ m}$ thì diện tích mảnh vườn giảm đi $24\text{ m}^2$. Tính chiều dài và chiều rộng ban đầu của mảnh vườn.",
        "c12_sol": r"Hệ: $\begin{cases} x + y = 40 \\ (x - 4)(y + 2) = xy - 24 \end{cases} \Leftrightarrow \begin{cases} x + y = 40 \\ x - 2y = -8 \end{cases} \Leftrightarrow \mathbf{x = 24\text{ m}, y = 16\text{ m}}$.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $EF$. Lấy điểm $D$ thuộc đường tròn $(O)$ ($D \ne E, D \ne F$). Tiếp tuyến tại $E$ và tiếp tuyến tại $D$ của đường tròn $(O)$ cắt nhau tại $S$.",
        "c13_a": r"Chứng minh rằng bốn điểm $S, E, O, D$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $OS \perp ED$ tại trung điểm $H$ của $ED$ và $OS \parallel FD$.",
        "c13_sol": r"a) $\widehat{SEO} = \widehat{SDO} = 90^\circ \Rightarrow S, E, O, D$ cùng thuộc đường tròn đường kính $SO$ *(1,25đ)*. b) $OS$ là trung trực $ED \Rightarrow OS \perp ED$ tại trung điểm $H$; $\widehat{EDF} = 90^\circ \Rightarrow FD \perp ED \Rightarrow OS \parallel FD$ *(1,25đ)*.",
    },
    {
        "code": "104",
        "short": [
            (r"Giá trị của $\sqrt[3]{-125} + \sqrt{64}$ là:", "3"),
            (r"Rút gọn biểu thức $\sqrt{(5 - \sqrt{26})^2} + 5$ ta được:", r"\sqrt{26}"),
            (r"Nghiệm của bất phương trình $-5x + 15 \ge 0$ là:", r"x \le 3"),
            (r"Trục căn thức ở mẫu của $\dfrac{12}{\sqrt{6}}$ ta được kết quả là:", r"2\sqrt{6}"),
            (r"$\triangle ABC$ vuông tại $A$ có $BC = 16\text{ cm}, \widehat{B} = 30^\circ$. Độ dài $AC$ là:", r"8\text{ cm}"),
            (r"Đường tròn $(O; 15\text{ cm})$, dây $AB$ cách $O$ là $9\text{ cm}$. Độ dài dây $AB$ là:", r"24\text{ cm}"),
            (r"Góc ở tâm $\widehat{AOB} = 130^\circ$. Số đo cung lớn $AB$ bằng:", r"230^\circ"),
            (r"Diện tích hình vành khuyên giới hạn bởi $(O; 8\text{ cm})$ và $(O; 6\text{ cm})$ là:", r"28\pi\text{ cm}^2"),
            (r"$(O; 5\text{ cm})$ và $(O'; 2\text{ cm})$ có $OO' = 10\text{ cm}$. Vị trí hai đường tròn là:", "Ngoài nhau"),
            (r"Diện tích hình tròn có đường kính $16\text{ cm}$ là:", r"64\pi\text{ cm}^2"),
        ],
        "c11a_de": r"Giải hệ phương trình: $\begin{cases} 4x + y = 13 \\ x - y = 2 \end{cases}$",
        "c11a_sol": r"Cộng 2 PT: $5x = 15 \Rightarrow x = 3, y = 1$. Nghiệm $\mathbf{(3; 1)}$.",
        "c11b_de": r"Rút gọn biểu thức $A = \left(\dfrac{1}{\sqrt{x}-1} + \dfrac{1}{\sqrt{x}+1}\right) \cdot \dfrac{x - 1}{2\sqrt{x}}$ với $x > 0, x \ne 1$.",
        "c11b_sol": r"$A = \dfrac{2\sqrt{x}}{x - 1} \cdot \dfrac{x - 1}{2\sqrt{x}} = \mathbf{1}$.",
        "c12_de": r"Một mảnh vườn hình chữ nhật có chu vi bằng $50\text{ m}$. Nếu tăng chiều dài thêm $5\text{ m}$ và giảm chiều rộng đi $2\text{ m}$ thì diện tích mảnh vườn tăng thêm $10\text{ m}^2$. Tính chiều dài và chiều rộng ban đầu của mảnh vườn.",
        "c12_sol": r"Hệ: $\begin{cases} x + y = 25 \\ (x + 5)(y - 2) = xy + 10 \end{cases} \Leftrightarrow \begin{cases} x + y = 25 \\ -2x + 5y = 20 \end{cases} \Leftrightarrow \mathbf{x = 15\text{ m}, y = 10\text{ m}}$.",
        "c13_stem": r"Cho đường tròn $(O; R)$ đường kính $PQ$. Lấy điểm $E$ thuộc đường tròn $(O)$ ($E \ne P, E \ne Q$). Tiếp tuyến tại $P$ và tiếp tuyến tại $E$ của đường tròn $(O)$ cắt nhau tại $D$.",
        "c13_a": r"Chứng minh rằng bốn điểm $D, P, O, E$ cùng thuộc một đường tròn.",
        "c13_b": r"Chứng minh rằng $OD \perp PE$ tại trung điểm $K$ của $PE$ và $OD \parallel QE$.",
        "c13_sol": r"a) $\widehat{DPO} = \widehat{DEO} = 90^\circ \Rightarrow D, P, O, E$ cùng thuộc đường tròn đường kính $DO$ *(1,25đ)*. b) $OD$ là trung trực $PE \Rightarrow OD \perp PE$ tại trung điểm $K$; $\widehat{PEQ} = 90^\circ \Rightarrow QE \perp PE \Rightarrow OD \parallel QE$ *(1,25đ)*.",
    },
]

def run_session(buoi_num, topic, data, dk11=21, dk12=16, dk13=16):
    bdir = os.path.join(BASE_DIR, f"buoi_{buoi_num}")
    tex_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.tex"
    pdf_name = f"Phieu_Kiem_Tra_Tuan_14_Buoi_0{buoi_num}.pdf"
    with open(os.path.join(bdir, tex_name), "w", encoding="utf-8") as f:
        f.write(build_session_tex(buoi_num, data, dk11=dk11, dk12=dk12, dk13=dk13))
    with open(os.path.join(bdir, "DAP_AN_VA_THANG_DIEM.md"), "w", encoding="utf-8") as f:
        f.write(build_dap_an_md(buoi_num, topic, data))
    for _ in (1, 2):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", tex_name], cwd=bdir, capture_output=True, text=True, errors="replace")
    if res.returncode != 0:
        print(f"ERROR LOP9 B{buoi_num}:", res.stdout[-1000:])
    doc = pymupdf.open(os.path.join(bdir, pdf_name))
    print(f"LOP9 Buoi {buoi_num}: {len(doc)} pages (Target: 8)")
    for i in range(min(2, len(doc))):
        pix = doc[i].get_pixmap(dpi=140)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        ys = np.where(np.mean(arr, axis=2) < 250)[0]
        m = ((pix.h - ys[-1]) / 140.0) * 25.4 if len(ys) else 0
        print(f"  Page {i+1}: bottom = {m:.2f} mm")
    doc[0].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t14_lop9_b{buoi_num}_p1.png"))
    doc[1].get_pixmap(dpi=140).save(os.path.join(BRAIN_DIR, f"t14_lop9_b{buoi_num}_p2.png"))
    doc.close()
    for ext in (".aux", ".log", ".thm"):
        p = os.path.join(bdir, tex_name.replace(".tex", ext))
        if os.path.exists(p): os.remove(p)

if __name__ == "__main__":
    run_session(1, "Độ dài cung tròn, Diện tích quạt tròn & Tiếp tuyến - Cát tuyến", B1_DATA, dk11=19, dk12=15, dk13=15)
    run_session(2, "Vị trí hai đường tròn, Hình vành khuyên & Tổng ôn Đường tròn HK1", B2_DATA, dk11=21, dk12=16, dk13=17)
