# -*- coding: utf-8 -*-
"""
Dữ liệu 10 Đề ôn tập Cuối Học kì I Toán 8 — Chuẩn cấu trúc mới Hà Tĩnh (2026–2027)
Bám sát SGK Kết nối tri thức (Chương I -> Chương V) & Công văn 7991/BGDĐT-GDTrH:
  - Phần I (3,0đ): 12 câu Trắc nghiệm nhiều lựa chọn (0,25đ/câu)
  - Phần II (2,0đ): 2 câu Trắc nghiệm Đúng / Sai (1,0đ/câu, 4 ý a-d)
  - Phần III (2,0đ): 4 câu Trắc nghiệm trả lời ngắn (0,5đ/câu)
  - Phần IV (3,0đ): 4 câu Tự luận (Câu 19: 0,75đ; Câu 20: 0,50đ; Câu 21: 1,25đ; Câu 22: 0,50đ)
"""

# ================= MACRO HÌNH TIKZ DÙNG CHUNG =================
TIKZ_MACROS = r'''
% 1. Hình Thalès thực tế (cột cờ / cây / tòa nhà song song cọc tiêu): #1=BC(cọc), #2=AB(bóng cọc), #3=AD(bóng vật)
\newcommand{\hinhThalesBong}[3]{%
\begin{tikzpicture}[scale=0.52, baseline=(current bounding box.center), every node/.style={font=\scriptsize}]
  \coordinate (A) at (0,0);
  \coordinate (B) at (1.7,0);
  \coordinate (D) at (4.6,0);
  \coordinate (C) at (1.7,1.1);
  \coordinate (E) at (4.6,2.98);
  \draw[thick] (A) -- (D) -- (E) -- cycle;
  \draw[thick, blue!75!black] (B) -- (C);
  \draw (1.7,0.22) -- (1.48,0.22) -- (1.48,0);
  \draw (4.6,0.22) -- (4.38,0.22) -- (4.38,0);
  \node[below left] at (A) {$A$};
  \node[below] at (B) {$B$};
  \node[below right] at (D) {$D$};
  \node[above left] at (C) {$C$};
  \node[above right] at (E) {$E$};
  \node[right] at (1.72,0.52) {#1};
  \node[below=1pt] at (0.85,0) {#2};
  \draw[<->, thin] (0,-0.78) -- (4.6,-0.78) node[midway, below=0.5pt] {#3};
\end{tikzpicture}%
}

% 2. Hình Thalès đo khoảng cách (sông/ao/kênh, tam giác MN//BC): #1=AM, #2=MB, #3=MN
\newcommand{\hinhThalesTamGiac}[3]{%
\begin{tikzpicture}[scale=0.56, baseline=(current bounding box.center), every node/.style={font=\scriptsize}]
  \coordinate (A) at (1.9,2.6);
  \coordinate (B) at (0,0);
  \coordinate (C) at (4.2,0);
  \coordinate (M) at ($(A)!0.44!(B)$);
  \coordinate (N) at ($(A)!0.44!(C)$);
  \draw[thick] (A) -- (B) -- (C) -- cycle;
  \draw[thick, blue!75!black] (M) -- (N);
  \node[above] at (A) {$A$};
  \node[below left] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[left] at (M) {$M$};
  \node[right] at (N) {$N$};
  \node[above left] at ($(A)!0.5!(M)$) {#1};
  \node[below left] at ($(M)!0.5!(B)$) {#2};
  \node[below=1pt] at ($(M)!0.5!(N)$) {#3};
\end{tikzpicture}%
}

% 3. Hình phân giác trong tam giác ABC (AD là phân giác): #1=AB, #2=AC, #3=DB
\newcommand{\hinhPhanGiac}[3]{%
\begin{tikzpicture}[scale=0.54, baseline=(current bounding box.center), every node/.style={font=\scriptsize}]
  \coordinate (A) at (1.5,2.5);
  \coordinate (B) at (0,0);
  \coordinate (C) at (4.5,0);
  \coordinate (D) at (1.95,0);
  \draw[thick] (A) -- (B) -- (C) -- cycle;
  \draw[thick, blue!75!black] (A) -- (D);
  \node[above] at (A) {$A$};
  \node[below left] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[below=1pt] at (D) {$D$};
  \node[above left] at ($(A)!0.5!(B)$) {#1};
  \node[above right] at ($(A)!0.5!(C)$) {#2};
  \node[below=1pt] at (0.95,0) {#3};
\end{tikzpicture}%
}

% 4. Hình bình hành câu 14 Đ/S: #1=AB, #2=AD, #3=góc A
\newcommand{\hinhHBH}[3]{%
\begin{tikzpicture}[scale=0.46, baseline=(current bounding box.center), every node/.style={font=\scriptsize}]
  \coordinate (A) at (0,0);
  \coordinate (B) at (3.6,0);
  \coordinate (D) at (60:2.2);
  \coordinate (C) at ($(D)+(3.6,0)$);
  \draw[thick] (A) -- (B) -- (C) -- (D) -- cycle;
  \draw[dashed, gray] (A) -- (C);
  \draw[dashed, gray] (B) -- (D);
  \node[below left] at (A) {$A$};
  \node[below right] at (B) {$B$};
  \node[above right] at (C) {$C$};
  \node[above left] at (D) {$D$};
  \node[below] at (1.8,0) {#1};
  \node[left] at ($(A)!0.5!(D)$) {#2};
  \node[right] at (0.35,0.42) {#3};
\end{tikzpicture}%
}

% 5. Hình chữ nhật có 2 đường chéo cắt tại O: #1=AB, #2=BC
\newcommand{\hinhHCN}[2]{%
\begin{tikzpicture}[scale=0.48, baseline=(current bounding box.center), every node/.style={font=\scriptsize}]
  \coordinate (A) at (0,2.0);
  \coordinate (B) at (3.4,2.0);
  \coordinate (C) at (3.4,0);
  \coordinate (D) at (0,0);
  \coordinate (O) at (1.7,1.0);
  \draw[thick] (A) -- (B) -- (C) -- (D) -- cycle;
  \draw (A) -- (C) (B) -- (D);
  \fill (O) circle (1.3pt);
  \node[above left] at (A) {$A$};
  \node[above right] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[below left] at (D) {$D$};
  \node[above] at (O) {$O$};
  \node[above] at (1.7,2.0) {#1};
  \node[right] at (3.4,1.0) {#2};
\end{tikzpicture}%
}
'''

# 10 HÌNH TIKZ LỜI GIẢI CÂU 21 (CHỈ VẼ TRONG PHẦN LỜI GIẢI ĐỂ ĐỀ THI GỌN ĐÚNG 2 TRANG A4)
TIKZ_SOL_21 = {
    1: r'''\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \coordinate (A) at (0,0); \coordinate (B) at (0,2.8); \coordinate (C) at (4.0,0);
  \coordinate (M) at (2.0,1.4); \coordinate (D) at (0,1.4); \coordinate (E) at (2.0,0); \coordinate (F) at (2.0,-1.4);
  \draw[thick] (A)--(B)--(C)--cycle; \draw[thick] (M)--(D) (M)--(E) (A)--(M) (D)--(E);
  \draw[dashed, thick] (E)--(F) (A)--(F) (C)--(F);
  \draw (0,0.22)--(0.22,0.22)--(0.22,0) (0,1.62)--(0.22,1.62)--(0.22,1.4) (1.78,0)--(1.78,0.22)--(2.0,0.22);
  \node[below left] at (A) {$A$}; \node[above left] at (B) {$B$}; \node[below right] at (C) {$C$};
  \node[above right] at (M) {$M$}; \node[left] at (D) {$D$}; \node[above right] at (E) {$E$}; \node[below] at (F) {$F$};
\end{tikzpicture}''',
    2: r'''\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \coordinate (A) at (0,0); \coordinate (B) at (0,2.6); \coordinate (C) at (4.4,0);
  % H foot of A on BC: B(0,2.6), C(4.4,0) => t = 2.6^2/(2.6^2+4.4^2)=6.76/26.12=0.2588 => H=(1.14, 1.93)
  \coordinate (H) at (1.14,1.93); \coordinate (D) at (0,1.93); \coordinate (E) at (1.14,0); \coordinate (K) at (2.28,0);
  \draw[thick] (A)--(B)--(C)--cycle; \draw[thick] (A)--(H) (H)--(D) (H)--(E) (D)--(E);
  \draw[dashed, thick] (H)--(K);
  \draw (0,0.22)--(0.22,0.22)--(0.22,0) (0,1.71)--(0.22,1.71)--(0.22,1.93) (0.92,0)--(0.92,0.22)--(1.14,0.22);
  \node[below left] at (A) {$A$}; \node[above left] at (B) {$B$}; \node[below right] at (C) {$C$};
  \node[above right] at (H) {$H$}; \node[left] at (D) {$D$}; \node[below] at (E) {$E$}; \node[below] at (K) {$K$};
\end{tikzpicture}''',
    3: r'''\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \coordinate (D) at (0,0); \coordinate (C) at (4.6,0); \coordinate (A) at (1.0,2.0); \coordinate (B) at (5.6,2.0);
  \coordinate (M) at (3.3,2.0); \coordinate (N) at (2.3,0);
  \coordinate (I) at (1.65,1.0); \coordinate (K) at (3.95,1.0);
  \draw[thick] (A)--(B)--(C)--(D)--cycle; \draw[thick] (M)--(N) (A)--(N) (D)--(M) (B)--(N) (C)--(M);
  \node[above left] at (A) {$A$}; \node[above right] at (B) {$B$}; \node[below right] at (C) {$C$}; \node[below left] at (D) {$D$};
  \node[above] at (M) {$M$}; \node[below] at (N) {$N$}; \node[left] at (I) {$I$}; \node[right] at (K) {$K$};
\end{tikzpicture}''',
    4: r'''\begin{tikzpicture}[scale=0.68, every node/.style={font=\footnotesize}]
  \coordinate (B) at (0,0); \coordinate (C) at (4.4,0); \coordinate (A) at (1.4,3.0);
  % H = orthocenter: x=1.4, (1.4-0)(1.4-4.4) + y*3 = 0 => y = 4.2/3 = 1.4
  \coordinate (H) at (1.4,1.4); \coordinate (M) at (2.2,0); \coordinate (K) at (3.0,-1.4); \coordinate (I) at (2.2,0.8);
  % D on AC, E on AB
  \coordinate (D) at (2.9,1.5); \coordinate (E) at (0.8,1.72);
  \draw[thick] (A)--(B)--(C)--cycle; \draw[thick] (B)--(D) (C)--(E) (A)--(H);
  \draw[dashed, thick] (B)--(K)--(C) (H)--(K) (A)--(K) (M)--(I);
  \node[above] at (A) {$A$}; \node[below left] at (B) {$B$}; \node[below right] at (C) {$C$};
  \node[above left] at (H) {$H$}; \node[below left] at (M) {$M$}; \node[below] at (K) {$K$};
  \node[right] at (I) {$I$}; \node[above right] at (D) {$D$}; \node[above left] at (E) {$E$};
\end{tikzpicture}''',
    5: r'''\begin{tikzpicture}[scale=0.68, every node/.style={font=\footnotesize}]
  \coordinate (D) at (0,0); \coordinate (C) at (2.8,0); \coordinate (E) at (5.6,0);
  \coordinate (A) at (0,2.2); \coordinate (B) at (2.8,2.2); \coordinate (O) at (1.4,1.1); \coordinate (F) at (2.8,1.1);
  \draw[thick] (A)--(B)--(C)--(D)--cycle; \draw[thick] (C)--(E)--(B) (A)--(C) (B)--(D) (A)--(E);
  \draw[dashed, thick] (O)--(F)--(C);
  \node[above left] at (A) {$A$}; \node[above right] at (B) {$B$}; \node[below] at (C) {$C$};
  \node[below left] at (D) {$D$}; \node[below right] at (E) {$E$}; \node[left] at (O) {$O$}; \node[above right] at (F) {$F$};
\end{tikzpicture}''',
    6: r'''\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \coordinate (B) at (0,0); \coordinate (C) at (4.0,0); \coordinate (M) at (2.0,0); \coordinate (A) at (2.0,3.0);
  \coordinate (I) at (3.0,1.5); \coordinate (K) at (4.0,3.0); \coordinate (N) at (1.0,1.5);
  \draw[thick] (A)--(B)--(C)--cycle; \draw[thick] (A)--(M) (A)--(K)--(C) (M)--(K);
  \draw[dashed, thick] (M)--(N) (N)--(I);
  \node[above] at (A) {$A$}; \node[below left] at (B) {$B$}; \node[below right] at (C) {$C$};
  \node[below] at (M) {$M$}; \node[right] at (I) {$I$}; \node[above right] at (K) {$K$}; \node[left] at (N) {$N$};
\end{tikzpicture}''',
    7: r'''\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \coordinate (B) at (0,0); \coordinate (C) at (4.5,0); \coordinate (A) at (1.3,2.6);
  \coordinate (D) at (1.8,0); % DB/DC = 4/6 = 2/3 -> 1.8 / 2.7
  \coordinate (F) at ($(A)!0.6!(B)$); \coordinate (E) at ($(A)!0.4!(C)$);
  \draw[thick] (A)--(B)--(C)--cycle; \draw[thick] (A)--(D) (D)--(E) (D)--(F);
  \node[above] at (A) {$A$}; \node[below left] at (B) {$B$}; \node[below right] at (C) {$C$};
  \node[below] at (D) {$D$}; \node[above right] at (E) {$E$}; \node[above left] at (F) {$F$};
\end{tikzpicture}''',
    8: r'''\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \coordinate (D) at (0,0); \coordinate (C) at (5.0,0); \coordinate (A) at (1.1,2.4); \coordinate (B) at (3.5,2.4);
  \coordinate (M) at (0.55,1.2); \coordinate (N) at (4.25,1.2);
  \coordinate (E) at (1.75,1.2); \coordinate (F) at (3.05,1.2);
  \draw[thick] (A)--(B)--(C)--(D)--cycle; \draw[thick] (A)--(C) (B)--(D) (M)--(N);
  \node[above left] at (A) {$A$}; \node[above right] at (B) {$B$}; \node[below right] at (C) {$C$}; \node[below left] at (D) {$D$};
  \node[left] at (M) {$M$}; \node[right] at (N) {$N$}; \node[above left] at (E) {$E$}; \node[above right] at (F) {$F$};
\end{tikzpicture}''',
    9: r'''\begin{tikzpicture}[scale=0.68, every node/.style={font=\footnotesize}]
  \coordinate (D) at (0,0); \coordinate (A) at (0,2.6); \coordinate (B) at (2.6,2.6); \coordinate (C) at (2.6,0);
  \coordinate (E) at (0.9,2.6); \coordinate (F) at (2.6,-0.9);
  \coordinate (I) at (1.75,0.85); \coordinate (K) at (3.5,1.7);
  \draw[thick] (A)--(B)--(C)--(D)--cycle; \draw[thick] (C)--(F) (D)--(E)--(F)--cycle;
  \draw[dashed, thick] (E)--(K)--(F) (D)--(K) (A)--(C);
  \node[above left] at (A) {$A$}; \node[above right] at (B) {$B$}; \node[below right] at (C) {$C$}; \node[below left] at (D) {$D$};
  \node[above] at (E) {$E$}; \node[below] at (F) {$F$}; \node[below left] at (I) {$I$}; \node[right] at (K) {$K$};
\end{tikzpicture}''',
    10: r'''\begin{tikzpicture}[scale=0.72, every node/.style={font=\footnotesize}]
  \coordinate (B) at (0,0); \coordinate (C) at (4.8,0); \coordinate (M) at (2.4,0); \coordinate (A) at (1.8,2.8);
  \coordinate (D) at ($(A)!0.55!(B)$); \coordinate (E) at ($(A)!0.55!(C)$); \coordinate (I) at ($(A)!0.55!(M)$);
  \draw[thick] (A)--(B)--(C)--cycle; \draw[thick] (A)--(M) (M)--(D) (M)--(E) (D)--(E);
  \node[above] at (A) {$A$}; \node[below left] at (B) {$B$}; \node[below right] at (C) {$C$};
  \node[below] at (M) {$M$}; \node[left] at (D) {$D$}; \node[right] at (E) {$E$}; \node[above right] at (I) {$I$};
\end{tikzpicture}''',
}

# ================= DỮ LIỆU 10 ĐỀ THI ĐẦY ĐỦ =================
# Mỗi câu Phần I: (prompt, [A, B, C, D], correct_idx 0..3)
# Mỗi câu Phần II: (prompt, tikz_or_empty, [(text, bool_is_true), ... x4], brief_sol)
# Mỗi câu Phần III: (prompt, tikz_or_empty, ans_tex, brief_sol)
# Phần IV:
#   q19: (part_a, part_b, sol_a, sol_b)
#   q20: (prompt, table_tex_or_empty, sol_text)
#   q21: (intro, part_a, part_b, sol_a, sol_b)
#   q22: (prompt, sol_text)

EXAMS = [
    # ==================== ĐỀ 01 ====================
    {
        "num": 1,
        "p1": [
            (r"Biểu thức nào sau đây là đơn thức?", [r"$x^2 + y$", r"$-5x^2y^3$", r"$\dfrac{3}{x}$", r"$2x - 1$"], 1),
            (r"Bậc của đa thức $A = 4x^3y^2 - 5xy^4 + 2x^2y - 7$ là:", ["$3$", "$4$", "$5$", "$6$"], 2),
            (r"Khai triển hằng đẳng thức $(2x - 3)^2$ ta được:", [r"$4x^2 - 9$", r"$4x^2 - 6x + 9$", r"$4x^2 - 12x + 9$", r"$2x^2 - 12x + 9$"], 2),
            (r"Phân tích đa thức $x^2 - 16$ thành nhân tử ta được:", [r"$(x - 4)^2$", r"$(x - 4)(x + 4)$", r"$(x - 8)(x + 8)$", r"$(x + 4)^2$"], 1),
            (r"Tứ giác $ABCD$ có $\widehat{A} = 80^\circ, \widehat{B} = 110^\circ, \widehat{C} = 70^\circ$. Số đo $\widehat{D}$ bằng:", [r"$90^\circ$", r"$100^\circ$", r"$110^\circ$", r"$80^\circ$"], 1),
            (r"Hình bình hành có hai đường chéo bằng nhau là:", ["hình thang cân", "hình thoi", "hình chữ nhật", "hình bình hành thường"], 2),
            (r"Hình vuông có hai đường chéo:", ["bằng nhau và vuông góc tại trung điểm mỗi đường", "chỉ bằng nhau", "chỉ vuông góc", "song song với nhau"], 0),
            (r"Cho $\triangle ABC$, $M \in AB, N \in AC$ sao cho $MN \parallel BC$. Khẳng định nào đúng?", [r"$\dfrac{AM}{AB} = \dfrac{AN}{AC}$", r"$\dfrac{AM}{MB} = \dfrac{AC}{AN}$", r"$\dfrac{AM}{AB} = \dfrac{NC}{AC}$", r"$\dfrac{MB}{AB} = \dfrac{AN}{AC}$"], 0),
            (r"Đường trung bình $MN$ của $\triangle ABC$ ($M, N$ là trung điểm $AB, AC$) có độ dài $MN = 7\text{ cm}$. Độ dài cạnh $BC$ là:", [r"$3{,}5\text{ cm}$", r"$7\text{ cm}$", r"$14\text{ cm}$", r"$21\text{ cm}$"], 2),
            (r"Cho $\triangle ABC$ có $AD$ là tia phân giác trong ($D \in BC$). Khẳng định đúng là:", [r"$\dfrac{DB}{DC} = \dfrac{AC}{AB}$", r"$\dfrac{DB}{DC} = \dfrac{AB}{AC}$", r"$\dfrac{DB}{BC} = \dfrac{AB}{AC}$", r"$\dfrac{DA}{DC} = \dfrac{AB}{BC}$"], 1),
            (r"Dữ liệu nào sau đây là dữ liệu định tính (không phải là số)?", ["Chiều cao của học sinh lớp 8A", "Số điểm 10 môn Toán trong tháng", "Xếp loại học lực: Tốt, Khá, Đạt, Chưa đạt", "Cân nặng của học sinh"], 2),
            (r"Để biểu diễn tỉ lệ phần trăm các loại sách trong thư viện nhà trường, biểu đồ thích hợp nhất là:", ["Biểu đồ đoạn thẳng", "Biểu đồ hình quạt tròn", "Biểu đồ tranh", "Bảng tần số"], 1),
        ],
        "p2": [
            (
                r"Cho hai đa thức $P = x^2 - 4xy + 5$ và $Q = 2x^2 + 4xy - 2$.", "",
                [
                    (r"Đa thức $P$ có bậc bằng $2$.", True),
                    (r"$P + Q = 3x^2 + 3$.", True),
                    (r"$Q - P = x^2 + 8xy + 3$.", False),
                    (r"$P + 4y^2 \ge 5$ với mọi giá trị của $x, y$.", True),
                ],
                r"a) Đúng (bậc 2). b) Đúng ($3x^2+3$). c) Sai ($Q-P = x^2+8xy-7$). d) Đúng ($P+4y^2 = (x-2y)^2 + 5 \ge 5$).",
            ),
            (
                r"Cho hình bình hành $ABCD$ có $AB = 8\text{ cm}$, $AD = 5\text{ cm}$, $\widehat{A} = 60^\circ$.", r"\hinhHBH{8 cm}{5 cm}{$60^\circ$}",
                [
                    (r"Độ dài cạnh $CD = 8\text{ cm}$.", True),
                    (r"Số đo góc $\widehat{C} = 120^\circ$.", False),
                    (r"Hai đường chéo $AC$ và $BD$ cắt nhau tại trung điểm của mỗi đường.", True),
                    (r"Chu vi hình bình hành $ABCD$ bằng $26\text{ cm}$.", True),
                ],
                r"a) Đúng ($CD=AB=8$). b) Sai ($\widehat{C}=\widehat{A}=60^\circ$). c) Đúng. d) Đúng ($2(8+5)=26$).",
            ),
        ],
        "p3": [
            (r"Tính nhanh giá trị của biểu thức $A = 65^2 - 35^2$.", "", "3000", r"$(65-35)(65+35) = 30 \cdot 100 = 3000$."),
            (r"Để đo chiều cao cột cờ $DE$, người ta cắm cọc $BC = 1{,}5\text{ m}$ vuông góc mặt đất, đo bóng cọc $AB = 2\text{ m}$ và bóng cột cờ $AD = 12\text{ m}$ (hình bên). Chiều cao cột cờ $DE$ (đơn vị: mét) là:", r"\hinhThalesBong{1,5 m}{2 m}{12 m}", "9", r"$BC \parallel DE \Rightarrow \frac{BC}{DE}=\frac{AB}{AD} \Rightarrow DE = \frac{1{,}5 \cdot 12}{2} = 9\text{ m}$."),
            (r"Cho $\triangle ABC$ có $AB = 6\text{ cm}, AC = 9\text{ cm}$, tia phân giác $AD$ ($D \in BC$) có $DB = 4\text{ cm}$ (hình bên). Độ dài $DC$ (cm) là:", r"\hinhPhanGiac{6 cm}{9 cm}{4 cm}", "6", r"$\frac{DB}{DC} = \frac{AB}{AC} \Rightarrow \frac{4}{DC} = \frac{6}{9} \Rightarrow DC = 6\text{ cm}$."),
            (r"Một lớp 8 có $40$ học sinh, biểu đồ quạt tròn cho thấy $35\%$ đạt học sinh Giỏi. Số học sinh Giỏi của lớp đó là:", "", "14", r"$40 \cdot 35\% = 14$ học sinh."),
        ],
        "p4": {
            "q19": (
                r"Rút gọn biểu thức $A = (x + 3)^2 - (x - 2)(x + 2)$.",
                r"Tìm $x$, biết: $x(x - 5) + 3(x - 5) = 0$.",
                r"$A = (x^2 + 6x + 9) - (x^2 - 4) = 6x + 13$. (0,375đ)",
                r"$(x - 5)(x + 3) = 0 \Rightarrow x = 5$ hoặc $x = -3$. (0,375đ)",
            ),
            "q20": (
                r"Bảng sau thống kê số học sinh Giỏi của bốn khối ở một trường THCS: Khối 6: $45$ HS; Khối 7: $40$ HS; Khối 8: $50$ HS; Khối 9: $65$ HS. Tính tổng số học sinh Giỏi của toàn trường và tỉ lệ phần trăm học sinh Giỏi của Khối 8 so với toàn trường.",
                r"Tổng số HS Giỏi: $45 + 40 + 50 + 65 = 200$ HS (0,25đ). Tỉ lệ Khối 8: $\dfrac{50}{200}\cdot 100\% = 25\%$ (0,25đ).",
            ),
            "q21": (
                r"Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$), trung tuyến $AM$. Kẻ $MD \perp AB$ ($D \in AB$) và $ME \perp AC$ ($E \in AC$).",
                r"Chứng minh tứ giác $ADME$ là hình chữ nhật và $DE = \dfrac{1}{2}BC$.",
                r"Gọi $F$ là điểm đối xứng với $M$ qua $E$. Chứng minh $AMCF$ là hình thoi. Tìm điều kiện của $\triangle ABC$ để $ADME$ là hình vuông.",
                r"Tứ giác $ADME$ có $\widehat{A}=\widehat{D}=\widehat{E}=90^\circ \Rightarrow ADME$ là HCN (0,35đ). Suy ra $DE = AM$; mà $AM$ là trung tuyến ứng với cạnh huyền $BC$ nên $AM = \frac{1}{2}BC \Rightarrow DE = \frac{1}{2}BC$ (0,30đ).",
                r"$ME \perp AC$ tại $E$, $E$ là trung điểm $MF$ và $E$ cũng là trung điểm $AC$ (vì $ME \parallel AB$ và $M$ là trung điểm $BC$) $\Rightarrow AMCF$ có hai đường chéo vuông góc tại trung điểm mỗi đường nên là hình thoi (0,35đ). HCN $ADME$ là hình vuông $\Leftrightarrow AM$ là phân giác $\widehat{BAC} \Leftrightarrow \triangle ABC$ vuông cân tại $A$ (0,25đ).",
            ),
            "q22": (
                r"Tìm giá trị nhỏ nhất của biểu thức $P = x^2 - 6x + y^2 + 4y + 20$.",
                r"Ta có $P = (x^2 - 6x + 9) + (y^2 + 4y + 4) + 7 = (x - 3)^2 + (y + 2)^2 + 7 \ge 7$ với mọi $x, y$ (0,25đ). Dấu ``$=$'' xảy ra $\Leftrightarrow x = 3$ và $y = -2$. Vậy $\min P = 7$ khi $x = 3, y = -2$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 02 ====================
    {
        "num": 2,
        "p1": [
            (r"Đơn thức đồng dạng với đơn thức $-3x^2y$ là:", [r"$3xy^2$", r"$5x^2y$", r"$-3x^2y^2$", r"$2xy$"], 1),
            (r"Kết quả của phép chia $(15x^4y^2) : (5x^2y)$ là:", [r"$3x^2y$", r"$3x^2y^2$", r"$10x^2y$", r"$3xy$"], 0),
            (r"Biểu thức $x^3 + 8$ được phân tích thành nhân tử là:", [r"$(x + 2)(x^2 + 2x + 4)$", r"$(x + 2)(x^2 - 2x + 4)$", r"$(x - 2)(x^2 + 2x + 4)$", r"$(x + 2)^3$"], 1),
            (r"Giá trị của biểu thức $x^2 - 8x + 16$ tại $x = 14$ là:", ["$10$", "$100$", "$64$", "$196$"], 1),
            (r"Hình thang cân là hình thang có:", ["hai cạnh bên song song", "hai góc kề một đáy bằng nhau", "hai đường chéo vuông góc", "bốn cạnh bằng nhau"], 1),
            (r"Hình thoi có hai đường chéo độ dài $6\text{ cm}$ và $8\text{ cm}$. Diện tích hình thoi đó bằng:", [r"$48\text{ cm}^2$", r"$24\text{ cm}^2$", r"$14\text{ cm}^2$", r"$28\text{ cm}^2$"], 1),
            (r"Tứ giác có ba góc vuông là:", ["hình bình hành", "hình thoi", "hình chữ nhật", "hình thang cân"], 2),
            (r"Cho $\triangle ABC$ có $MN \parallel BC$ ($M \in AB, N \in AC$), $AM = 4, MB = 6, AN = 6$. Độ dài $NC$ là:", ["$4$", "$8$", "$9$", "$10$"], 2),
            (r"Trong một tam giác, đường trung bình có độ dài bằng:", ["cạnh thứ ba", "nửa cạnh thứ ba", "gấp đôi cạnh thứ ba", "tổng hai cạnh kia"], 1),
            (r"Cho $\triangle ABC$ có $AB = 8\text{ cm}, AC = 12\text{ cm}$, phân giác $AD$ ($D \in BC$). Tỉ số $\dfrac{DB}{DC}$ bằng:", [r"$\dfrac{3}{2}$", r"$\dfrac{2}{3}$", r"$\dfrac{2}{5}$", r"$\dfrac{3}{5}$"], 1),
            (r"Dữ liệu nào sau đây là số liệu rời rạc?", ["Cân nặng của trẻ sơ sinh", "Nhiệt độ không khí trong ngày", "Số học sinh vắng mặt mỗi ngày", "Chiều cao của cây xanh"], 2),
            (r"Biểu đồ nào thích hợp nhất để biểu diễn sự thay đổi doanh thu của cửa hàng qua các tháng trong năm?", ["Biểu đồ hình quạt tròn", "Biểu đồ đoạn thẳng", "Biểu đồ tranh", "Bảng kiểm đếm"], 1),
        ],
        "p2": [
            (
                r"Một mảnh đất hình chữ nhật có chiều dài $(2x + 4)\text{ m}$, chiều rộng $(x + 2)\text{ m}$ ($x > 0$). Người ta đào ao hình vuông cạnh $x\text{ m}$, phần còn lại trồng cây.", "",
                [
                    (r"Diện tích mảnh đất hình chữ nhật là $2x^2 + 8x + 8\text{ (m}^2)$.", True),
                    (r"Diện tích cái ao hình vuông là $4x\text{ (m}^2)$.", False),
                    (r"Diện tích phần đất trồng cây là $x^2 + 8x + 8\text{ (m}^2)$.", True),
                    (r"Khi $x = 4$, diện tích phần đất trồng cây là $56\text{ m}^2$.", True),
                ],
                r"a) Đúng ($(2x+4)(x+2)=2x^2+8x+8$). b) Sai ($S_{\text{ao}}=x^2$). c) Đúng ($2x^2+8x+8-x^2=x^2+8x+8$). d) Đúng ($16+32+8=56$).",
            ),
            (
                r"Cho hình chữ nhật $ABCD$ có $AB = 8\text{ cm}, BC = 6\text{ cm}$, hai đường chéo cắt nhau tại $O$ và $AC = 10\text{ cm}$.", r"\hinhHCN{8 cm}{6 cm}",
                [
                    (r"Độ dài đoạn thẳng $BD = 10\text{ cm}$.", True),
                    (r"Độ dài đoạn thẳng $OA = 5\text{ cm}$.", True),
                    (r"Hai đường chéo $AC$ và $BD$ vuông góc với nhau.", False),
                    (r"Diện tích $\triangle ABC$ bằng $24\text{ cm}^2$.", True),
                ],
                r"a) Đúng ($BD=AC=10$). b) Đúng ($OA=AC/2=5$). c) Sai ($AB \ne BC$). d) Đúng ($\frac{1}{2}\cdot 8 \cdot 6 = 24$).",
            ),
        ],
        "p3": [
            (r"Giá trị của $x$ thỏa mãn $(x + 5)^2 - x(x - 2) = 49$ là:", "", "2", r"$x^2+10x+25-x^2+2x=49 \Rightarrow 12x=24 \Rightarrow x=2$."),
            (r"Để đo chiều rộng $BC$ của một khúc sông, người ta lấy điểm $A$ và đặt $MN \parallel BC$ với $AM = 10\text{ m}, MB = 15\text{ m}, MN = 12\text{ m}$ (hình bên). Độ dài $BC$ (mét) là:", r"\hinhThalesTamGiac{10 m}{15 m}{12 m}", "30", r"$AB = 10+15 = 25\text{ m}$. Hệ quả Thalès: $\frac{MN}{BC} = \frac{AM}{AB} \Rightarrow BC = \frac{12 \cdot 25}{10} = 30\text{ m}$."),
            (r"Cho hình thang cân $ABCD$ ($AB \parallel CD$) có $\widehat{D} = 72^\circ$. Số đo góc $\widehat{B}$ (đơn vị: độ) bằng:", "", "108", r"$\widehat{C} = \widehat{D} = 72^\circ$; $AB \parallel CD \Rightarrow \widehat{B} = 180^\circ - 72^\circ = 108^\circ$."),
            (r"Doanh thu 4 quý của một cửa hàng lần lượt là $120; 150; 180; 150$ triệu đồng. Doanh thu trung bình mỗi quý (triệu đồng) là:", "", "150", r"$(120+150+180+150):4 = 600:4 = 150$ triệu đồng."),
        ],
        "p4": {
            "q19": (
                r"Phân tích đa thức sau thành nhân tử: $x^2 - 4y^2 + 2x + 4y$.",
                r"Tìm $x$, biết: $(2x - 1)^2 - (x + 3)^2 = 0$.",
                r"$(x - 2y)(x + 2y) + 2(x + 2y) = (x + 2y)(x - 2y + 2)$. (0,375đ)",
                r"$(x - 4)(3x + 2) = 0 \Rightarrow x = 4$ hoặc $x = -\dfrac{2}{3}$. (0,375đ)",
            ),
            "q20": (
                r"Doanh thu của một cửa hàng sách trong 4 quý năm 2026 lần lượt là: Quý I: $80$ triệu; Quý II: $100$ triệu; Quý III: $120$ triệu; Quý IV: $100$ triệu. Tính tổng doanh thu cả năm và cho biết doanh thu Quý III tăng bao nhiêu phần trăm so với Quý II.",
                r"Tổng doanh thu cả năm: $80 + 100 + 120 + 100 = 400$ triệu đồng (0,25đ). Quý III tăng so với Quý II là: $\dfrac{120 - 100}{100}\cdot 100\% = 20\%$ (0,25đ).",
            ),
            "q21": (
                r"Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Kẻ $HD \perp AB$ ($D \in AB$) và $HE \perp AC$ ($E \in AC$).",
                r"Chứng minh tứ giác $ADHE$ là hình chữ nhật và suy ra $AH = DE$.",
                r"Lấy điểm $K$ sao cho $E$ là trung điểm của đoạn thẳng $AK$. Chứng minh tứ giác $DHKE$ là hình bình hành và $DE \parallel HK$.",
                r"Tứ giác $ADHE$ có $\widehat{DAE}=\widehat{ADH}=\widehat{AEH}=90^\circ \Rightarrow ADHE$ là HCN (0,40đ). Suy ra $AH = DE$ (hai đường chéo HCN bằng nhau) (0,25đ).",
                r"Do $ADHE$ là HCN nên $DH \parallel AE$ và $DH = AE$. Vì $E$ là trung điểm $AK$ nên $A, E, K$ thẳng hàng và $EK = AE \Rightarrow DH \parallel EK$ và $DH = EK$ (0,35đ). Tứ giác $DHKE$ (đúng thứ tự đỉnh $D, H, K, E$) có cặp cạnh đối $DH, EK$ song song và bằng nhau nên là hình bình hành $\Rightarrow DE \parallel HK$ (0,25đ).",
            ),
            "q22": (
                r"Tìm giá trị lớn nhất của biểu thức $Q = -x^2 + 8x - 4y^2 - 4y + 10$.",
                r"Ta có $Q = -(x^2 - 8x + 16) - (4y^2 + 4y + 1) + 27 = -(x - 4)^2 - (2y + 1)^2 + 27 \le 27$ với mọi $x, y$ (0,25đ). Dấu ``$=$'' xảy ra $\Leftrightarrow x = 4$ và $y = -\dfrac{1}{2}$. Vậy $\max Q = 27$ khi $x = 4, y = -\dfrac{1}{2}$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 03 ====================
    {
        "num": 3,
        "p1": [
            (r"Hệ số của đơn thức $-\dfrac{3}{4}x^3y^2$ là:", [r"$\dfrac{3}{4}$", r"$-\dfrac{3}{4}$", "$5$", "$3$"], 1),
            (r"Kết quả của phép nhân $3x(x^2 - 2x + 1)$ là:", [r"$3x^3 - 6x^2 + 3x$", r"$3x^3 - 2x + 1$", r"$3x^3 - 6x + 3$", r"$x^3 - 6x^2 + 3x$"], 0),
            (r"Biểu thức $a^3 - b^3$ bằng:", [r"$(a - b)(a^2 - ab + b^2)$", r"$(a - b)(a^2 + ab + b^2)$", r"$(a + b)(a^2 - ab + b^2)$", r"$(a - b)^3$"], 1),
            (r"Phân tích đa thức $x^2 - 7x + 10$ thành nhân tử được:", [r"$(x - 2)(x - 5)$", r"$(x + 2)(x + 5)$", r"$(x - 1)(x - 10)$", r"$(x + 2)(x - 5)$"], 0),
            (r"Hình bình hành có một góc vuông là:", ["hình thang cân", "hình thoi", "hình chữ nhật", "hình vuông"], 2),
            (r"Tứ giác có bốn cạnh bằng nhau là:", ["hình chữ nhật", "hình bình hành", "hình thoi", "hình thang cân"], 2),
            (r"Hình vuông có cạnh $6\text{ cm}$ thì chu vi bằng:", [r"$12\text{ cm}$", r"$24\text{ cm}$", r"$36\text{ cm}$", r"$18\text{ cm}$"], 1),
            (r"Nếu $\triangle ABC$ có $M \in AB, N \in AC$ thỏa mãn $\dfrac{AM}{MB} = \dfrac{AN}{NC}$ thì theo định lí Thalès đảo:", [r"$MN \perp BC$", r"$MN = BC$", r"$MN \parallel BC$", r"$MN = \frac{1}{2}BC$"], 2),
            (r"Cho $\triangle ABC$ có $D, E$ lần lượt là trung điểm $AB, AC$ và $BC = 18\text{ cm}$. Độ dài $DE$ là:", [r"$6\text{ cm}$", r"$9\text{ cm}$", r"$12\text{ cm}$", r"$36\text{ cm}$"], 1),
            (r"Cho $\triangle ABC$ có $AB = 5\text{ cm}, AC = 10\text{ cm}$, phân giác $AD$ ($D \in BC$) có $BD = 3\text{ cm}$. Độ dài $DC$ bằng:", [r"$1{,}5\text{ cm}$", r"$5\text{ cm}$", r"$6\text{ cm}$", r"$9\text{ cm}$"], 2),
            (r"Dữ liệu nào sau đây là số liệu liên tục?", ["Số học sinh nam trong lớp", "Số quyển sách trên giá", "Chiều cao (cm) của học sinh lớp 8", "Số bàn học trong phòng"], 2),
            (r"Để so sánh số học sinh nam và số học sinh nữ của 4 khối lớp, nên dùng biểu đồ:", ["Biểu đồ cột kép", "Biểu đồ hình quạt tròn", "Biểu đồ đoạn thẳng", "Biểu đồ tranh"], 0),
        ],
        "p2": [
            (
                r"Cho biểu thức $M = (x + 2)^3 - (x - 2)^3 - 12x^2$.", "",
                [
                    (r"$(x + 2)^3 = x^3 + 6x^2 + 12x + 8$.", True),
                    (r"$(x - 2)^3 = x^3 - 6x^2 + 12x - 8$.", True),
                    (r"Sau khi rút gọn, $M = 16$ (không phụ thuộc vào biến $x$).", True),
                    (r"Tại $x = 2026$, giá trị của $M$ bằng $2042$.", False),
                ],
                r"a) Đúng. b) Đúng. c) Đúng ($M = 12x^2 + 16 - 12x^2 = 16$). d) Sai ($M = 16$ với mọi $x$).",
            ),
            (
                r"Cho $\triangle ABC$ có $AB = 6\text{ cm}, AC = 8\text{ cm}, BC = 10\text{ cm}$. Gọi $M, N, P$ lần lượt là trung điểm của $AB, AC, BC$.", "",
                [
                    (r"$MN$ là đường trung bình của $\triangle ABC$ nên $MN = 5\text{ cm}$.", True),
                    (r"$NP \parallel AB$ và $NP = 3\text{ cm}$.", True),
                    (r"Tứ giác $BMNP$ là hình bình hành.", True),
                    (r"Chu vi $\triangle MNP$ bằng $24\text{ cm}$.", False),
                ],
                r"a) Đúng ($MN=BC/2=5$). b) Đúng ($NP=AB/2=3$). c) Đúng ($MN\parallel BP, MN=BP=5$). d) Sai (Chu vi $\triangle MNP = 5+4+3 = 12\text{ cm}$).",
            ),
        ],
        "p3": [
            (r"Giá trị của biểu thức $B = x^3 - 6x^2 + 12x - 8$ tại $x = 12$ là:", "", "1000", r"$B = (x - 2)^3 = (12 - 2)^3 = 10^3 = 1000$."),
            (r"Để đo chiều rộng $BC$ của một hồ nước, người ta chọn điểm $A$ và lấy trung điểm $M$ của $AB$, trung điểm $N$ của $AC$, đo được $MN = 42\text{ m}$ (hình bên). Chiều rộng $BC$ (mét) là:", r"\hinhThalesTamGiac{}{}{42 m}", "84", r"$MN$ là đường trung bình $\triangle ABC \Rightarrow BC = 2MN = 2\cdot 42 = 84\text{ m}$."),
            (r"Cho $\triangle ABC$ có $AB = 8\text{ cm}, AC = 12\text{ cm}$, phân giác $AD$ ($D \in BC$) có $DB = 6\text{ cm}$ (hình bên). Độ dài $BC$ (cm) là:", r"\hinhPhanGiac{8 cm}{12 cm}{6 cm}", "15", r"$\frac{6}{DC} = \frac{8}{12} \Rightarrow DC = 9\text{ cm} \Rightarrow BC = 6 + 9 = 15\text{ cm}$."),
            (r"Thư viện có $500$ cuốn sách gồm $40\%$ sách Toán, $30\%$ sách Văn, còn lại là sách Khoa học. Số sách Khoa học là:", "", "150", r"Tỉ lệ sách KH: $100\%-40\%-30\%=30\% \Rightarrow 500 \cdot 30\% = 150$ cuốn."),
        ],
        "p4": {
            "q19": (
                r"Rút gọn biểu thức $A = (2x - 1)^2 - 4x(x - 3)$.",
                r"Tìm $x$, biết: $x^2 - 6x + 8 = 0$.",
                r"$A = 4x^2 - 4x + 1 - 4x^2 + 12x = 8x + 1$. (0,375đ)",
                r"$(x - 2)(x - 4) = 0 \Rightarrow x = 2$ hoặc $x = 4$. (0,375đ)",
            ),
            "q20": (
                r"Một thư viện có $800$ cuốn sách được biểu diễn trên biểu đồ hình quạt tròn gồm: Sách giáo khoa $45\%$, Sách tham khảo $35\%$, Truyện thiếu nhi $15\%$, Báo chí $10\%$. Hãy phát hiện điểm chưa hợp lí trong số liệu trên và giả sử Báo chí thực tế chiếm $5\%$, hãy tính số cuốn Sách tham khảo.",
                r"Điểm chưa hợp lí: tổng các tỉ lệ phần trăm bằng $45\% + 35\% + 15\% + 10\% = 105\% \ne 100\%$ (0,25đ). Khi Báo chí chiếm $5\%$ (tổng đủ $100\%$), số Sách tham khảo là $800 \cdot 35\% = 280$ cuốn (0,25đ).",
            ),
            "q21": (
                r"Cho hình bình hành $ABCD$ có $AB = 2AD$. Gọi $M, N$ lần lượt là trung điểm của các cạnh $AB$ và $CD$.",
                r"Chứng minh tứ giác $AMND$ là hình thoi.",
                r"Chứng minh $AN \parallel MC$ và $AN \perp DM$. Gọi $I$ là giao điểm của $AN$ và $DM$, $K$ là giao điểm của $BN$ và $CM$. Chứng minh tứ giác $MINK$ là hình chữ nhật.",
                r"Ta có $AM = \frac{1}{2}AB = \frac{1}{2}CD = DN$ và $AM \parallel DN \Rightarrow AMND$ là hình bình hành (0,35đ). Lại có $AM = \frac{1}{2}AB = AD \Rightarrow AMND$ là hình thoi (0,30đ).",
                r"$AM = NC$ và $AM \parallel NC \Rightarrow AMCN$ là hình bình hành $\Rightarrow AN \parallel MC$ (tức $IN \parallel MK$). Tương tự $MBND$ là hình bình hành $\Rightarrow DM \parallel BN$ (tức $IM \parallel NK$) $\Rightarrow MINK$ là hình bình hành (0,35đ). Vì $AMND$ là hình thoi nên $AN \perp DM \Rightarrow \widehat{MIN} = 90^\circ \Rightarrow MINK$ là hình chữ nhật (0,25đ).",
            ),
            "q22": (
                r"Cho $a + b + c = 0$. Chứng minh rằng $a^3 + b^3 + c^3 = 3abc$. Áp dụng, tính giá trị của $M = \dfrac{(x - y)^3 + (y - z)^3 + (z - x)^3}{3(x - y)(y - z)(z - x)}$ với $x, y, z$ đôi một khác nhau.",
                r"Từ $a + b + c = 0 \Rightarrow a + b = -c \Rightarrow (a + b)^3 = -c^3 \Rightarrow a^3 + b^3 + 3ab(a+b) = -c^3 \Rightarrow a^3 + b^3 + c^3 = -3ab(-c) = 3abc$ (0,25đ). Đặt $a=x-y, b=y-z, c=z-x \Rightarrow a+b+c = 0$ và $a,b,c \ne 0 \Rightarrow M = \dfrac{3abc}{3abc} = 1$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 04 ====================
    {
        "num": 4,
        "p1": [
            (r"Kết quả thu gọn đa thức $3x^2y - 5xy^2 + 2x^2y + 5xy^2$ là:", [r"$5x^2y$", r"$5x^2y + 10xy^2$", r"$x^2y$", r"$5x^4y^2$"], 0),
            (r"Kết quả của phép chia $(8x^3y^2 - 4x^2y^3) : (4x^2y^2)$ là:", [r"$2x - y$", r"$2x - 4y$", r"$2xy - y$", r"$4x - y$"], 0),
            (r"Biểu thức $9x^2 - 12x + 4$ viết dưới dạng bình phương của một hiệu là:", [r"$(3x - 4)^2$", r"$(9x - 2)^2$", r"$(3x - 2)^2$", r"$(3x + 2)^2$"], 2),
            (r"Phân tích đa thức $5x^2 - 20$ thành nhân tử ta được:", [r"$5(x - 4)^2$", r"$5(x - 2)(x + 2)$", r"$(5x - 2)(x + 2)$", r"$5(x^2 - 15)$"], 1),
            (r"Hình chữ nhật có hai cạnh kề bằng nhau là:", ["hình thang cân", "hình bình hành", "hình vuông", "hình thoi thường"], 2),
            (r"Tứ giác $ABCD$ có $\widehat{A} = \widehat{B} = 95^\circ, \widehat{C} = 85^\circ$. Số đo góc $\widehat{D}$ là:", [r"$75^\circ$", r"$85^\circ$", r"$95^\circ$", r"$105^\circ$"], 1),
            (r"Hình bình hành $ABCD$ có $\widehat{A} = 70^\circ$. Số đo góc $\widehat{B}$ bằng:", [r"$70^\circ$", r"$110^\circ$", r"$140^\circ$", r"$20^\circ$"], 1),
            (r"Cho $\triangle ABC$ có $DE \parallel BC$ ($D \in AB, E \in AC$), $AD = 3, DB = 6, AE = 4$. Độ dài $EC$ bằng:", ["$2$", "$6$", "$8$", "$12$"], 2),
            (r"Cho $\triangle ABC$ có $M, N$ là trung điểm $AB, AC$. Nếu $MN = 5{,}5\text{ cm}$ thì $BC$ bằng:", [r"$10\text{ cm}$", r"$11\text{ cm}$", r"$2{,}75\text{ cm}$", r"$15\text{ cm}$"], 1),
            (r"Cho $\triangle ABC$ có phân giác $AD$ ($D \in BC$). Biết $AB = 9, AC = 12, BC = 14$. Độ dài $DB$ là:", ["$4$", "$6$", "$8$", "$9$"], 1),
            (r"Phương pháp thu thập dữ liệu nào sau đây là thu thập gián tiếp?", ["Đo chiều cao từng bạn trong lớp", "Phỏng vấn trực tiếp học sinh", "Tra cứu số liệu dân số trên trang web Tổng cục Thống kê", "Gieo xúc xắc 50 lần và ghi kết quả"], 2),
            (r"Trên biểu đồ cột, chiều cao của mỗi cột biểu diễn:", ["tên đối tượng thống kê", "giá trị (tần số / số lượng) của dữ liệu", "tỉ lệ góc ở tâm", "thứ tự thời gian"], 1),
        ],
        "p2": [
            (
                r"Cho bảng thống kê lượng mưa (mm) tại một trạm đo ở Hà Tĩnh trong 4 tháng mùa thu: Tháng 8: $200$; Tháng 9: $350$; Tháng 10: $450$; Tháng 11: $200$.", "",
                [
                    (r"Tháng có lượng mưa lớn nhất là Tháng 10 ($450\text{ mm}$).", True),
                    (r"Tổng lượng mưa cả 4 tháng là $1200\text{ mm}$.", True),
                    (r"Lượng mưa trung bình mỗi tháng trong 4 tháng là $320\text{ mm}$.", False),
                    (r"Lượng mưa Tháng 10 chiếm $37{,}5\%$ tổng lượng mưa 4 tháng.", True),
                ],
                r"a) Đúng. b) Đúng ($200+350+450+200=1200$). c) Sai ($1200:4=300\text{ mm}$). d) Đúng ($450/1200=37{,}5\%$).",
            ),
            (
                r"Cho hình thang cân $ABCD$ ($AB \parallel CD$, $AB < CD$) có $AB = 6\text{ cm}$, $CD = 12\text{ cm}$, $\widehat{D} = 60^\circ$.", "",
                [
                    (r"Số đo góc $\widehat{C} = 60^\circ$.", True),
                    (r"Số đo góc $\widehat{A} = 120^\circ$.", True),
                    (r"Hai đường chéo $AC$ và $BD$ bằng nhau.", True),
                    (r"Hai cạnh bên $AD$ và $BC$ song song với nhau.", False),
                ],
                r"a) Đúng. b) Đúng ($180^\circ-60^\circ=120^\circ$). c) Đúng. d) Sai (vì $AB < CD$ nên $AD$ cắt $BC$).",
            ),
        ],
        "p3": [
            (r"Số nghiệm của phương trình $x^3 - 9x = 0$ là:", "", "3", r"$x(x-3)(x+3)=0 \Rightarrow x \in \{0; 3; -3\}$ (3 nghiệm)."),
            (r"Để đo chiều cao cây xanh $DE$, bạn Nam cắm cọc $BC = 1{,}6\text{ m}$ thẳng đứng sao cho $A, C, E$ thẳng hàng, đo được $AB = 2{,}5\text{ m}, AD = 10\text{ m}$ (hình bên). Chiều cao cây $DE$ (mét) là:", r"\hinhThalesBong{1,6 m}{2,5 m}{10 m}", "6,4", r"$\frac{BC}{DE}=\frac{AB}{AD} \Rightarrow DE = \frac{1{,}6 \cdot 10}{2{,}5} = 6{,}4\text{ m}$."),
            (r"Cho $\triangle ABC$ có $AB = 10\text{ cm}, AC = 15\text{ cm}$, phân giác $AD$ ($D \in BC$) có $DB = 4\text{ cm}$ (hình bên). Độ dài $DC$ (cm) là:", r"\hinhPhanGiac{10 cm}{15 cm}{4 cm}", "6", r"$\frac{4}{DC}=\frac{10}{15} \Rightarrow DC = 6\text{ cm}$."),
            (r"Một trường có $600$ học sinh, trong đó $180$ học sinh đi xe đạp đến trường. Tỉ lệ phần trăm học sinh đi xe đạp là (chỉ ghi số):", "", "30", r"$\frac{180}{600}\cdot 100\% = 30\%$."),
        ],
        "p4": {
            "q19": (
                r"Rút gọn biểu thức $B = (x - 3)(x^2 + 3x + 9) - x^3 + 5x$.",
                r"Phân tích đa thức thành nhân tử: $x^2 - 10x + 25 - 9y^2$.",
                r"$B = (x^3 - 27) - x^3 + 5x = 5x - 27$. (0,375đ)",
                r"$(x - 5)^2 - (3y)^2 = (x - 5 - 3y)(x - 5 + 3y)$. (0,375đ)",
            ),
            "q20": (
                r"Kết quả khảo sát môn thể thao yêu thích của $120$ học sinh khối 8: Bóng đá $54$ HS, Cầu lông $30$ HS, Bóng chuyền $24$ HS, Cờ vua $12$ HS. Tính tỉ lệ phần trăm học sinh chọn Bóng đá và số học sinh chọn Cầu lông nhiều hơn Cờ vua bao nhiêu phần trăm so với số học sinh chọn Cờ vua?",
                r"Tỉ lệ Bóng đá: $\dfrac{54}{120}\cdot 100\% = 45\%$ (0,25đ). Cầu lông nhiều hơn Cờ vua: $\dfrac{30 - 12}{12}\cdot 100\% = 150\%$ (0,25đ).",
            ),
            "q21": (
                r"Cho $\triangle ABC$ nhọn ($AB < AC$), các đường cao $BD$ và $CE$ cắt nhau tại $H$. Gọi $M$ là trung điểm của $BC$, lấy điểm $K$ đối xứng với $H$ qua $M$.",
                r"Chứng minh tứ giác $BHCK$ là hình bình hành và $BK \perp AB$, $CK \perp AC$.",
                r"Gọi $I$ là trung điểm của đoạn thẳng $AK$. Chứng minh $MI \parallel AH$ và $MI = \dfrac{1}{2}AH$.",
                r"$M$ là trung điểm $BC$ và $HK \Rightarrow BHCK$ là hình bình hành (0,35đ). Suy ra $BK \parallel CH$, mà $CH \perp AB$ ($CE$ là đường cao) $\Rightarrow BK \perp AB$. Tương tự $CK \parallel BH \perp AC \Rightarrow CK \perp AC$ (0,30đ).",
                r"Xét $\triangle AHK$ có $M$ là trung điểm của $HK$ (gt) và $I$ là trung điểm của $AK$ (gt) (0,25đ) $\Rightarrow MI$ là đường trung bình của $\triangle AHK \Rightarrow MI \parallel AH$ và $MI = \dfrac{1}{2}AH$ (0,35đ).",
            ),
            "q22": (
                r"Tìm giá trị nhỏ nhất của biểu thức $P = x^2 + 2y^2 - 2xy - 4y + 10$.",
                r"Ta có $P = (x^2 - 2xy + y^2) + (y^2 - 4y + 4) + 6 = (x - y)^2 + (y - 2)^2 + 6 \ge 6$ với mọi $x, y$ (0,25đ). Dấu ``$=$'' xảy ra $\Leftrightarrow x - y = 0$ và $y - 2 = 0 \Leftrightarrow x = y = 2$. Vậy $\min P = 6$ khi $x = y = 2$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 05 ====================
    {
        "num": 5,
        "p1": [
            (r"Bậc của đơn thức $-7x^3y^4z$ là:", ["$7$", "$8$", "$12$", "$4$"], 1),
            (r"Kết quả của phép tính $(x - 2)(x + 5)$ là:", [r"$x^2 + 3x - 10$", r"$x^2 - 3x - 10$", r"$x^2 + 7x - 10$", r"$x^2 + 3x + 10$"], 0),
            (r"Khai triển $(x + 2y)^2$ ta được:", [r"$x^2 + 2xy + 4y^2$", r"$x^2 + 4xy + 4y^2$", r"$x^2 + 4xy + 2y^2$", r"$x^2 + 4y^2$"], 1),
            (r"Phân tích đa thức $3x^2 - 6xy$ thành nhân tử ta được:", [r"$3x(x - 2y)$", r"$3x(x - 6y)$", r"$3(x^2 - 2xy)$", r"$x(3x - 6y)$"], 0),
            (r"Hình bình hành có hai đường chéo vuông góc với nhau là:", ["hình chữ nhật", "hình thang cân", "hình thoi", "hình thang vuông"], 2),
            (r"Hình thoi có một góc vuông là:", ["hình bình hành", "hình chữ nhật", "hình vuông", "hình thang cân"], 2),
            (r"Tứ giác $ABCD$ có $\widehat{A} = 60^\circ, \widehat{B} = 120^\circ, \widehat{C} = 90^\circ$. Số đo góc $\widehat{D}$ bằng:", [r"$80^\circ$", r"$90^\circ$", r"$100^\circ$", r"$70^\circ$"], 1),
            (r"Cho $\triangle ABC$ có $MN \parallel BC$ ($M \in AB, N \in AC$), $AM = 5, AB = 15, AN = 4$. Độ dài $AC$ là:", ["$8$", "$10$", "$12$", "$16$"], 2),
            (r"Cho $\triangle ABC$ có $MN$ là đường trung bình ($M \in AB, N \in AC$). Khẳng định nào SAI?", [r"$MN \parallel BC$", r"$MN = \dfrac{1}{2}BC$", r"$AM = MB$", r"$MN = BC$"], 3),
            (r"Cho $\triangle ABC$ có phân giác $AD$ ($D \in BC$), biết $AB = 6, AC = 8, BD = 3$. Độ dài $DC$ là:", ["$2$", "$4$", "$5$", "$6$"], 1),
            (r"Trong các dữ liệu sau, dữ liệu nào là số liệu rời rạc?", ["Thời gian chạy 100 m của học sinh", "Chiều dài sân trường", "Số huy chương vàng của các đoàn thể thao", "Nhiệt độ cơ thể"], 2),
            (r"Muốn so sánh tỉ phần của từng khoản chi tiêu trong tổng ngân sách gia đình, ta nên chọn:", ["Biểu đồ hình quạt tròn", "Biểu đồ đoạn thẳng", "Biểu đồ cột kép", "Bảng tần số"], 0),
        ],
        "p2": [
            (
                r"Cho biểu thức $A = (x + 1)(x^2 - x + 1) - x(x^2 - 2) + 3$.", "",
                [
                    (r"$(x + 1)(x^2 - x + 1) = x^3 + 1$.", True),
                    (r"Sau khi rút gọn, $A = 2x + 4$.", True),
                    (r"Tại $x = -2$, giá trị của $A$ bằng $8$.", False),
                    (r"Giá trị của $x$ để $A = 10$ là $x = 3$.", True),
                ],
                r"a) Đúng. b) Đúng ($x^3+1-x^3+2x+3 = 2x+4$). c) Sai ($A(-2)=0$). d) Đúng ($2x+4=10 \Rightarrow x=3$).",
            ),
            (
                r"Cho $\triangle ABC$ có $DE \parallel BC$ ($D \in AB, E \in AC$), biết $AD = 4\text{ cm}, DB = 6\text{ cm}, AE = 6\text{ cm}, DE = 5\text{ cm}$.", "",
                [
                    (r"Tỉ số $\dfrac{AD}{AB} = \dfrac{2}{5}$.", True),
                    (r"Độ dài đoạn thẳng $EC = 9\text{ cm}$.", True),
                    (r"Độ dài đoạn thẳng $BC = 12{,}5\text{ cm}$.", True),
                    (r"$DE$ là đường trung bình của $\triangle ABC$.", False),
                ],
                r"a) Đúng ($4/10=2/5$). b) Đúng ($\frac{4}{6}=\frac{6}{EC}\Rightarrow EC=9$). c) Đúng ($BC=5\cdot 5/2=12{,}5$). d) Sai ($AD \ne DB$).",
            ),
        ],
        "p3": [
            (r"Tính nhanh giá trị của biểu thức $C = 54^2 + 46^2 + 92 \cdot 54$.", "", "10000", r"$C = 54^2 + 2\cdot 54 \cdot 46 + 46^2 = (54 + 46)^2 = 100^2 = 10000$."),
            (r"Mặt cắt mái nhà hình $\triangle ABC$ có thanh giằng $MN \parallel BC$ ($M \in AB, N \in AC$). Biết $AM = 1{,}5\text{ m}, MB = 3\text{ m}, MN = 2{,}4\text{ m}$ (hình bên). Độ dài $BC$ (mét) là:", r"\hinhThalesTamGiac{1,5 m}{3 m}{2,4 m}", "7,2", r"$AB = 4{,}5\text{ m} \Rightarrow BC = 2{,}4 \cdot \frac{4{,}5}{1{,}5} = 7{,}2\text{ m}$."),
            (r"Cho hình bình hành $ABCD$ có $\widehat{A} = 3\widehat{B}$. Số đo góc $\widehat{A}$ (đơn vị: độ) là:", "", "135", r"$\widehat{A} + \widehat{B} = 180^\circ \Rightarrow 4\widehat{B} = 180^\circ \Rightarrow \widehat{B} = 45^\circ \Rightarrow \widehat{A} = 135^\circ$."),
            (r"Sản lượng lúa của một xã ở Hà Tĩnh năm 2025 là $400$ tấn, năm 2026 đạt $460$ tấn. Sản lượng năm 2026 tăng bao nhiêu phần trăm so với năm 2025 (chỉ ghi số)?", "", "15", r"$\frac{460-400}{400}\cdot 100\% = 15\%$."),
        ],
        "p4": {
            "q19": (
                r"Phân tích đa thức thành nhân tử: $x^3 - 4x^2 + 4x$.",
                r"Tìm $x$, biết: $(x + 4)^2 - x(x + 2) = 34$.",
                r"$x(x^2 - 4x + 4) = x(x - 2)^2$. (0,375đ)",
                r"$x^2 + 8x + 16 - x^2 - 2x = 34 \Rightarrow 6x = 18 \Rightarrow x = 3$. (0,375đ)",
            ),
            "q20": (
                r"Sản lượng lúa (tấn) của một hợp tác xã qua 4 năm: Năm 2023: $320$; Năm 2024: $350$; Năm 2025: $380$; Năm 2026: $430$. Tính sản lượng trung bình mỗi năm và cho biết nên dùng biểu đồ nào để biểu diễn xu thế tăng trưởng sản lượng lúa qua các năm.",
                r"Sản lượng trung bình mỗi năm: $(320 + 350 + 380 + 430):4 = 1480:4 = 370$ tấn (0,25đ). Để biểu diễn xu thế thay đổi theo thời gian, biểu đồ thích hợp nhất là **biểu đồ đoạn thẳng** (hoặc biểu đồ cột) (0,25đ).",
            ),
            "q21": (
                r"Cho hình chữ nhật $ABCD$ có $O$ là giao điểm của hai đường chéo. Lấy điểm $E$ đối xứng với $D$ qua $C$.",
                r"Chứng minh tứ giác $ABEC$ là hình bình hành.",
                r"Gọi $F$ là trung điểm của đoạn thẳng $AE$. Chứng minh $CF \parallel AD$, $CF = \dfrac{1}{2}AD$ và $OF \parallel CE$, $OF = \dfrac{1}{2}AB$.",
                r"Do $ABCD$ là HCN nên $AB \parallel CD$ và $AB = CD$. Vì $E$ đối xứng $D$ qua $C$ nên $D, C, E$ thẳng hàng và $CE = CD$ (0,30đ). Suy ra $AB \parallel CE$ và $AB = CE \Rightarrow ABEC$ là hình bình hành (0,35đ).",
                r"Xét $\triangle ADE$ có $C$ là trung điểm $DE$ và $F$ là trung điểm $AE \Rightarrow CF$ là đường trung bình $\triangle ADE \Rightarrow CF \parallel AD$ và $CF = \frac{1}{2}AD$ (0,30đ). Xét $\triangle ACE$ có $O$ là trung điểm $AC$ và $F$ là trung điểm $AE \Rightarrow OF$ là đường trung bình $\triangle ACE \Rightarrow OF \parallel CE$ và $OF = \frac{1}{2}CE = \frac{1}{2}AB$ (0,30đ).",
            ),
            "q22": (
                r"Chứng minh rằng $n^3 - n$ chia hết cho $6$ với mọi số nguyên $n$. Áp dụng, chứng minh rằng $a^3 + b^3 + c^3 - (a + b + c)$ chia hết cho $6$ với mọi số nguyên $a, b, c$.",
                r"Ta có $n^3 - n = n(n^2 - 1) = (n - 1)n(n + 1)$ là tích của $3$ số nguyên liên tiếp nên chia hết cho cả $2$ và $3$; mà $\text{ƯCLN}(2, 3) = 1 \Rightarrow (n^3 - n) \ \vdots \ 6$ (0,25đ). Áp dụng: $a^3 + b^3 + c^3 - (a + b + c) = (a^3 - a) + (b^3 - b) + (c^3 - c)$, mỗi hạng tử đều chia hết cho $6$ nên tổng chia hết cho $6$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 06 ====================
    {
        "num": 6,
        "p1": [
            (r"Tích của hai đơn thức $-2x^2y$ và $3xy^3$ là:", [r"$-6x^3y^4$", r"$6x^3y^4$", r"$-6x^2y^3$", r"$x^3y^4$"], 0),
            (r"Bậc của đa thức $B = 2x^4 - 5x^2y^3 + 3xy - 2x^4$ là:", ["$4$", "$5$", "$2$", "$3$"], 1),
            (r"Khai triển $(x - 3)(x^2 + 3x + 9)$ ta được:", [r"$x^3 + 27$", r"$x^3 - 27$", r"$x^3 - 9$", r"$(x - 3)^3$"], 1),
            (r"Phân tích đa thức $x^2 - 9y^2$ thành nhân tử được:", [r"$(x - 9y)(x + 9y)$", r"$(x - 3y)^2$", r"$(x - 3y)(x + 3y)$", r"$(x + 3y)^2$"], 2),
            (r"Tứ giác có các cạnh đối song song là:", ["hình thang cân", "hình bình hành", "hình chữ nhật", "hình thoi"], 1),
            (r"Hình chữ nhật $ABCD$ có $AC = 14\text{ cm}$, $O$ là giao điểm hai đường chéo. Độ dài $OD$ là:", [r"$14\text{ cm}$", r"$28\text{ cm}$", r"$7\text{ cm}$", r"$3{,}5\text{ cm}$"], 2),
            (r"Hình thang cân $ABCD$ ($AB \parallel CD$) có $\widehat{A} = 115^\circ$. Số đo góc $\widehat{C}$ bằng:", [r"$115^\circ$", r"$65^\circ$", r"$75^\circ$", r"$55^\circ$"], 1),
            (r"Cho $\triangle ABC$ có $MN \parallel BC$ ($M \in AB, N \in AC$). Biết $AM = 6, MB = 3, AC = 12$. Độ dài $AN$ là:", ["$4$", "$6$", "$8$", "$9$"], 2),
            (r"Cho $\triangle ABC$ có $AB = 6\text{ cm}, AC = 8\text{ cm}, BC = 10\text{ cm}$, $D, E$ là trung điểm $AB, AC$. Chu vi $\triangle ADE$ là:", [r"$12\text{ cm}$", r"$24\text{ cm}$", r"$16\text{ cm}$", r"$10\text{ cm}$"], 0),
            (r"Cho $\triangle ABC$ có $AD$ là phân giác ($D \in BC$), $AB = 12, AC = 16, DC = 8$. Độ dài $DB$ là:", ["$4$", "$6$", "$8$", "$10$"], 1),
            (r"Dữ liệu nào sau đây KHÔNG phải là số liệu?", ["Điểm kiểm tra cuối kì môn Toán", "Tên các tỉnh thành của Việt Nam", "Số giờ tự học trong tuần", "Tuổi của các giáo viên"], 1),
            (r"Để theo dõi sự thay đổi nhiệt độ trung bình các tháng trong năm, biểu đồ hợp lí nhất là:", ["Biểu đồ hình quạt tròn", "Biểu đồ đoạn thẳng", "Biểu đồ tranh", "Biểu đồ cột kép"], 1),
        ],
        "p2": [
            (
                r"Cho biểu thức $K = (x - 2)^2 - (x + 1)(x - 1) + 4x$.", "",
                [
                    (r"$(x - 2)^2 = x^2 - 4x + 4$.", True),
                    (r"$(x + 1)(x - 1) = x^2 - 1$.", True),
                    (r"Sau khi rút gọn, $K = 3$.", False),
                    (r"Giá trị của biểu thức $K$ không phụ thuộc vào biến $x$.", True),
                ],
                r"a) Đúng. b) Đúng. c) Sai ($K = x^2-4x+4 - x^2 + 1 + 4x = 5$). d) Đúng ($K = 5$).",
            ),
            (
                r"Cho hình thoi $ABCD$ có $O$ là giao điểm hai đường chéo, cạnh $AB = 5\text{ cm}$, $\widehat{BAD} = 60^\circ$.", "",
                [
                    (r"$AC \perp BD$ tại $O$.", True),
                    (r"Chu vi hình thoi $ABCD$ bằng $20\text{ cm}$.", True),
                    (r"$\triangle ABD$ là tam giác đều nên $BD = 5\text{ cm}$.", True),
                    (r"Độ dài đường chéo $AC = 5\text{ cm}$.", False),
                ],
                r"a) Đúng. b) Đúng ($4\cdot 5=20$). c) Đúng ($AB=AD=5, \widehat{A}=60^\circ$). d) Sai (nếu $AC=BD=5$ thì là hình vuông, trái với $\widehat{A}=60^\circ$).",
            ),
        ],
        "p3": [
            (r"Giá trị của $x$ thỏa mãn $(x - 3)(x^2 + 3x + 9) - x(x^2 - 4) = 13$ là:", "", "10", r"$x^3 - 27 - x^3 + 4x = 13 \Rightarrow 4x = 40 \Rightarrow x = 10$."),
            (r"Để đo chiều cao tháp truyền hình $DE$, người ta cắm cọc $BC = 2\text{ m}$, đo bóng cọc $AB = 1{,}5\text{ m}$ và bóng tháp $AD = 24\text{ m}$ (hình bên). Chiều cao tháp $DE$ (mét) là:", r"\hinhThalesBong{2 m}{1,5 m}{24 m}", "32", r"$DE = \frac{2 \cdot 24}{1{,}5} = 32\text{ m}$."),
            (r"Cho $\triangle ABC$ có $AB = 9\text{ cm}, AC = 12\text{ cm}$, phân giác $AD$ ($D \in BC$) có $DB = 4{,}5\text{ cm}$ (hình bên). Độ dài $DC$ (cm) là:", r"\hinhPhanGiac{9 cm}{12 cm}{4,5 cm}", "6", r"$\frac{4{,}5}{DC} = \frac{9}{12} \Rightarrow DC = 6\text{ cm}$."),
            (r"Tổng chi tiêu tháng 12 của một gia đình là $15$ triệu đồng, trong đó tiền ăn chiếm $40\%$. Số tiền ăn (triệu đồng) là:", "", "6", r"$15 \cdot 40\% = 6$ triệu đồng."),
        ],
        "p4": {
            "q19": (
                r"Phân tích đa thức thành nhân tử: $x^2 - 2xy + y^2 - 16$.",
                r"Tìm $x$, biết: $x(x - 7) - 2(7 - x) = 0$.",
                r"$(x - y)^2 - 4^2 = (x - y - 4)(x - y + 4)$. (0,375đ)",
                r"$x(x - 7) + 2(x - 7) = 0 \Rightarrow (x - 7)(x + 2) = 0 \Rightarrow x = 7$ hoặc $x = -2$. (0,375đ)",
            ),
            "q20": (
                r"Chi tiêu hàng tháng ($20$ triệu đồng) của một gia đình gồm: Ăn uống $45\%$, Học tập $25\%$, Sinh hoạt khác $20\%$, Tiết kiệm $10\%$. Tính số tiền chi cho Học tập và số tiền Tiết kiệm mỗi tháng của gia đình đó.",
                r"Tiền Học tập: $20 \cdot 25\% = 5$ triệu đồng (0,25đ). Tiền Tiết kiệm: $20 \cdot 10\% = 2$ triệu đồng (0,25đ).",
            ),
            "q21": (
                r"Cho $\triangle ABC$ cân tại $A$, đường trung tuyến $AM$. Gọi $I$ là trung điểm của cạnh $AC$, lấy điểm $K$ đối xứng với $M$ qua $I$.",
                r"Chứng minh tứ giác $AMCK$ là hình chữ nhật.",
                r"Gọi $N$ là trung điểm của cạnh $AB$. Chứng minh $MN \parallel AC$ và tứ giác $ANMI$ là hình thoi.",
                r"$I$ là trung điểm $AC$ và $MK \Rightarrow AMCK$ là hình bình hành (0,35đ). Vì $\triangle ABC$ cân tại $A$ có trung tuyến $AM$ nên $AM \perp BC \Rightarrow \widehat{AMC} = 90^\circ \Rightarrow AMCK$ là hình chữ nhật (0,30đ).",
                r"$M, N$ là trung điểm $BC, AB \Rightarrow MN$ là đường trung bình $\triangle ABC \Rightarrow MN \parallel AC$ (tức $MN \parallel AI$). Tương tự $MI \parallel AB$ (tức $MI \parallel AN$) $\Rightarrow ANMI$ là hình bình hành (0,35đ). Lại có $AN = \frac{1}{2}AB = \frac{1}{2}AC = AI \Rightarrow ANMI$ là hình thoi (0,25đ).",
            ),
            "q22": (
                r"Tìm giá trị lớn nhất của biểu thức $Q = \dfrac{20}{x^2 - 6x + 13}$.",
                r"Ta có $x^2 - 6x + 13 = (x - 3)^2 + 4 \ge 4 > 0$ với mọi $x \in \mathbb{R}$ (0,25đ). Suy ra $Q = \dfrac{20}{(x - 3)^2 + 4} \le \dfrac{20}{4} = 5$. Dấu ``$=$'' xảy ra $\Leftrightarrow x = 3$. Vậy $\max Q = 5$ khi $x = 3$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 07 ====================
    {
        "num": 7,
        "p1": [
            (r"Kết quả của phép trừ $(3x^2 - 2x + 5) - (x^2 - 2x + 1)$ là:", [r"$2x^2 + 4$", r"$2x^2 - 4x + 4$", r"$4x^2 + 6$", r"$2x^2 + 6$"], 0),
            (r"Thương của phép chia $(12x^3y^3 - 6x^2y^2) : (6x^2y^2)$ là:", [r"$2xy - 1$", r"$2xy$", r"$2xy - 6$", r"$6xy - 1$"], 0),
            (r"Khai triển $(3x + 1)^2$ ta được:", [r"$9x^2 + 1$", r"$9x^2 + 3x + 1$", r"$9x^2 + 6x + 1$", r"$3x^2 + 6x + 1$"], 2),
            (r"Phân tích đa thức $x^2 - 8x + 15$ thành nhân tử ta được:", [r"$(x - 3)(x - 5)$", r"$(x + 3)(x + 5)$", r"$(x - 1)(x - 15)$", r"$(x + 3)(x - 5)$"], 0),
            (r"Tứ giác có hai đường chéo bằng nhau và cắt nhau tại trung điểm của mỗi đường là:", ["hình thoi", "hình thang cân", "hình chữ nhật", "hình bình hành"], 2),
            (r"Hình vuông có hai đường chéo tạo với các cạnh góc bằng:", [r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$90^\circ$"], 1),
            (r"Cho hình bình hành $ABCD$ có $AB = 9\text{ cm}, BC = 6\text{ cm}$. Chu vi hình bình hành $ABCD$ là:", [r"$15\text{ cm}$", r"$30\text{ cm}$", r"$54\text{ cm}$", r"$24\text{ cm}$"], 1),
            (r"Cho $\triangle ABC$ có $DE \parallel BC$ ($D \in AB, E \in AC$), $AD = 2, DB = 3, DE = 4$. Độ dài $BC$ bằng:", ["$6$", "$8$", "$10$", "$12$"], 2),
            (r"Cho $\triangle ABC$, $M$ là trung điểm $AB$, đường thẳng qua $M$ song song $BC$ cắt $AC$ tại $N$. Khi đó:", [r"$AN = NC$", r"$AN = 2NC$", r"$MN = BC$", r"$AM = NC$"], 0),
            (r"Cho $\triangle ABC$ có phân giác $AD$ ($D \in BC$), biết $\dfrac{DB}{DC} = \dfrac{3}{4}$ và $AB = 9\text{ cm}$. Độ dài $AC$ là:", [r"$6{,}75\text{ cm}$", r"$12\text{ cm}$", r"$15\text{ cm}$", r"$16\text{ cm}$"], 1),
            (r"Trong cuộc khảo sát về môn học yêu thích của học sinh trường THCS, cách chọn mẫu nào sau đây đảm bảo tính đại diện nhất?", ["Chỉ hỏi học sinh lớp 8A", "Chỉ hỏi các bạn trong đội tuyển Toán", "Chọn ngẫu nhiên mỗi lớp 5 học sinh ở cả 4 khối", "Chỉ hỏi các bạn ngồi bàn đầu"], 2),
            (r"Trên biểu đồ hình quạt tròn, hình quạt biểu diễn tỉ lệ $25\%$ có góc ở tâm bằng:", [r"$45^\circ$", r"$60^\circ$", r"$90^\circ$", r"$120^\circ$"], 2),
        ],
        "p2": [
            (
                r"Cho bảng thống kê điểm kiểm tra Toán của $40$ học sinh lớp 8A: Điểm $5$: $4$ HS; Điểm $6$: $6$ HS; Điểm $7$: $10$ HS; Điểm $8$: $12$ HS; Điểm $9$: $6$ HS; Điểm $10$: $2$ HS.", "",
                [
                    (r"Số học sinh đạt điểm $8$ nhiều nhất ($12$ học sinh).", True),
                    (r"Số học sinh đạt điểm từ $8$ trở lên là $20$ học sinh.", True),
                    (r"Tỉ lệ học sinh đạt điểm từ $8$ trở lên là $40\%$.", False),
                    (r"Tổng số học sinh được thống kê đúng bằng $40$.", True),
                ],
                r"a) Đúng. b) Đúng ($12+6+2=20$). c) Sai ($20/40=50\%$). d) Đúng ($4+6+10+12+6+2=40$).",
            ),
            (
                r"Cho $\triangle ABC$ vuông tại $A$ có $AB = 6\text{ cm}, AC = 8\text{ cm}, BC = 10\text{ cm}$. Gọi $M$ là trung điểm $BC$, $D$ là trung điểm $AB$, $E$ là trung điểm $AC$.", "",
                [
                    (r"Độ dài trung tuyến $AM = 5\text{ cm}$.", True),
                    (r"Độ dài đường trung bình $DE = 5\text{ cm}$.", True),
                    (r"Tứ giác $ADME$ là hình chữ nhật.", True),
                    (r"Tứ giác $ADME$ là hình vuông.", False),
                ],
                r"a) Đúng ($AM=BC/2=5$). b) Đúng ($DE=BC/2=5$). c) Đúng. d) Sai ($AD=3 \ne 4=AE$).",
            ),
        ],
        "p3": [
            (r"Tính giá trị của biểu thức $D = x^2 + 4xy + 4y^2$ biết $x + 2y = 15$.", "", "225", r"$D = (x + 2y)^2 = 15^2 = 225$."),
            (r"Để đo khoảng cách $BC$ giữa hai bờ ao, người ta lấy điểm $A$ và đặt $MN \parallel BC$ với $AM = 12\text{ m}, MB = 18\text{ m}, MN = 16\text{ m}$ (hình bên). Độ dài $BC$ (mét) là:", r"\hinhThalesTamGiac{12 m}{18 m}{16 m}", "40", r"$AB = 30\text{ m} \Rightarrow BC = 16 \cdot \frac{30}{12} = 40\text{ m}$."),
            (r"Cho tứ giác $ABCD$ có $\widehat{A} : \widehat{B} : \widehat{C} : \widehat{D} = 1 : 2 : 3 : 4$. Số đo góc lớn nhất $\widehat{D}$ (độ) là:", "", "144", r"Tổng 10 phần $= 360^\circ \Rightarrow 1$ phần $= 36^\circ \Rightarrow \widehat{D} = 4 \cdot 36^\circ = 144^\circ$."),
            (r"Biểu đồ cột cho biết số sách bán ra tuần 1 là $80$ cuốn, tuần 2 là $100$ cuốn. Tuần 2 bán nhiều hơn tuần 1 bao nhiêu phần trăm (chỉ ghi số)?", "", "25", r"$\frac{100-80}{80}\cdot 100\% = 25\%$."),
        ],
        "p4": {
            "q19": (
                r"Rút gọn biểu thức $A = (x + 5)(x - 5) - (x - 3)^2$.",
                r"Phân tích đa thức thành nhân tử: $2x^2 - 2y^2 + 6x - 6y$.",
                r"$A = (x^2 - 25) - (x^2 - 6x + 9) = 6x - 34$. (0,375đ)",
                r"$2(x-y)(x+y) + 6(x-y) = 2(x - y)(x + y + 3)$. (0,375đ)",
            ),
            "q20": (
                r"Bảng điểm kiểm tra Toán của lớp 8B ($40$ HS): điểm Dưới 5: $2$ HS; từ 5 đến dưới 7: $10$ HS; từ 7 đến dưới 8: $12$ HS; từ 8 đến 10: $16$ HS. Tính tỉ lệ phần trăm học sinh đạt từ điểm 8 trở lên và tỉ lệ học sinh đạt từ điểm 5 trở lên.",
                r"Tỉ lệ từ 8 đến 10: $\dfrac{16}{40}\cdot 100\% = 40\%$ (0,25đ). Số HS từ điểm 5 trở lên: $40 - 2 = 38$ HS $\Rightarrow \dfrac{38}{40}\cdot 100\% = 95\%$ (0,25đ).",
            ),
            "q21": (
                r"Cho $\triangle ABC$ có $AB = 6\text{ cm}, AC = 9\text{ cm}, BC = 10\text{ cm}$, đường phân giác trong $AD$ ($D \in BC$).",
                r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
                r"Qua $D$ kẻ $DE \parallel AB$ ($E \in AC$) và $DF \parallel AC$ ($F \in AB$). Chứng minh tứ giác $AEDF$ là hình thoi và tính độ dài cạnh $AE$.",
                r"Vì $AD$ là phân giác của $\triangle ABC$ nên $\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{6}{9} = \dfrac{2}{3}$ (0,25đ). Suy ra $\dfrac{DB}{2} = \dfrac{DC}{3} = \dfrac{DB+DC}{5} = \dfrac{10}{5} = 2 \Rightarrow DB = 4\text{ cm},\; DC = 6\text{ cm}$ (0,35đ).",
                r"Tứ giác $AEDF$ có $DE \parallel AF$ và $DF \parallel AE$ nên là hình bình hành; có đường chéo $AD$ là phân giác $\widehat{EAF}$ nên $AEDF$ là hình thoi (0,35đ). Vì $DE \parallel AB$, theo hệ quả định lí Thalès trong $\triangle ABC$: $\dfrac{DE}{AB} = \dfrac{DC}{BC} = \dfrac{6}{10} \Rightarrow DE = \dfrac{6\cdot 6}{10} = 3{,}6\text{ cm} \Rightarrow AE = DE = 3{,}6\text{ cm}$ (0,30đ).",
            ),
            "q22": (
                r"Tìm các số thực $x, y$ thỏa mãn đẳng thức $x^2 + 5y^2 - 4xy + 2y + 1 = 0$.",
                r"Ta có $(x^2 - 4xy + 4y^2) + (y^2 + 2y + 1) = 0 \Leftrightarrow (x - 2y)^2 + (y + 1)^2 = 0$ (0,25đ). Vì $(x - 2y)^2 \ge 0$ và $(y + 1)^2 \ge 0$ nên dấu ``$=$'' xảy ra $\Leftrightarrow y + 1 = 0$ và $x - 2y = 0 \Leftrightarrow y = -1,\; x = -2$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 08 ====================
    {
        "num": 8,
        "p1": [
            (r"Đơn thức nào sau đây đồng dạng với đơn thức $4x^2y^3$?", [r"$4x^3y^2$", r"$-7x^2y^3$", r"$4x^2y$", r"$2x^2y^3z$"], 1),
            (r"Giá trị của đa thức $P = 2x^2 - 3xy + y^2$ tại $x = 2, y = -1$ là:", ["$15$", "$3$", "$13$", "$9$"], 0),
            (r"Hằng đẳng thức $(a + b)^3$ bằng:", [r"$a^3 + 3a^2b + 3ab^2 + b^3$", r"$a^3 + a^2b + ab^2 + b^3$", r"$a^3 - 3a^2b + 3ab^2 - b^3$", r"$a^3 + b^3$"], 0),
            (r"Phân tích đa thức $x^2 + 6x + 9 - y^2$ thành nhân tử được:", [r"$(x + 3 - y)(x + 3 + y)$", r"$(x - 3 - y)(x - 3 + y)$", r"$(x + 9 - y)(x + 9 + y)$", r"$(x + 3 - y)^2$"], 0),
            (r"Trong hình chữ nhật, hai đường chéo có tính chất:", ["bằng nhau và cắt nhau tại trung điểm mỗi đường", "vuông góc với nhau", "là phân giác các góc", "song song với nhau"], 0),
            (r"Hình bình hành $ABCD$ có $AB = 7\text{ cm}$. Độ dài cạnh $CD$ bằng:", [r"$3{,}5\text{ cm}$", r"$7\text{ cm}$", r"$14\text{ cm}$", r"$10\text{ cm}$"], 1),
            (r"Cho hình thang cân $ABCD$ ($AB \parallel CD$) có $BD = 11\text{ cm}$. Độ dài $AC$ bằng:", [r"$5{,}5\text{ cm}$", r"$11\text{ cm}$", r"$22\text{ cm}$", r"$10\text{ cm}$"], 1),
            (r"Cho $\triangle ABC$ có $MN \parallel BC$ ($M \in AB, N \in AC$), $AM = 3, MB = 5, AN = 6$. Độ dài $NC$ bằng:", ["$8$", "$10$", "$12$", "$15$"], 1),
            (r"Độ dài đường trung bình ứng với cạnh dài $16\text{ cm}$ của một tam giác bằng:", [r"$4\text{ cm}$", r"$8\text{ cm}$", r"$16\text{ cm}$", r"$32\text{ cm}$"], 1),
            (r"Cho $\triangle ABC$ có phân giác $AD$ ($D \in BC$), biết $AB = 15, AC = 20, DB = 6$. Độ dài $DC$ là:", ["$4{,}5$", "$8$", "$9$", "$10$"], 1),
            (r"Dữ liệu nào sau đây là dữ liệu định tính?", ["Màu sắc yêu thích của học sinh", "Điểm trung bình môn Toán", "Số thành viên trong gia đình", "Chiều dài bước chân"], 0),
            (r"Một biểu đồ quạt tròn biểu diễn $4$ loại quả, trong đó Cam $30\%$, Táo $25\%$, Xoài $20\%$, còn lại là Nho. Tỉ lệ phần trăm của Nho là:", [r"$15\%$", r"$20\%$", r"$25\%$", r"$35\%$"], 2),
        ],
        "p2": [
            (
                r"Cho biểu thức $H = (2x + 3)^2 - (2x - 1)(2x + 1)$.", "",
                [
                    (r"$(2x + 3)^2 = 4x^2 + 12x + 9$.", True),
                    (r"$(2x - 1)(2x + 1) = 4x^2 - 1$.", True),
                    (r"Sau khi rút gọn, $H = 12x + 8$.", False),
                    (r"Giá trị của $x$ để $H = 34$ là $x = 2$.", True),
                ],
                r"a) Đúng. b) Đúng. c) Sai ($H = 12x + 9 - (-1) = 12x + 10$). d) Đúng ($12x+10=34 \Rightarrow x=2$).",
            ),
            (
                r"Cho $\triangle ABC$ có $AB = 12\text{ cm}, AC = 18\text{ cm}, BC = 20\text{ cm}$, tia phân giác trong $AD$ ($D \in BC$).", "",
                [
                    (r"Tỉ số $\dfrac{DB}{DC} = \dfrac{2}{3}$.", True),
                    (r"Độ dài $DB = 8\text{ cm}$.", True),
                    (r"Độ dài $DC = 12\text{ cm}$.", True),
                    (r"$D$ là trung điểm của đoạn thẳng $BC$.", False),
                ],
                r"a) Đúng ($12/18=2/3$). b) Đúng ($DB = 20\cdot 2/5 = 8$). c) Đúng ($DC=12$). d) Sai ($DB \ne DC$).",
            ),
        ],
        "p3": [
            (r"Giá trị của $x$ thỏa mãn $(x - 5)^2 - (x - 4)(x + 4) = 11$ là:", "", "3", r"$x^2-10x+25 - x^2+16 = 11 \Rightarrow 41-10x=11 \Rightarrow x=3$."),
            (r"Để đo chiều cao tòa nhà $DE$, người ta cắm cọc $BC = 2\text{ m}$, đo $AB = 3\text{ m}$ và $AD = 27\text{ m}$ (hình bên). Chiều cao tòa nhà $DE$ (mét) là:", r"\hinhThalesBong{2 m}{3 m}{27 m}", "18", r"$DE = \frac{2 \cdot 27}{3} = 18\text{ m}$."),
            (r"Cho hình thoi $ABCD$ có hai đường chéo $AC = 12\text{ cm}, BD = 16\text{ cm}$. Diện tích hình thoi $ABCD$ ($\text{cm}^2$) là:", "", "96", r"$S = \frac{1}{2}\cdot 12 \cdot 16 = 96\text{ cm}^2$."),
            (r"Số xe đạp bán ra trong 4 quý của một cửa hàng là $40; 55; 65; 80$ chiếc. Tổng số xe đạp bán ra cả năm là:", "", "240", r"$40 + 55 + 65 + 80 = 240$ chiếc."),
        ],
        "p4": {
            "q19": (
                r"Phân tích đa thức thành nhân tử: $x^2 - 9x + 14$.",
                r"Tìm $x$, biết: $x(x + 4) - 5(x + 4) = 0$.",
                r"$x^2 - 2x - 7x + 14 = (x - 2)(x - 7)$. (0,375đ)",
                r"$(x + 4)(x - 5) = 0 \Rightarrow x = -4$ hoặc $x = 5$. (0,375đ)",
            ),
            "q20": (
                r"Số xe đạp bán ra trong 4 quý của một đại lí: Quý I: $50$ chiếc; Quý II: $70$ chiếc; Quý III: $80$ chiếc; Quý IV: $100$ chiếc. Tính tỉ lệ phần trăm số xe bán ra trong Quý IV so với cả năm và trung bình mỗi quý bán được bao nhiêu chiếc?",
                r"Tổng cả năm: $50 + 70 + 80 + 100 = 300$ chiếc $\Rightarrow$ Trung bình mỗi quý: $300:4 = 75$ chiếc (0,25đ). Tỉ lệ Quý IV: $\dfrac{100}{300}\cdot 100\% \approx 33{,}3\%$ (hoặc $\dfrac{1}{3}$ cả năm) (0,25đ).",
            ),
            "q21": (
                r"Cho hình thang $ABCD$ ($AB \parallel CD$, $AB < CD$). Gọi $M, E, N$ lần lượt là trung điểm của các đoạn thẳng $AD, BD$ và $BC$.",
                r"Chứng minh $ME \parallel AB$, $EN \parallel CD$, từ đó suy ra ba điểm $M, E, N$ thẳng hàng và $MN = \dfrac{AB + CD}{2}$.",
                r"Gọi $F$ là trung điểm của đường chéo $AC$. Chứng minh $F$ nằm trên đoạn thẳng $MN$ và $EF = \dfrac{CD - AB}{2}$.",
                r"Trong $\triangle ABD$: $M, E$ là trung điểm $AD, BD \Rightarrow ME \parallel AB$ và $ME = \frac{1}{2}AB$. Trong $\triangle BCD$: $E, N$ là trung điểm $BD, BC \Rightarrow EN \parallel CD$ và $EN = \frac{1}{2}CD$ (0,35đ). Vì $AB \parallel CD$ nên qua $E$ có $ME \parallel AB$ và $EN \parallel AB \Rightarrow M, E, N$ thẳng hàng (tiên đề Euclid), và $MN = ME + EN = \dfrac{AB + CD}{2}$ (0,35đ).",
                r"Tương tự, trong $\triangle ABC$: $F, N$ là trung điểm $AC, BC \Rightarrow FN \parallel AB$ và $FN = \frac{1}{2}AB$. Qua $N$ có $NF \parallel AB$ và $NM \parallel AB \Rightarrow F \in MN$ (0,30đ). Khi đó $EF = EN - FN = \dfrac{CD}{2} - \dfrac{AB}{2} = \dfrac{CD - AB}{2}$ (0,25đ).",
            ),
            "q22": (
                r"Cho hai số $x, y$ thỏa mãn $x + y = 5$ và $xy = 4$. Không tìm giá trị cụ thể của $x, y$, hãy tính $A = x^3 + y^3$ và $B = x^4 + y^4$.",
                r"Ta có $x^2 + y^2 = (x + y)^2 - 2xy = 5^2 - 2\cdot 4 = 17$. Suy ra $A = (x + y)(x^2 - xy + y^2) = 5\cdot(17 - 4) = 65$ (0,25đ). Và $B = (x^2 + y^2)^2 - 2x^2y^2 = 17^2 - 2\cdot 4^2 = 289 - 32 = 257$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 09 ====================
    {
        "num": 9,
        "p1": [
            (r"Kết quả của phép tính $2x^2y \cdot (3x - y)$ là:", [r"$6x^3y - 2x^2y^2$", r"$6x^2y - 2x^2y^2$", r"$5x^3y - 2x^2y^2$", r"$6x^3y - y$"], 0),
            (r"Bậc của đa thức $Q = 7x^2y^2 - 4x^3y^3 + 9xy^4 - 1$ là:", ["$4$", "$5$", "$6$", "$7$"], 2),
            (r"Biểu thức $(x - 4)(x + 4)$ bằng:", [r"$x^2 - 8$", r"$x^2 + 16$", r"$x^2 - 16$", r"$x^2 - 8x + 16$"], 2),
            (r"Phân tích đa thức $x^3 + 27$ thành nhân tử ta được:", [r"$(x + 3)(x^2 - 3x + 9)$", r"$(x + 3)(x^2 + 3x + 9)$", r"$(x - 3)(x^2 + 3x + 9)$", r"$(x + 3)^3$"], 0),
            (r"Hình bình hành có hai cạnh kề bằng nhau là:", ["hình chữ nhật", "hình vuông", "hình thoi", "hình thang cân"], 2),
            (r"Tứ giác có bốn góc bằng nhau là:", ["hình thoi", "hình bình hành", "hình chữ nhật", "hình thang cân"], 2),
            (r"Cho tứ giác $ABCD$ có $\widehat{A} = 100^\circ, \widehat{B} = 85^\circ, \widehat{D} = 75^\circ$. Số đo góc $\widehat{C}$ là:", [r"$90^\circ$", r"$100^\circ$", r"$110^\circ$", r"$80^\circ$"], 1),
            (r"Cho $\triangle ABC$ có $MN \parallel BC$ ($M \in AB, N \in AC$), $AM = 4, AB = 12, BC = 18$. Độ dài $MN$ là:", ["$4$", "$6$", "$8$", "$9$"], 1),
            (r"Cho $\triangle ABC$ có $M, N$ lần lượt là trung điểm $AB, AC$. Nếu $BC = 15\text{ cm}$ thì $MN$ bằng:", [r"$7{,}5\text{ cm}$", r"$30\text{ cm}$", r"$5\text{ cm}$", r"$10\text{ cm}$"], 0),
            (r"Cho $\triangle ABC$ có phân giác $AD$ ($D \in BC$), biết $AB = 10, AC = 14, DB = 5$. Độ dài $DC$ là:", ["$5$", "$6$", "$7$", "$8$"], 2),
            (r"Số học sinh tham gia các câu lạc bộ của trường thuộc loại dữ liệu nào?", ["Dữ liệu định tính", "Số liệu rời rạc", "Số liệu liên tục", "Không là dữ liệu thống kê"], 1),
            (r"Trên biểu đồ cột kép, số cột ứng với mỗi đối tượng so sánh (ví dụ Nam và Nữ của một lớp) là:", ["$1$ cột", "$2$ cột ghép sát nhau", "$3$ cột", "$4$ cột"], 1),
        ],
        "p2": [
            (
                r"Một mảnh vườn hình vuông cạnh $x\text{ m}$ ($x > 4$). Người ta mở rộng một cạnh thêm $4\text{ m}$ và thu hẹp cạnh kề đi $4\text{ m}$ để thành mảnh vườn hình chữ nhật.", "",
                [
                    (r"Hai kích thước của mảnh vườn hình chữ nhật là $(x + 4)\text{ m}$ và $(x - 4)\text{ m}$.", True),
                    (r"Diện tích mảnh vườn hình chữ nhật là $x^2 - 16\text{ (m}^2)$.", True),
                    (r"Diện tích mảnh vườn mới lớn hơn mảnh vườn hình vuông ban đầu $16\text{ m}^2$.", False),
                    (r"Khi $x = 12$, diện tích mảnh vườn hình chữ nhật bằng $128\text{ m}^2$.", True),
                ],
                r"a) Đúng. b) Đúng. c) Sai (nhỏ hơn $16\text{ m}^2$ vì $x^2-16 < x^2$). d) Đúng ($144-16=128$).",
            ),
            (
                r"Cho hình vuông $ABCD$ có cạnh $6\text{ cm}$, giao điểm hai đường chéo là $O$.", "",
                [
                    (r"Chu vi hình vuông $ABCD$ bằng $24\text{ cm}$.", True),
                    (r"Diện tích hình vuông $ABCD$ bằng $36\text{ cm}^2$.", True),
                    (r"Đường chéo $AC$ là tia phân giác của $\widehat{BAD}$ nên $\widehat{BAC} = 45^\circ$.", True),
                    (r"Diện tích $\triangle OAB$ bằng $18\text{ cm}^2$.", False),
                ],
                r"a) Đúng. b) Đúng. c) Đúng. d) Sai ($S_{\triangle OAB} = \frac{1}{4}S_{ABCD} = 9\text{ cm}^2$).",
            ),
        ],
        "p3": [
            (r"Tính nhanh giá trị của biểu thức $E = 102^2 - 4 \cdot 102 + 4$.", "", "10000", r"$E = (102 - 2)^2 = 100^2 = 10000$."),
            (r"Một thang chữ A dạng $\triangle ABC$ cân tại $A$ có thanh ngang $MN \parallel BC$ ($M \in AB, N \in AC$) với $AM = 0{,}8\text{ m}, MB = 1{,}2\text{ m}, MN = 0{,}6\text{ m}$ (hình bên). Độ rộng chân thang $BC$ (mét) là:", r"\hinhThalesTamGiac{0,8 m}{1,2 m}{0,6 m}", "1,5", r"$AB = 2{,}0\text{ m} \Rightarrow BC = 0{,}6 \cdot \frac{2{,}0}{0{,}8} = 1{,}5\text{ m}$."),
            (r"Cho $\triangle ABC$ có $AB = 12\text{ cm}, AC = 16\text{ cm}$, phân giác $AD$ ($D \in BC$) có $DB = 6\text{ cm}$ (hình bên). Độ dài $BC$ (cm) là:", r"\hinhPhanGiac{12 cm}{16 cm}{6 cm}", "14", r"$\frac{6}{DC}=\frac{12}{16} \Rightarrow DC = 8\text{ cm} \Rightarrow BC = 6 + 8 = 14\text{ cm}$."),
            (r"Số học sinh tham gia 4 CLB của trường lần lượt là: Toán $45$, Văn $35$, Tiếng Anh $50$, Tin học $70$. Tỉ lệ phần trăm học sinh tham gia CLB Tin học là (chỉ ghi số):", "", "35", r"Tổng $= 200$ HS $\Rightarrow \frac{70}{200}\cdot 100\% = 35\%$."),
        ],
        "p4": {
            "q19": (
                r"Rút gọn biểu thức $A = (3x - 2)^2 - 9x(x - 1)$.",
                r"Phân tích đa thức thành nhân tử: $x^3 - 25x$.",
                r"$A = 9x^2 - 12x + 4 - 9x^2 + 9x = -3x + 4$. (0,375đ)",
                r"$x(x^2 - 25) = x(x - 5)(x + 5)$. (0,375đ)",
            ),
            "q20": (
                r"Số học sinh đăng kí các CLB của khối 8: Thể thao $60$ HS, Âm nhạc $30$ HS, Mỹ thuật $24$ HS, Tin học $36$ HS. Tính tổng số học sinh tham gia và tính số đo góc ở tâm biểu diễn CLB Thể thao trên biểu đồ hình quạt tròn.",
                r"Tổng số HS: $60 + 30 + 24 + 36 = 150$ HS (0,25đ). Góc ở tâm CLB Thể thao: $\dfrac{60}{150}\cdot 360^\circ = 144^\circ$ (0,25đ).",
            ),
            "q21": (
                r"Cho hình vuông $ABCD$. Trên cạnh $AB$ lấy điểm $E$ ($E \ne A, B$), trên tia đối của tia $CB$ lấy điểm $F$ sao cho $AE = CF$.",
                r"Chứng minh $\triangle ADE = \triangle CDF$, từ đó suy ra $\triangle DEF$ vuông cân tại $D$.",
                r"Gọi $I$ là trung điểm của đoạn thẳng $EF$, lấy điểm $K$ đối xứng với $D$ qua $I$. Chứng minh tứ giác $DEKF$ là hình vuông và ba điểm $A, I, C$ thẳng hàng.",
                r"Xét $\triangle ADE$ và $\triangle CDF$ có $AD = CD$, $\widehat{DAE} = \widehat{DCF} = 90^\circ$, $AE = CF \Rightarrow \triangle ADE = \triangle CDF$ (c.g.c) (0,35đ). Suy ra $DE = DF$ và $\widehat{ADE} = \widehat{CDF} \Rightarrow \widehat{EDF} = \widehat{EDC} + \widehat{CDF} = \widehat{EDC} + \widehat{ADE} = \widehat{ADC} = 90^\circ \Rightarrow \triangle DEF$ vuông cân tại $D$ (0,30đ).",
                r"$I$ là trung điểm $EF$ và $DK \Rightarrow DEKF$ là hình bình hành; có $DE = DF$ và $\widehat{EDF} = 90^\circ \Rightarrow DEKF$ là hình vuông (0,30đ). Xét $\triangle EBF$ vuông tại $B$ có trung tuyến $BI = \frac{1}{2}EF$; xét $\triangle EDF$ vuông tại $D$ có trung tuyến $DI = \frac{1}{2}EF \Rightarrow IB = ID \Rightarrow I$ thuộc đường trung trực của $BD$. Mà $ABCD$ là hình vuông nên đường trung trực của $BD$ chính là đường thẳng $AC \Rightarrow A, I, C$ thẳng hàng (0,30đ).",
            ),
            "q22": (
                r"Tìm giá trị nhỏ nhất của biểu thức $P = (x - 1)(x + 2)(x + 3)(x + 6) + 2026$.",
                r"Ghép cặp: $P = \big[(x - 1)(x + 6)\big]\big[(x + 2)(x + 3)\big] + 2026 = (x^2 + 5x - 6)(x^2 + 5x + 6) + 2026$ (0,25đ). Đặt $t = x^2 + 5x \Rightarrow P = (t - 6)(t + 6) + 2026 = t^2 + 1990 \ge 1990$. Dấu ``$=$'' xảy ra $\Leftrightarrow t = 0 \Leftrightarrow x^2 + 5x = 0 \Leftrightarrow x = 0$ hoặc $x = -5$. Vậy $\min P = 1990$ khi $x \in \{0; -5\}$ (0,25đ).",
            ),
        },
    },

    # ==================== ĐỀ 10 ====================
    {
        "num": 10,
        "p1": [
            (r"Kết quả của phép cộng $(2x^2 - 3xy + y^2) + (x^2 + 3xy - 2y^2)$ là:", [r"$3x^2 - y^2$", r"$3x^2 + y^2$", r"$3x^2 - 6xy - y^2$", r"$x^2 - y^2$"], 0),
            (r"Kết quả của phép chia $(18x^4y^3) : (-6x^2y)$ là:", [r"$-3x^2y^2$", r"$3x^2y^2$", r"$-3x^2y^3$", r"$-12x^2y^2$"], 0),
            (r"Biểu thức $x^2 - 10x + 25$ bằng:", [r"$(x + 5)^2$", r"$(x - 5)^2$", r"$(x - 25)^2$", r"$(x - 5)(x + 5)$"], 1),
            (r"Phân tích đa thức $4x^2 - 1$ thành nhân tử được:", [r"$(4x - 1)(4x + 1)$", r"$(2x - 1)^2$", r"$(2x - 1)(2x + 1)$", r"$(2x + 1)^2$"], 2),
            (r"Tứ giác có hai cặp cạnh đối bằng nhau là:", ["hình thang cân", "hình bình hành", "hình chữ nhật", "hình thoi"], 1),
            (r"Hình thang cân có một góc vuông là:", ["hình bình hành", "hình thoi", "hình chữ nhật", "hình vuông"], 2),
            (r"Hình chữ nhật có hai đường chéo vuông góc với nhau là:", ["hình bình hành", "hình thang cân", "hình vuông", "hình thoi thường"], 2),
            (r"Cho $\triangle ABC$ có $DE \parallel BC$ ($D \in AB, E \in AC$), $AD = 5, DB = 10, AC = 18$. Độ dài $AE$ là:", ["$4$", "$6$", "$9$", "$12$"], 1),
            (r"Cho $\triangle ABC$ có $M, N, P$ là trung điểm ba cạnh. Nếu chu vi $\triangle ABC$ là $36\text{ cm}$ thì chu vi $\triangle MNP$ là:", [r"$9\text{ cm}$", r"$12\text{ cm}$", r"$18\text{ cm}$", r"$72\text{ cm}$"], 2),
            (r"Cho $\triangle ABC$ có phân giác $AD$ ($D \in BC$), biết $AB = 8, AC = 10, BC = 9$. Độ dài $DB$ là:", ["$3$", "$4$", "$5$", "$6$"], 1),
            (r"Biểu đồ nào thích hợp nhất khi cần so sánh tỉ lệ phần trăm các phương tiện học sinh dùng để đi học?", ["Biểu đồ hình quạt tròn", "Biểu đồ đoạn thẳng", "Biểu đồ tranh", "Bảng kiểm đếm"], 0),
            (r"Trong các dữ liệu sau, dữ liệu nào là số liệu liên tục?", ["Số bàn học trong lớp", "Số học sinh đạt giải HSG", "Cân nặng (kg) của học sinh lớp 8", "Số buổi nghỉ học"], 2),
        ],
        "p2": [
            (
                r"Cho biểu thức $S = (x - 1)^3 + 3x(x - 1) + 1$.", "",
                [
                    (r"$(x - 1)^3 = x^3 - 3x^2 + 3x - 1$.", True),
                    (r"Sau khi rút gọn, $S = x^3$.", True),
                    (r"Tại $x = -2$, giá trị của $S$ bằng $8$.", False),
                    (r"Giá trị của $x$ để $S = 27$ là $x = 3$.", True),
                ],
                r"a) Đúng. b) Đúng ($x^3-3x^2+3x-1+3x^2-3x+1 = x^3$). c) Sai ($S(-2)=-8$). d) Đúng ($x^3=27 \Rightarrow x=3$).",
            ),
            (
                r"Cho $\triangle ABC$ có $AB = 9\text{ cm}, AC = 12\text{ cm}$, trên cạnh $AB$ lấy $M$ sao cho $AM = 3\text{ cm}$, trên cạnh $AC$ lấy $N$ sao cho $AN = 4\text{ cm}$.", "",
                [
                    (r"Tỉ số $\dfrac{AM}{AB} = \dfrac{1}{3}$ và $\dfrac{AN}{AC} = \dfrac{1}{3}$.", True),
                    (r"$MN \parallel BC$ (theo định lí Thalès đảo).", True),
                    (r"Nếu $BC = 15\text{ cm}$ thì $MN = 5\text{ cm}$.", True),
                    (r"$MN$ là đường trung bình của $\triangle ABC$.", False),
                ],
                r"a) Đúng. b) Đúng. c) Đúng ($MN = 15/3 = 5$). d) Sai ($M, N$ không phải trung điểm).",
            ),
        ],
        "p3": [
            (r"Tính nhanh giá trị của biểu thức $F = 83^2 - 17^2$.", "", "6600", r"$(83-17)(83+17) = 66 \cdot 100 = 6600$."),
            (r"Để đo chiều rộng $BC$ của một đoạn kênh, người ta đặt $MN \parallel BC$ với $AM = 8\text{ m}, MB = 12\text{ m}, MN = 10\text{ m}$ (hình bên). Độ dài $BC$ (mét) là:", r"\hinhThalesTamGiac{8 m}{12 m}{10 m}", "25", r"$AB = 20\text{ m} \Rightarrow BC = 10 \cdot \frac{20}{8} = 25\text{ m}$."),
            (r"Cho $\triangle ABC$ có $AB = 14\text{ cm}, AC = 21\text{ cm}$, phân giác $AD$ ($D \in BC$) có $DB = 6\text{ cm}$ (hình bên). Độ dài $DC$ (cm) là:", r"\hinhPhanGiac{14 cm}{21 cm}{6 cm}", "9", r"$\frac{6}{DC}=\frac{14}{21}=\frac{2}{3} \Rightarrow DC = 9\text{ cm}$."),
            (r"Khảo sát $250$ học sinh đi học: $60\%$ đi xe đạp, $24\%$ đi bộ, còn lại đi xe buýt/bố mẹ chở. Số học sinh đi bộ là:", "", "60", r"$250 \cdot 24\% = 60$ học sinh."),
        ],
        "p4": {
            "q19": (
                r"Phân tích đa thức thành nhân tử: $x^2 - 4x + 4 - 25y^2$.",
                r"Tìm $x$, biết: $(x + 2)^2 - (x - 3)(x + 3) = 25$.",
                r"$(x - 2)^2 - (5y)^2 = (x - 2 - 5y)(x - 2 + 5y)$. (0,375đ)",
                r"$x^2 + 4x + 4 - x^2 + 9 = 25 \Rightarrow 4x = 12 \Rightarrow x = 3$. (0,375đ)",
            ),
            "q20": (
                r"Khảo sát phương tiện đến trường của $300$ học sinh khối 8: Xe đạp $150$ HS, Xe đạp điện $75$ HS, Đi bộ $45$ HS, Bố mẹ chở $30$ HS. Tính tỉ lệ phần trăm của từng phương tiện và cho biết phương tiện nào được sử dụng nhiều nhất.",
                r"Xe đạp: $50\%$; Xe đạp điện: $25\%$; Đi bộ: $15\%$; Bố mẹ chở: $10\%$ (0,35đ). Phương tiện được sử dụng nhiều nhất là **Xe đạp** ($50\%$) (0,15đ).",
            ),
            "q21": (
                r"Cho $\triangle ABC$ có đường trung tuyến $AM$. Kẻ tia phân giác của $\widehat{AMB}$ cắt cạnh $AB$ tại $D$, tia phân giác của $\widehat{AMC}$ cắt cạnh $AC$ tại $E$.",
                r"Chứng minh $\dfrac{AD}{DB} = \dfrac{AE}{EC}$, từ đó suy ra $DE \parallel BC$.",
                r"Gọi $I$ là giao điểm của $AM$ và $DE$. Chứng minh $I$ là trung điểm của đoạn thẳng $DE$.",
                r"Trong $\triangle ABM$, $MD$ là phân giác $\widehat{AMB} \Rightarrow \dfrac{AD}{DB} = \dfrac{AM}{BM}$. Trong $\triangle ACM$, $ME$ là phân giác $\widehat{AMC} \Rightarrow \dfrac{AE}{EC} = \dfrac{AM}{CM}$ (0,40đ). Mà $BM = CM$ ($AM$ là trung tuyến) $\Rightarrow \dfrac{AD}{DB} = \dfrac{AE}{EC} \Rightarrow DE \parallel BC$ (định lí Thalès đảo) (0,30đ).",
                r"Vì $DE \parallel BC$ nên $DI \parallel BM$ và $IE \parallel CM$. Áp dụng hệ quả định lí Thalès trong $\triangle ABM$ và $\triangle ACM$: $\dfrac{DI}{BM} = \dfrac{AI}{AM}$ và $\dfrac{IE}{CM} = \dfrac{AI}{AM}$ (0,35đ). Suy ra $\dfrac{DI}{BM} = \dfrac{IE}{CM}$, mà $BM = CM \Rightarrow DI = IE \Rightarrow I$ là trung điểm $DE$ (0,20đ).",
            ),
            "q22": (
                r"Cho $a, b, c$ là độ dài ba cạnh của một tam giác thỏa mãn $a^2 + b^2 + c^2 = ab + bc + ca$. Chứng minh rằng tam giác đó là tam giác đều.",
                r"Nhân hai vế với $2$: $2a^2 + 2b^2 + 2c^2 - 2ab - 2bc - 2ca = 0 \Leftrightarrow (a - b)^2 + (b - c)^2 + (c - a)^2 = 0$ (0,25đ). Vì $(a-b)^2 \ge 0,\; (b-c)^2 \ge 0,\; (c-a)^2 \ge 0$ nên dấu ``$=$'' xảy ra $\Leftrightarrow a - b = b - c = c - a = 0 \Leftrightarrow a = b = c$. Vậy tam giác đó là tam giác đều (0,25đ).",
            ),
        },
    },
]
