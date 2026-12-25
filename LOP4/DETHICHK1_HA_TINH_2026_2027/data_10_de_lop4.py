# -*- coding: utf-8 -*-
"""
Dữ liệu trọn bộ 10 Đề ôn tập Cuối Học kì I Toán lớp 4 (2026–2027)
Theo đúng cấu trúc 12 câu Sở GD&ĐT Hà Tĩnh (23/12/2026) — Chương trình GDPT 2018 (KNTT).
Mỗi đề gồm:
  - Phần I (4,0đ): Câu 1 (Đ/S), Câu 2 (MCQ), Câu 3 (MCQ), Câu 4 (Đổi đơn vị),
                   Câu 5 (Tính nhẩm), Câu 6 (Sắp xếp 4 số), Câu 7 (Vẽ hình lưới ô vuông TikZ), Câu 8 (MCQ)
  - Phần II (6,0đ): Câu 9 (Đặt tính 4 phép), Câu 10 (Tính thuận tiện 2 ý),
                    Câu 11 (Hình học 2 ý + hình TikZ), Câu 12 (Hình ghép thực tế & ngân sách + hình TikZ)
"""

# ==============================================================================
# HÌNH VẼ TIKZ CÂU 7 (LƯỚI Ô VUÔNG — ĐỀ BÀI & ĐÁP ÁN)
# ==============================================================================
def make_grid_q7_tikz(w, h, given_segs, add_segs=None, scale=0.52):
    """Tạo mã TikZ cho lưới ô vuông w x h với đoạn đã cho (đen đậm) và đoạn đáp án (đỏ đậm nét đứt/liền)."""
    lines = [
        f"\\begin{{tikzpicture}}[scale={scale}]",
        f"  \\draw[step=1, gray!55, line width=0.45pt] (0,0) grid ({w},{h});",
        f"  \\draw[gray!75, line width=0.6pt] (0,0) rectangle ({w},{h});",
    ]
    pts = set()
    for (x1, y1), (x2, y2) in given_segs:
        lines.append(f"  \\draw[black, line width=1.45pt, line cap=round] ({x1},{y1}) -- ({x2},{y2});")
        pts.add((x1, y1))
        pts.add((x2, y2))
    if add_segs:
        for (x1, y1), (x2, y2) in add_segs:
            lines.append(f"  \\draw[red!80!black, line width=1.45pt, dashed, line cap=round] ({x1},{y1}) -- ({x2},{y2});")
            pts.add((x1, y1))
            pts.add((x2, y2))
    for (px, py) in sorted(pts):
        lines.append(f"  \\fill[black] ({px},{py}) circle (2.2pt);")
    lines.append("\\end{tikzpicture}")
    return "\n".join(lines)


# ==============================================================================
# HÌNH VẼ TIKZ CÂU 11 (10 HÌNH MINH HỌA MỞ RỘNG / CẮT BỚT HCN)
# ==============================================================================
TIKZ_Q11 = {
    1: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (3.6,1.8);
  \fill[gray!30] (0,1.8) rectangle (3.6,2.7);
  \draw[line width=0.8pt] (0,0) rectangle (3.6,1.8);
  \draw[dashed, line width=0.75pt] (0,1.8) -- (0,2.7) -- (3.6,2.7) -- (3.6,1.8);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.25) -- (3.6,-0.25) node[midway, below] {Chiều dài};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.25,0) -- (-0.25,1.8) node[midway, left] {Rộng};
  \node at (1.8,0.9) {Mảnh vườn ban đầu};
  \node at (1.8,2.25) {Phần mở rộng};
\end{tikzpicture}""",
    2: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (1.6,1.6);
  \fill[gray!30] (1.6,0) rectangle (4.0,1.6);
  \draw[line width=0.8pt] (0,0) rectangle (4.0,1.6);
  \draw[dashed, line width=0.75pt] (1.6,0) -- (1.6,1.6);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,1.88) -- (4.0,1.88) node[midway, above] {$50\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,1.6) node[midway, left] {$20\,\text{cm}$};
  \node[align=center] at (0.8,0.8) {Hình\\vuông};
  \node[align=center] at (2.8,0.8) {Phần\\cắt đi};
\end{tikzpicture}""",
    3: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (3.6,2.1);
  \fill[gray!30] (0,2.1) rectangle (3.6,2.8);
  \draw[line width=0.8pt] (0,0) rectangle (3.6,2.1);
  \draw[dashed, line width=0.75pt] (0,2.1) -- (0,2.8) -- (3.6,2.8) -- (3.6,2.1);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.25) -- (3.6,-0.25) node[midway, below] {Chiều dài};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.25,0) -- (-0.25,2.1) node[midway, left] {Rộng};
  \node at (1.8,1.05) {Thửa ruộng ban đầu};
  \node at (1.8,2.45) {Phần mở rộng};
\end{tikzpicture}""",
    4: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (3.2,1.8);
  \fill[gray!30] (3.2,0) rectangle (4.1,1.8);
  \draw[line width=0.8pt] (0,0) rectangle (3.2,1.8);
  \draw[dashed, line width=0.75pt] (3.2,0) -- (4.1,0) -- (4.1,1.8) -- (3.2,1.8);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,2.08) -- (3.2,2.08) node[midway, above] {$35\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.2,2.08) -- (4.1,2.08) node[midway, above] {$8\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,1.8) node[midway, left] {$20\,\text{m}$};
  \node at (1.6,0.9) {Sân ban đầu};
  \node[rotate=90] at (3.65,0.9) {Tăng thêm};
\end{tikzpicture}""",
    5: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (1.6,1.6);
  \fill[gray!30] (1.6,0) rectangle (4.0,1.6);
  \draw[line width=0.8pt] (0,0) rectangle (4.0,1.6);
  \draw[dashed, line width=0.75pt] (1.6,0) -- (1.6,1.6);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.25) -- (4.0,-0.25) node[midway, below] {Chiều dài};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.25,0) -- (-0.25,1.6) node[midway, left] {Rộng};
  \node at (0.8,0.8) {Khu HV};
  \node at (2.8,0.8) {Phần còn lại};
\end{tikzpicture}""",
    6: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (3.3,1.6);
  \fill[gray!30] (3.3,0) rectangle (4.2,1.6);
  \draw[line width=0.8pt] (0,0) rectangle (4.2,1.6);
  \draw[dashed, line width=0.75pt] (3.3,0) -- (3.3,1.6);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,1.88) -- (4.2,1.88) node[midway, above] {$60\,\text{dm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.3,-0.25) -- (4.2,-0.25) node[midway, below] {$9\,\text{dm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,1.6) node[midway, left] {$20\,\text{dm}$};
  \node at (1.65,0.8) {Phần còn lại};
  \node[rotate=90] at (3.75,0.8) {Cắt bỏ};
\end{tikzpicture}""",
    7: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (3.6,1.8);
  \fill[gray!30] (0,1.8) rectangle (3.6,2.8);
  \draw[line width=0.8pt] (0,0) rectangle (3.6,1.8);
  \draw[dashed, line width=0.75pt] (0,1.8) -- (0,2.8) -- (3.6,2.8) -- (3.6,1.8);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.25) -- (3.6,-0.25) node[midway, below] {Chiều dài};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.25,0) -- (-0.25,1.8) node[midway, left] {Rộng};
  \node at (1.8,0.9) {Khu vườn ban đầu};
  \node at (1.8,2.3) {Phần tăng thêm};
\end{tikzpicture}""",
    8: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (3.8,1.6);
  \fill[gray!30] (0,1.6) rectangle (3.8,2.25);
  \draw[line width=0.8pt] (0,0) rectangle (3.8,1.6);
  \draw[dashed, line width=0.75pt] (0,1.6) -- (0,2.25) -- (3.8,2.25) -- (3.8,1.6);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.25) -- (3.8,-0.25) node[midway, below] {$45\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,1.6) node[midway, left] {$20\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.08,1.6) -- (4.08,2.25) node[midway, right] {$6\,\text{m}$};
  \node at (1.9,0.8) {Bãi cỏ ban đầu};
  \node at (1.9,1.92) {Phần mở rộng};
\end{tikzpicture}""",
    9: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (1.9,1.9);
  \fill[gray!30] (1.9,0) rectangle (3.8,1.9);
  \draw[line width=0.8pt] (0,0) rectangle (3.8,1.9);
  \draw[dashed, line width=0.75pt] (1.9,0) -- (1.9,1.9);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.25) -- (3.8,-0.25) node[midway, below] {Chiều dài};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.25,0) -- (-0.25,1.9) node[midway, left] {Rộng};
  \node[align=center] at (0.95,0.95) {Hình\\vuông};
  \node[align=center] at (2.85,0.95) {Phần\\cắt đi};
\end{tikzpicture}""",
    10: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!12] (0,0) rectangle (3.8,1.5);
  \fill[gray!30] (0,1.5) rectangle (3.8,2.15);
  \draw[line width=0.8pt] (0,0) rectangle (3.8,1.5);
  \draw[dashed, line width=0.75pt] (0,1.5) -- (0,2.15) -- (3.8,2.15) -- (3.8,1.5);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.25) -- (3.8,-0.25) node[midway, below] {$80\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,1.5) node[midway, left] {$30\,\text{cm}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.08,1.5) -- (4.08,2.15) node[midway, right] {$7\,\text{cm}$};
  \node at (1.9,0.75) {Tấm kính ban đầu};
  \node at (1.9,1.82) {Phần ghép thêm};
\end{tikzpicture}""",
}


# ==============================================================================
# HÌNH VẼ TIKZ CÂU 12 (10 DẠNG HÌNH GHÉP THỰC TẾ ĐA DẠNG)
# ==============================================================================
TIKZ_Q12 = {
    # Đề 01: Chữ L từ 30m x 20m cắt góc trên phải 10m x 8m
    1: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!24] (0,0) -- (4.5,0) -- (4.5,1.8) -- (3.0,1.8) -- (3.0,3.0) -- (0,3.0) -- cycle;
  \draw[dashed, gray!80, line width=0.55pt] (3.0,3.0) -- (4.5,3.0) -- (4.5,1.8);
  \draw[line width=0.85pt] (0,0) -- (4.5,0) -- (4.5,1.8) -- (3.0,1.8) -- (3.0,3.0) -- (0,3.0) -- cycle;
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.28) -- (4.5,-0.28) node[midway, below] {$30\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,3.0) node[midway, left] {$20\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.0,3.26) -- (4.5,3.26) node[midway, above] {$10\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.78,1.8) -- (4.78,3.0) node[midway, right] {$8\,\text{m}$};
\end{tikzpicture}""",
    # Đề 02: Khu vườn 34m x 22m có 2 lối đi chữ thập (dọc 4m, ngang 2m)
    2: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!26] (0,0) rectangle (4.6,2.8);
  \fill[white] (1.9,0) rectangle (2.5,2.8);
  \fill[white] (0,1.2) rectangle (4.6,1.6);
  \draw[line width=0.85pt] (0,0) rectangle (4.6,2.8);
  \draw[line width=0.55pt] (1.9,0) -- (1.9,1.2) (1.9,1.6) -- (1.9,2.8);
  \draw[line width=0.55pt] (2.5,0) -- (2.5,1.2) (2.5,1.6) -- (2.5,2.8);
  \draw[line width=0.55pt] (0,1.2) -- (1.9,1.2) (2.5,1.2) -- (4.6,1.2);
  \draw[line width=0.55pt] (0,1.6) -- (1.9,1.6) (2.5,1.6) -- (4.6,1.6);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,3.08) -- (4.6,3.08) node[midway, above] {$34\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.88,0) -- (4.88,2.8) node[midway, right] {$22\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.9,-0.25) -- (2.5,-0.25) node[midway, below] {$4\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.25,1.2) -- (-0.25,1.6) node[midway, left] {$2\,\text{m}$};
\end{tikzpicture}""",
    # Đề 03: Hình chữ T (trên 30m x 10m, thân dưới 10m x 20m)
    3: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!24] (0,2.0) -- (4.5,2.0) -- (4.5,3.0) -- (0,3.0) -- cycle;
  \fill[gray!24] (1.5,0) -- (3.0,0) -- (3.0,2.0) -- (1.5,2.0) -- cycle;
  \draw[dashed, gray!80, line width=0.55pt] (1.5,2.0) -- (3.0,2.0);
  \draw[line width=0.85pt] (0,3.0) -- (4.5,3.0) -- (4.5,2.0) -- (3.0,2.0) -- (3.0,0) -- (1.5,0) -- (1.5,2.0) -- (0,2.0) -- cycle;
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,3.28) -- (4.5,3.28) node[midway, above] {$30\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.78,2.0) -- (4.78,3.0) node[midway, right] {$10\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.5,-0.26) -- (3.0,-0.26) node[midway, below] {$10\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.30,0) -- (3.30,2.0) node[midway, right] {$20\,\text{m}$};
\end{tikzpicture}""",
    # Đề 04: Hình chữ U (HCN 40m x 20m khoét giữa cạnh trên 12m x 10m)
    4: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!24] (0,0) -- (4.8,0) -- (4.8,2.6) -- (3.1,2.6) -- (3.1,1.3) -- (1.7,1.3) -- (1.7,2.6) -- (0,2.6) -- cycle;
  \draw[dashed, gray!80, line width=0.55pt] (1.7,2.6) -- (3.1,2.6);
  \draw[line width=0.85pt] (0,0) -- (4.8,0) -- (4.8,2.6) -- (3.1,2.6) -- (3.1,1.3) -- (1.7,1.3) -- (1.7,2.6) -- (0,2.6) -- cycle;
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.28) -- (4.8,-0.28) node[midway, below] {$40\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,2.6) node[midway, left] {$20\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.7,2.88) -- (3.1,2.88) node[midway, above] {$12\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (2.4,1.3) -- (2.4,2.6) node[midway, right, font=\tiny] {$10\,\text{m}$};
\end{tikzpicture}""",
    # Đề 05: Khuôn viên 30m x 20m, ở giữa hồ cá hình vuông cạnh 10m
    5: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!26] (0,0) rectangle (4.5,3.0);
  \fill[white] (1.5,0.75) rectangle (3.0,2.25);
  \draw[line width=0.85pt] (0,0) rectangle (4.5,3.0);
  \draw[line width=0.75pt] (1.5,0.75) rectangle (3.0,2.25);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,3.28) -- (4.5,3.28) node[midway, above] {$30\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.78,0) -- (4.78,3.0) node[midway, right] {$20\,\text{m}$};
  \node at (2.25,1.62) {Hồ cá};
  \node at (2.25,1.22) {$10\,\text{m}\times 10\,\text{m}$};
\end{tikzpicture}""",
    # Đề 06: Bậc thang 3 bậc: rộng mỗi bậc 10m; cao 6m, 12m, 18m
    6: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!24] (0,0) -- (4.5,0) -- (4.5,2.7) -- (3.0,2.7) -- (3.0,1.8) -- (1.5,1.8) -- (1.5,0.9) -- (0,0.9) -- cycle;
  \draw[dashed, gray!80, line width=0.55pt] (1.5,0) -- (1.5,0.9) (3.0,0) -- (3.0,1.8);
  \draw[line width=0.85pt] (0,0) -- (4.5,0) -- (4.5,2.7) -- (3.0,2.7) -- (3.0,1.8) -- (1.5,1.8) -- (1.5,0.9) -- (0,0.9) -- cycle;
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.26) -- (1.5,-0.26) node[midway, below] {$10\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.5,-0.26) -- (3.0,-0.26) node[midway, below] {$10\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.0,-0.26) -- (4.5,-0.26) node[midway, below] {$10\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.26,0) -- (-0.26,0.9) node[midway, left] {$6\,\text{m}$};
  \node[above=1pt] at (2.25,1.8) {$12\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.76,0) -- (4.76,2.7) node[midway, right] {$18\,\text{m}$};
\end{tikzpicture}""",
    # Đề 07: Khung lối đi rộng đều 5m quanh bãi cỏ, kích thước ngoài 30m x 20m
    7: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!28] (0,0) rectangle (4.5,3.0);
  \fill[white] (0.75,0.75) rectangle (3.75,2.25);
  \draw[line width=0.85pt] (0,0) rectangle (4.5,3.0);
  \draw[line width=0.7pt] (0.75,0.75) rectangle (3.75,2.25);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,3.28) -- (4.5,3.28) node[midway, above] {$30\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.78,0) -- (4.78,3.0) node[midway, right] {$20\,\text{m}$};
  \draw[{Latex[length=1.0mm]}-{Latex[length=1.0mm]}, thin] (0,1.5) -- (0.75,1.5) node[midway, above, font=\tiny] {$5\,\text{m}$};
  \draw[{Latex[length=1.0mm]}-{Latex[length=1.0mm]}, thin] (2.25,0) -- (2.25,0.75) node[midway, right, font=\tiny] {$5\,\text{m}$};
  \node at (2.25,1.5) {Bãi cỏ};
\end{tikzpicture}""",
    # Đề 08: Hai khu vườn liền kề: HCN 30m x 15m + HV 20m x 20m
    8: r"""\begin{tikzpicture}[scale=0.80, every node/.style={font=\scriptsize}]
  \fill[gray!20] (0,0) rectangle (3.0,1.65);
  \fill[gray!32] (3.0,0) rectangle (5.0,2.2);
  \draw[line width=0.85pt] (0,0) -- (5.0,0) -- (5.0,2.2) -- (3.0,2.2) -- (3.0,1.65) -- (0,1.65) -- cycle;
  \draw[dashed, line width=0.65pt] (3.0,0) -- (3.0,1.65);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,-0.28) -- (3.0,-0.28) node[midway, below] {$30\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (3.0,-0.28) -- (5.0,-0.28) node[midway, below] {$20\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (-0.28,0) -- (-0.28,1.65) node[midway, left] {$15\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (5.28,0) -- (5.28,2.2) node[midway, right] {$20\,\text{m}$};
  \node at (1.5,0.82) {Khu A};
  \node at (4.0,1.10) {Khu B};
\end{tikzpicture}""",
    # Đề 09: Hình dấu cộng từ HCN 30m x 20m cắt 4 góc vuông 5m x 5m
    9: r"""\begin{tikzpicture}[scale=0.82, every node/.style={font=\scriptsize}]
  \fill[gray!24] (0.75,0) -- (3.75,0) -- (3.75,0.75) -- (4.5,0.75) -- (4.5,2.25) -- (3.75,2.25) -- (3.75,3.0) -- (0.75,3.0) -- (0.75,2.25) -- (0,2.25) -- (0,0.75) -- (0.75,0.75) -- cycle;
  \draw[dashed, gray!80, line width=0.55pt] (0,0) rectangle (4.5,3.0);
  \draw[line width=0.85pt] (0.75,0) -- (3.75,0) -- (3.75,0.75) -- (4.5,0.75) -- (4.5,2.25) -- (3.75,2.25) -- (3.75,3.0) -- (0.75,3.0) -- (0.75,2.25) -- (0,2.25) -- (0,0.75) -- (0.75,0.75) -- cycle;
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (0,3.28) -- (4.5,3.28) node[midway, above] {$30\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (4.78,0) -- (4.78,3.0) node[midway, right] {$20\,\text{m}$};
  \node[font=\tiny] at (0.37,2.62) {$5\times 5$};
  \node[font=\tiny] at (4.12,2.62) {$5\times 5$};
  \node[font=\tiny] at (0.37,0.37) {$5\times 5$};
  \node[font=\tiny] at (4.12,0.37) {$5\times 5$};
\end{tikzpicture}""",
    # Đề 10: Sân 3 mảnh: giữa HCN 30m x 20m + hai cánh HV 10m x 10m
    10: r"""\begin{tikzpicture}[scale=0.76, every node/.style={font=\scriptsize}]
  \fill[gray!26] (1.25,0) rectangle (4.25,2.2);
  \fill[gray!18] (0,0.55) rectangle (1.25,1.65);
  \fill[gray!18] (4.25,0.55) rectangle (5.50,1.65);
  \draw[line width=0.85pt] (0,0.55) -- (1.25,0.55) -- (1.25,0) -- (4.25,0) -- (4.25,0.55) -- (5.50,0.55) -- (5.50,1.65) -- (4.25,1.65) -- (4.25,2.2) -- (1.25,2.2) -- (1.25,1.65) -- (0,1.65) -- cycle;
  \draw[dashed, line width=0.6pt] (1.25,0.55) -- (1.25,1.65) (4.25,0.55) -- (4.25,1.65);
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.25,2.46) -- (4.25,2.46) node[midway, above] {$30\,\text{m}$};
  \draw[{Latex[length=1.2mm]}-{Latex[length=1.2mm]}, thin] (1.25,-0.26) -- (4.25,-0.26);
  \node[below=1pt] at (2.75,-0.26) {Sân giữa: $30\,\text{m}\times 20\,\text{m}$};
  \node[font=\tiny, align=center] at (0.625,1.1) {$10\,\text{m}$\\$\times 10\,\text{m}$};
  \node[font=\tiny, align=center] at (4.875,1.1) {$10\,\text{m}$\\$\times 10\,\text{m}$};
\end{tikzpicture}""",
}


# ==============================================================================
# DỮ LIỆU TRỌN BỘ 10 ĐỀ (MÃ ĐỀ 401 -> 410)
# ==============================================================================
EXAMS = [
    # ============================== ĐỀ 01 (401) ==============================
    {
        "num": 1, "code": "401",
        "q1": {
            "a": r"Số $450\,208$ đọc là: \textit{Bốn trăm năm mươi nghìn hai trăm linh tám.}",
            "b": r"Hình bình hành luôn có bốn góc vuông bằng nhau.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Giá trị của chữ số $7$ trong số $5\,742\,819$ là:",
            "opts": [r"$70\,000$", r"$700\,000$", r"$7\,000\,000$", r"$7\,000$"],
            "ans": 1,
        },
        "q3": {
            "q": r"Làm tròn số $648\,390$ đến hàng trăm nghìn ta được số:",
            "opts": [r"$600\,000$", r"$650\,000$", r"$700\,000$", r"$640\,000$"],
            "ans": 0,
        },
        "q4": {
            "a": r"$6\,\text{tấn}\,450\,\text{kg} = \dotfill\,\text{kg}$",
            "b": r"$8\,\text{m}^2\,25\,\text{dm}^2 = \dotfill\,\text{dm}^2$",
            "ans": (r"$6\,450$", r"$825$"),
        },
        "q5": {
            "a": r"$425 \times 100 = \dotfill$",
            "b": r"$84\,000 : 1\,000 = \dotfill$",
            "ans": (r"$42\,500$", r"$84$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được viết theo thứ tự từ bé đến lớn?",
            "opts": [
                r"$345\,890;\; 345\,980;\; 354\,102;\; 354\,210$",
                r"$345\,980;\; 345\,890;\; 354\,102;\; 354\,210$",
                r"$354\,210;\; 354\,102;\; 345\,980;\; 345\,890$",
                r"$345\,890;\; 354\,102;\; 345\,980;\; 354\,210$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình bình hành}.",
            "grid": (7, 4),
            "given": [((1, 1), (5, 1)), ((1, 1), (2, 3))],
            "add": [((2, 3), (6, 3)), ((5, 1), (6, 3))],
            "sol_desc": r"Nối $(2;3)$ với $(6;3)$ (dài $4$ ô, song song đáy) và nối $(5;1)$ với $(6;3)$.",
        },
        "q8": {
            "q": r"Tổng của hai số là $180$, hiệu của hai số là $40$. Số lớn là:",
            "opts": [r"$70$", r"$100$", r"$110$", r"$120$"],
            "ans": 2,
        },
        "q9": {
            "a": ("456825 + 278496", r"$456\,825 + 278\,496$", r"$735\,321$"),
            "b": ("842310 - 367548", r"$842\,310 - 367\,548$", r"$474\,762$"),
            "c": ("14258 * 6", r"$14\,258 \times 6$", r"$85\,548$"),
            "d": ("67424 // 8", r"$67\,424 : 8$", r"$8\,428$"),
        },
        "q10": {
            "a_expr": r"$2\,450 + 3\,680 + 7\,550 + 6\,320$",
            "a_sol": r"$(2\,450 + 7\,550) + (3\,680 + 6\,320) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$37 \times 45 + 37 \times 55$",
            "b_sol": r"$37 \times (45 + 55) = 37 \times 100 = 3\,700$",
            "a_val": 20000, "b_val": 3700,
        },
        "q11": {
            "stem": r"Một mảnh vườn hình chữ nhật có chu vi $100\,\text{m}$, chiều dài hơn chiều rộng $10\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích mảnh vườn đó theo đơn vị $\text{m}^2$ rồi đổi sang $\text{dm}^2$.",
            "b": r"Người ta kéo dài chiều rộng về một phía để mảnh vườn hình chữ nhật trở thành hình vuông. Tính diện tích phần đất mở rộng thêm.",
            "sol": [
                r"\textbf{a)} Nửa chu vi mảnh vườn là: $100 : 2 = 50\,(\text{m})$.",
                r"Chiều dài: $(50 + 10) : 2 = 30\,(\text{m})$; Chiều rộng: $50 - 30 = 20\,(\text{m})$.",
                r"Diện tích mảnh vườn: $30 \times 20 = 600\,(\text{m}^2) = 60\,000\,\text{dm}^2$.",
                r"\textbf{b)} Chiều rộng cần kéo dài thêm là: $30 - 20 = 10\,(\text{m})$.",
                r"Diện tích phần đất mở rộng thêm: $30 \times 10 = 300\,(\text{m}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một sân chơi hình chữ L có kích thước như hình vẽ bên (được cắt bớt một góc hình chữ nhật kích thước $10\,\text{m} \times 8\,\text{m}$ từ hình chữ nhật lớn $30\,\text{m} \times 20\,\text{m}$).",
            "a": r"Tính diện tích sân chơi đó.",
            "b": r"Nhà trường định trải thảm cỏ nhân tạo kín sân chơi với giá $60\,000$ đồng mỗi mét vuông. Với ngân sách $30\,000\,000$ đồng, nhà trường có đủ tiền mua thảm cỏ không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích hình chữ nhật lớn: $30 \times 20 = 600\,(\text{m}^2)$.",
                r"Diện tích phần góc cắt bớt: $10 \times 8 = 80\,(\text{m}^2)$.",
                r"Diện tích sân chơi là: $600 - 80 = 520\,(\text{m}^2)$.",
                r"\textbf{b)} Số tiền mua thảm cỏ là: $520 \times 60\,000 = 31\,200\,000$ (đồng).",
                r"Vì $31\,200\,000 > 30\,000\,000$ nên nhà trường \textbf{không đủ tiền}.",
            ],
        },
    },
    # ============================== ĐỀ 02 (402) ==============================
    {
        "num": 2, "code": "402",
        "q1": {
            "a": r"Góc tù là góc bé hơn góc vuông.",
            "b": r"Hình thoi có bốn cạnh bằng nhau và hai cặp cạnh đối diện song song.",
            "ans": ("S", "Đ"),
        },
        "q2": {
            "q": r"Số gồm $3$ triệu, $5$ trăm nghìn, $8$ nghìn và $4$ chục viết là:",
            "opts": [r"$3\,580\,040$", r"$3\,508\,040$", r"$3\,058\,040$", r"$3\,508\,400$"],
            "ans": 1,
        },
        "q3": {
            "q": r"Giá trị của biểu thức $m + n \times 5$ với $m = 1\,200$ và $n = 300$ là:",
            "opts": [r"$7\,500$", r"$2\,500$", r"$2\,700$", r"$1\,505$"],
            "ans": 2,
        },
        "q4": {
            "a": r"$4\,\text{tạ}\,35\,\text{kg} = \dotfill\,\text{kg}$",
            "b": r"$3\,\text{phút}\,25\,\text{giây} = \dotfill\,\text{giây}$",
            "ans": (r"$435$", r"$205$"),
        },
        "q5": {
            "a": r"$3\,600 \times 10 = \dotfill$",
            "b": r"$95\,000 : 100 = \dotfill$",
            "ans": (r"$36\,000$", r"$950$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được xếp theo thứ tự từ lớn đến bé?",
            "opts": [
                r"$782\,410;\; 782\,140;\; 728\,950;\; 728\,590$",
                r"$782\,140;\; 782\,410;\; 728\,950;\; 728\,590$",
                r"$728\,590;\; 728\,950;\; 782\,140;\; 782\,410$",
                r"$782\,410;\; 728\,950;\; 782\,140;\; 728\,590$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình thoi}.",
            "grid": (6, 4),
            "given": [((1, 2), (3, 3)), ((1, 2), (3, 1))],
            "add": [((3, 3), (5, 2)), ((3, 1), (5, 2))],
            "sol_desc": r"Nối $(3;3)$ với $(5;2)$ và nối $(3;1)$ với $(5;2)$ để tạo $4$ cạnh bằng nhau.",
        },
        "q8": {
            "q": r"Năm $2026$ thuộc thế kỉ nào?",
            "opts": [r"Thế kỉ XIX", r"Thế kỉ XX", r"Thế kỉ XXI", r"Thế kỉ XXII"],
            "ans": 2,
        },
        "q9": {
            "a": ("378549 + 465872", r"$378\,549 + 465\,872$", r"$844\,421$"),
            "b": ("915420 - 486735", r"$915\,420 - 486\,735$", r"$428\,685$"),
            "c": ("12436 * 7", r"$12\,436 \times 7$", r"$87\,052$"),
            "d": ("58968 // 6", r"$58\,968 : 6$", r"$9\,828$"),
        },
        "q10": {
            "a_expr": r"$1\,850 + 4\,270 + 8\,150 + 5\,730$",
            "a_sol": r"$(1\,850 + 8\,150) + (4\,270 + 5\,730) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$64 \times 72 + 64 \times 28$",
            "b_sol": r"$64 \times (72 + 28) = 64 \times 100 = 6\,400$",
            "a_val": 20000, "b_val": 6400,
        },
        "q11": {
            "stem": r"Một tấm bìa hình chữ nhật có chiều dài $50\,\text{cm}$, chiều rộng $20\,\text{cm}$ (như hình vẽ).",
            "a": r"Tính diện tích tấm bìa đó theo đơn vị $\text{cm}^2$ rồi đổi sang $\text{dm}^2$.",
            "b": r"Bạn An cắt bớt chiều dài để phần còn lại là một hình vuông có cạnh bằng chiều rộng tấm bìa. Tính diện tích phần bìa đã cắt đi.",
            "sol": [
                r"\textbf{a)} Diện tích tấm bìa hình chữ nhật là: $50 \times 20 = 1\,000\,(\text{cm}^2) = 10\,\text{dm}^2$.",
                r"\textbf{b)} Chiều dài phần bìa cắt đi là: $50 - 20 = 30\,(\text{cm})$.",
                r"Diện tích phần bìa đã cắt đi là: $30 \times 20 = 600\,(\text{cm}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một khu vườn hình chữ nhật dài $34\,\text{m}$, rộng $22\,\text{m}$, bên trong có hai lối đi hình chữ thập rộng $4\,\text{m}$ và $2\,\text{m}$ như hình vẽ (phần tô đậm để trồng hoa).",
            "a": r"Tính diện tích phần đất trồng hoa (phần tô đậm).",
            "b": r"Chi phí trồng hoa là $50\,000$ đồng mỗi mét vuông. Với ngân sách $32\,000\,000$ đồng, ban tổ chức có đủ tiền trồng hoa không? Vì sao?",
            "sol": [
                r"\textbf{a)} Dồn $4$ ô trồng hoa lại thành $1$ hình chữ nhật có:",
                r"Chiều dài: $34 - 4 = 30\,(\text{m})$; Chiều rộng: $22 - 2 = 20\,(\text{m})$.",
                r"Diện tích phần đất trồng hoa là: $30 \times 20 = 600\,(\text{m}^2)$.",
                r"\textbf{b)} Tổng số tiền trồng hoa là: $600 \times 50\,000 = 30\,000\,000$ (đồng).",
                r"Vì $30\,000\,000 < 32\,000\,000$ nên ban tổ chức \textbf{đủ tiền} (dư $2\,000\,000$ đồng).",
            ],
        },
    },
    # ============================== ĐỀ 03 (403) ==============================
    {
        "num": 3, "code": "403",
        "q1": {
            "a": r"Hai đường thẳng vuông góc với nhau tạo thành bốn góc vuông.",
            "b": r"Số $12\,405$ là số chẵn.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Chữ số $9$ trong số $9\,124\,560$ thuộc hàng nào, lớp nào?",
            "opts": [r"Hàng trăm nghìn, lớp nghìn", r"Hàng triệu, lớp triệu", r"Hàng chục triệu, lớp triệu", r"Hàng nghìn, lớp nghìn"],
            "ans": 1,
        },
        "q3": {
            "q": r"Góc có số đo bằng $135^\circ$ là loại góc nào?",
            "opts": [r"Góc nhọn", r"Góc vuông", r"Góc tù", r"Góc bẹt"],
            "ans": 2,
        },
        "q4": {
            "a": r"$5\,\text{tấn}\,80\,\text{kg} = \dotfill\,\text{kg}$",
            "b": r"$9\,\text{dm}^2\,6\,\text{cm}^2 = \dotfill\,\text{cm}^2$",
            "ans": (r"$5\,080$", r"$906$"),
        },
        "q5": {
            "a": r"$78 \times 1\,000 = \dotfill$",
            "b": r"$620\,000 : 100 = \dotfill$",
            "ans": (r"$78\,000$", r"$6\,200$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được viết theo thứ tự từ bé đến lớn?",
            "opts": [
                r"$509\,780;\; 509\,870;\; 590\,120;\; 590\,210$",
                r"$509\,870;\; 509\,780;\; 590\,120;\; 590\,210$",
                r"$590\,210;\; 590\,120;\; 509\,870;\; 509\,780$",
                r"$509\,780;\; 590\,120;\; 509\,870;\; 590\,210$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình bình hành}.",
            "grid": (7, 4),
            "given": [((1, 3), (5, 3)), ((1, 3), (2, 1))],
            "add": [((2, 1), (6, 1)), ((5, 3), (6, 1))],
            "sol_desc": r"Nối $(2;1)$ với $(6;1)$ (dài $4$ ô, song song cạnh trên) và nối $(5;3)$ với $(6;1)$.",
        },
        "q8": {
            "q": r"Hai xe chở tất cả $8\,\text{tấn}\,400\,\text{kg}$ gạo. Xe thứ nhất chở nhiều hơn xe thứ hai $1\,\text{tấn}\,200\,\text{kg}$. Xe thứ nhất chở được là:",
            "opts": [r"$3\,600\,\text{kg}$", r"$4\,600\,\text{kg}$", r"$4\,800\,\text{kg}$", r"$5\,200\,\text{kg}$"],
            "ans": 2,
        },
        "q9": {
            "a": ("524768 + 389457", r"$524\,768 + 389\,457$", r"$914\,225$"),
            "b": ("763240 - 295684", r"$763\,240 - 295\,684$", r"$467\,556$"),
            "c": ("10845 * 9", r"$10\,845 \times 9$", r"$97\,605$"),
            "d": ("82565 // 5", r"$82\,565 : 5$", r"$16\,513$"),
        },
        "q10": {
            "a_expr": r"$3\,740 + 2\,190 + 6\,260 + 7\,810$",
            "a_sol": r"$(3\,740 + 6\,260) + (2\,190 + 7\,810) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$58 \times 135 - 58 \times 35$",
            "b_sol": r"$58 \times (135 - 35) = 58 \times 100 = 5\,800$",
            "a_val": 20000, "b_val": 5800,
        },
        "q11": {
            "stem": r"Một thửa ruộng hình chữ nhật có chu vi $140\,\text{m}$, chiều dài hơn chiều rộng $10\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích thửa ruộng đó. Biết cứ $1\,\text{m}^2$ thu hoạch được $5\,\text{kg}$ rau, hỏi cả thửa ruộng thu hoạch được bao nhiêu tạ rau?",
            "b": r"Người ta mở rộng chiều rộng về một phía để thửa ruộng trở thành hình vuông. Tính diện tích phần mở rộng thêm.",
            "sol": [
                r"\textbf{a)} Nửa chu vi: $140 : 2 = 70\,(\text{m})$. Dài: $(70+10):2 = 40\,(\text{m})$; Rộng: $30\,(\text{m})$.",
                r"Diện tích thửa ruộng: $40 \times 30 = 1\,200\,(\text{m}^2)$.",
                r"Số rau thu được: $1\,200 \times 5 = 6\,000\,(\text{kg}) = 60$ tạ.",
                r"\textbf{b)} Chiều rộng mở rộng thêm: $40 - 30 = 10\,(\text{m})$.",
                r"Diện tích phần mở rộng thêm: $40 \times 10 = 400\,(\text{m}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một sân trường hình chữ T ghép từ hai hình chữ nhật có kích thước như hình vẽ bên (phần ngang trên $30\,\text{m} \times 10\,\text{m}$, phần dọc dưới $10\,\text{m} \times 20\,\text{m}$).",
            "a": r"Tính diện tích sân trường hình chữ T đó.",
            "b": r"Nhà trường cần lát gạch chống trượt toàn bộ sân với giá $90\,000$ đồng mỗi mét vuông. Với kinh phí $42\,000\,000$ đồng, nhà trường có đủ tiền lát gạch không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích phần ngang trên: $30 \times 10 = 300\,(\text{m}^2)$.",
                r"Diện tích phần dọc dưới: $10 \times 20 = 200\,(\text{m}^2)$.",
                r"Tổng diện tích sân trường là: $300 + 200 = 500\,(\text{m}^2)$.",
                r"\textbf{b)} Số tiền lát gạch là: $500 \times 90\,000 = 45\,000\,000$ (đồng).",
                r"Vì $45\,000\,000 > 42\,000\,000$ nên nhà trường \textbf{không đủ tiền}.",
            ],
        },
    },
    # ============================== ĐỀ 04 (404) ==============================
    {
        "num": 4, "code": "404",
        "q1": {
            "a": r"Góc bẹt có số đo bằng $180^\circ$ (bằng hai góc vuông).",
            "b": r"$1\,\text{m}^2 = 100\,\text{cm}^2$.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Số liền sau của số lớn nhất có $6$ chữ số là:",
            "opts": [r"$999\,998$", r"$100\,000$", r"$1\,000\,000$", r"$10\,000\,000$"],
            "ans": 2,
        },
        "q3": {
            "q": r"Làm tròn số $874\,215$ đến hàng trăm nghìn ta được số:",
            "opts": [r"$800\,000$", r"$870\,000$", r"$880\,000$", r"$900\,000$"],
            "ans": 3,
        },
        "q4": {
            "a": r"$7\,\text{yến}\,9\,\text{kg} = \dotfill\,\text{kg}$",
            "b": r"$4\,\text{thế kỉ}\,15\,\text{năm} = \dotfill\,\text{năm}$",
            "ans": (r"$79$", r"$415$"),
        },
        "q5": {
            "a": r"$508 \times 100 = \dotfill$",
            "b": r"$450\,000 : 1\,000 = \dotfill$",
            "ans": (r"$50\,800$", r"$450$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được xếp theo thứ tự từ bé đến lớn?",
            "opts": [
                r"$614\,205;\; 614\,502;\; 641\,025;\; 641\,250$",
                r"$614\,502;\; 614\,205;\; 641\,025;\; 641\,250$",
                r"$641\,250;\; 641\,025;\; 614\,502;\; 614\,205$",
                r"$614\,205;\; 641\,025;\; 614\,502;\; 641\,250$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình thoi}.",
            "grid": (6, 4),
            "given": [((3, 0), (4, 2)), ((3, 0), (2, 2))],
            "add": [((2, 2), (3, 4)), ((4, 2), (3, 4))],
            "sol_desc": r"Nối $(2;2)$ với $(3;4)$ và nối $(4;2)$ với $(3;4)$ để tạo $4$ cạnh bằng nhau.",
        },
        "q8": {
            "q": r"Một vận động viên chạy một vòng sân hết $2$ phút $15$ giây. Thời gian đó bằng bao nhiêu giây?",
            "opts": [r"$125$ giây", r"$135$ giây", r"$145$ giây", r"$215$ giây"],
            "ans": 1,
        },
        "q9": {
            "a": ("619485 + 284736", r"$619\,485 + 284\,736$", r"$904\,221$"),
            "b": ("830512 - 476849", r"$830\,512 - 476\,849$", r"$353\,663$"),
            "c": ("13524 * 7", r"$13\,524 \times 7$", r"$94\,668$"),
            "d": ("76392 // 8", r"$76\,392 : 8$", r"$9\,549$"),
        },
        "q10": {
            "a_expr": r"$4\,625 + 1\,890 + 5\,375 + 8\,110$",
            "a_sol": r"$(4\,625 + 5\,375) + (1\,890 + 8\,110) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$49 \times 63 + 49 \times 37$",
            "b_sol": r"$49 \times (63 + 37) = 49 \times 100 = 4\,900$",
            "a_val": 20000, "b_val": 4900,
        },
        "q11": {
            "stem": r"Một sân gạch hình chữ nhật có chiều dài $35\,\text{m}$, chiều rộng $20\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích sân gạch đó theo đơn vị $\text{m}^2$ rồi đổi sang $\text{dm}^2$.",
            "b": r"Người ta mở rộng chiều dài sân thêm $8\,\text{m}$ và giữ nguyên chiều rộng. Tính diện tích phần sân tăng thêm.",
            "sol": [
                r"\textbf{a)} Diện tích sân gạch ban đầu là: $35 \times 20 = 700\,(\text{m}^2) = 70\,000\,\text{dm}^2$.",
                r"\textbf{b)} Phần sân tăng thêm là hình chữ nhật dài $20\,\text{m}$, rộng $8\,\text{m}$.",
                r"Diện tích phần sân tăng thêm là: $20 \times 8 = 160\,(\text{m}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một sân sinh hoạt hình chữ U được tạo thành từ hình chữ nhật lớn $40\,\text{m} \times 20\,\text{m}$ khoét lõm ở giữa một phần hình chữ nhật $12\,\text{m} \times 10\,\text{m}$ như hình vẽ.",
            "a": r"Tính diện tích sân sinh hoạt hình chữ U đó.",
            "b": r"Người ta trải cỏ nhân tạo phủ kín sân với giá $50\,000$ đồng mỗi mét vuông. Với số tiền $35\,000\,000$ đồng thì có đủ mua cỏ không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích hình chữ nhật lớn: $40 \times 20 = 800\,(\text{m}^2)$.",
                r"Diện tích phần khoét lõm: $12 \times 10 = 120\,(\text{m}^2)$.",
                r"Diện tích sân sinh hoạt là: $800 - 120 = 680\,(\text{m}^2)$.",
                r"\textbf{b)} Số tiền mua cỏ là: $680 \times 50\,000 = 34\,000\,000$ (đồng).",
                r"Vì $34\,000\,000 < 35\,000\,000$ nên \textbf{đủ tiền} (còn thừa $1\,000\,000$ đồng).",
            ],
        },
    },
    # ============================== ĐỀ 05 (405) ==============================
    {
        "num": 5, "code": "405",
        "q1": {
            "a": r"Trong một hình bình hành, hai cặp cạnh đối diện song song và bằng nhau.",
            "b": r"Năm $1900$ thuộc thế kỉ XX.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Số gồm $7$ triệu, $4$ chục nghìn, $6$ trăm và $2$ đơn vị viết là:",
            "opts": [r"$7\,400\,602$", r"$7\,040\,602$", r"$7\,004\,602$", r"$7\,046\,002$"],
            "ans": 1,
        },
        "q3": {
            "q": r"Lúc $3$ giờ đúng, kim giờ và kim phút của đồng hồ tạo thành góc gì?",
            "opts": [r"Góc nhọn", r"Góc vuông", r"Góc tù", r"Góc bẹt"],
            "ans": 1,
        },
        "q4": {
            "a": r"$3\,\text{tấn}\,6\,\text{tạ} = \dotfill\,\text{kg}$",
            "b": r"$5\,\text{cm}^2\,40\,\text{mm}^2 = \dotfill\,\text{mm}^2$",
            "ans": (r"$3\,600$", r"$540$"),
        },
        "q5": {
            "a": r"$240 \times 100 = \dotfill$",
            "b": r"$73\,000 : 10 = \dotfill$",
            "ans": (r"$24\,000$", r"$7\,300$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được xếp theo thứ tự từ lớn đến bé?",
            "opts": [
                r"$905\,430;\; 905\,340;\; 895\,430;\; 859\,430$",
                r"$905\,340;\; 905\,430;\; 895\,430;\; 859\,430$",
                r"$859\,430;\; 895\,430;\; 905\,340;\; 905\,430$",
                r"$905\,430;\; 895\,430;\; 905\,340;\; 859\,430$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình bình hành}.",
            "grid": (7, 4),
            "given": [((1, 1), (4, 1)), ((4, 1), (6, 3))],
            "add": [((1, 1), (3, 3)), ((3, 3), (6, 3))],
            "sol_desc": r"Nối $(1;1)$ với $(3;3)$ và nối $(3;3)$ với $(6;3)$ (dài $3$ ô, song song đáy).",
        },
        "q8": {
            "q": r"Mẹ hơn con $28$ tuổi. Tổng số tuổi của hai mẹ con hiện nay là $44$ tuổi. Tuổi của con hiện nay là:",
            "opts": [r"$6$ tuổi", r"$8$ tuổi", r"$10$ tuổi", r"$16$ tuổi"],
            "ans": 1,
        },
        "q9": {
            "a": ("487359 + 356847", r"$487\,359 + 356\,847$", r"$844\,206$"),
            "b": ("902415 - 538649", r"$902\,415 - 538\,649$", r"$363\,766$"),
            "c": ("15628 * 6", r"$15\,628 \times 6$", r"$93\,768$"),
            "d": ("68796 // 9", r"$68\,796 : 9$", r"$7\,644$"),
        },
        "q10": {
            "a_expr": r"$5\,310 + 2\,460 + 4\,690 + 7\,540$",
            "a_sol": r"$(5\,310 + 4\,690) + (2\,460 + 7\,540) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$75 \times 148 - 75 \times 48$",
            "b_sol": r"$75 \times (148 - 48) = 75 \times 100 = 7\,500$",
            "a_val": 20000, "b_val": 7500,
        },
        "q11": {
            "stem": r"Một mảnh vườn hình chữ nhật có nửa chu vi là $70\,\text{m}$, chiều dài hơn chiều rộng $30\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích mảnh vườn đó theo đơn vị $\text{m}^2$ rồi đổi sang $\text{dm}^2$.",
            "b": r"Bác chủ vườn ngăn một đầu mảnh vườn để làm một khu hình vuông có cạnh bằng chiều rộng mảnh vườn. Tính diện tích phần vườn còn lại.",
            "sol": [
                r"\textbf{a)} Chiều dài: $(70 + 30) : 2 = 50\,(\text{m})$; Chiều rộng: $70 - 50 = 20\,(\text{m})$.",
                r"Diện tích mảnh vườn: $50 \times 20 = 1\,000\,(\text{m}^2) = 100\,000\,\text{dm}^2$.",
                r"\textbf{b)} Chiều dài phần vườn còn lại là: $50 - 20 = 30\,(\text{m})$.",
                r"Diện tích phần vườn còn lại là: $30 \times 20 = 600\,(\text{m}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một khuôn viên hình chữ nhật dài $30\,\text{m}$, rộng $20\,\text{m}$. Ở chính giữa người ta đào một hồ cá hình vuông cạnh $10\,\text{m}$ (như hình vẽ), phần xung quanh (tô đậm) để lát đá.",
            "a": r"Tính diện tích phần sân lát đá xung quanh hồ cá.",
            "b": r"Giá lát đá là $80\,000$ đồng mỗi mét vuông. Với kinh phí $38\,000\,000$ đồng, ban quản lí có đủ tiền lát đá không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích cả khuôn viên: $30 \times 20 = 600\,(\text{m}^2)$.",
                r"Diện tích hồ cá hình vuông: $10 \times 10 = 100\,(\text{m}^2)$.",
                r"Diện tích phần sân lát đá là: $600 - 100 = 500\,(\text{m}^2)$.",
                r"\textbf{b)} Số tiền lát đá là: $500 \times 80\,000 = 40\,000\,000$ (đồng).",
                r"Vì $40\,000\,000 > 38\,000\,000$ nên ban quản lí \textbf{không đủ tiền}.",
            ],
        },
    },
    # ============================== ĐỀ 06 (406) ==============================
    {
        "num": 6, "code": "406",
        "q1": {
            "a": r"Số $800\,000$ là số tròn trăm nghìn.",
            "b": r"Hai đường thẳng song song với nhau thì cắt nhau tại một điểm.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Giá trị của chữ số $5$ trong số $4\,258\,901$ là:",
            "opts": [r"$5\,000$", r"$50\,000$", r"$500\,000$", r"$5\,000\,000$"],
            "ans": 1,
        },
        "q3": {
            "q": r"Với $a = 2\,500$, $b = 1\,500$, $c = 4$, giá trị biểu thức $(a + b) \times c$ là:",
            "opts": [r"$8\,500$", r"$12\,000$", r"$16\,000$", r"$18\,000$"],
            "ans": 2,
        },
        "q4": {
            "a": r"$12\,\text{m}^2\,5\,\text{dm}^2 = \dotfill\,\text{dm}^2$",
            "b": r"$9\,000\,\text{kg} = \dotfill\,\text{tấn}$",
            "ans": (r"$1\,205$", r"$9$"),
        },
        "q5": {
            "a": r"$64 \times 1\,000 = \dotfill$",
            "b": r"$540\,000 : 1\,000 = \dotfill$",
            "ans": (r"$64\,000$", r"$540$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được viết theo thứ tự từ bé đến lớn?",
            "opts": [
                r"$238\,490;\; 238\,940;\; 283\,049;\; 283\,409$",
                r"$238\,940;\; 238\,490;\; 283\,049;\; 283\,409$",
                r"$283\,409;\; 283\,049;\; 238\,940;\; 238\,490$",
                r"$238\,490;\; 283\,049;\; 238\,940;\; 283\,409$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình thoi}.",
            "grid": (8, 4),
            "given": [((1, 2), (4, 3)), ((4, 3), (7, 2))],
            "add": [((1, 2), (4, 1)), ((4, 1), (7, 2))],
            "sol_desc": r"Nối $(1;2)$ với $(4;1)$ và nối $(4;1)$ với $(7;2)$ đối xứng qua đường ngang $y=2$.",
        },
        "q8": {
            "q": r"Một cửa hàng buổi sáng bán được $2\,\text{tạ}\,50\,\text{kg}$ gạo, buổi chiều bán được nhiều hơn buổi sáng $70\,\text{kg}$. Cả hai buổi bán được:",
            "opts": [r"$500\,\text{kg}$", r"$570\,\text{kg}$", r"$520\,\text{kg}$", r"$640\,\text{kg}$"],
            "ans": 1,
        },
        "q9": {
            "a": ("564928 + 278395", r"$564\,928 + 278\,395$", r"$843\,323$"),
            "b": ("854120 - 379654", r"$854\,120 - 379\,654$", r"$474\,466$"),
            "c": ("11937 * 8", r"$11\,937 \times 8$", r"$95\,496$"),
            "d": ("64876 // 7", r"$64\,876 : 7$", r"$9\,268$"),
        },
        "q10": {
            "a_expr": r"$6\,180 + 2\,750 + 3\,820 + 7\,250$",
            "a_sol": r"$(6\,180 + 3\,820) + (2\,750 + 7\,250) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$82 \times 54 + 82 \times 46$",
            "b_sol": r"$82 \times (54 + 46) = 82 \times 100 = 8\,200$",
            "a_val": 20000, "b_val": 8200,
        },
        "q11": {
            "stem": r"Một tấm gỗ hình chữ nhật có chiều dài $60\,\text{dm}$, chiều rộng $20\,\text{dm}$ (như hình vẽ).",
            "a": r"Tính diện tích tấm gỗ đó theo đơn vị $\text{dm}^2$ rồi đổi sang $\text{m}^2$.",
            "b": r"Bác thợ mộc cưa bỏ ở một đầu một hình chữ nhật rộng $9\,\text{dm}$ (chiều còn lại $20\,\text{dm}$). Tính diện tích phần gỗ còn lại.",
            "sol": [
                r"\textbf{a)} Diện tích tấm gỗ là: $60 \times 20 = 1\,200\,(\text{dm}^2) = 12\,\text{m}^2$.",
                r"\textbf{b)} Diện tích phần gỗ cưa bỏ là: $9 \times 20 = 180\,(\text{dm}^2)$.",
                r"Diện tích phần gỗ còn lại là: $1\,200 - 180 = 1\,020\,(\text{dm}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một sân khấu hình bậc thang gồm $3$ bậc liền nhau như hình vẽ bên; mỗi bậc đều rộng $10\,\text{m}$, chiều cao lần lượt là $6\,\text{m}$, $12\,\text{m}$ và $18\,\text{m}$.",
            "a": r"Tính tổng diện tích sân khấu hình bậc thang đó.",
            "b": r"Chi phí đổ bê tông là $70\,000$ đồng mỗi mét vuông. Với ngân sách $25\,000\,000$ đồng, đơn vị thi công có đủ tiền không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích $3$ bậc lần lượt là: $10 \times 6 = 60\,(\text{m}^2)$; $10 \times 12 = 120\,(\text{m}^2)$; $10 \times 18 = 180\,(\text{m}^2)$.",
                r"Tổng diện tích sân khấu: $60 + 120 + 180 = 360\,(\text{m}^2)$.",
                r"\textbf{b)} Tổng số tiền đổ bê tông: $360 \times 70\,000 = 25\,200\,000$ (đồng).",
                r"Vì $25\,200\,000 > 25\,000\,000$ nên \textbf{không đủ tiền}.",
            ],
        },
    },
    # ============================== ĐỀ 07 (407) ==============================
    {
        "num": 7, "code": "407",
        "q1": {
            "a": r"Góc nhọn bé hơn góc vuông và góc tù lớn hơn góc vuông.",
            "b": r"Mọi hình chữ nhật đều có bốn cạnh bằng nhau.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Số $6\,080\,405$ đọc là:",
            "opts": [
                r"Sáu triệu tám trăm nghìn bốn trăm linh năm",
                r"Sáu triệu không trăm tám mươi nghìn bốn trăm linh năm",
                r"Sáu trăm linh tám nghìn bốn trăm linh năm",
                r"Sáu triệu không trăm linh tám nghìn bốn trăm linh năm",
            ],
            "ans": 1,
            "two_col": True,
        },
        "q3": {
            "q": r"Làm tròn số $452\,890$ đến hàng trăm nghìn ta được số:",
            "opts": [r"$400\,000$", r"$450\,000$", r"$500\,000$", r"$460\,000$"],
            "ans": 2,
        },
        "q4": {
            "a": r"$2\,\text{tấn}\,45\,\text{kg} = \dotfill\,\text{kg}$",
            "b": r"$6\,\text{m}^2\,70\,\text{dm}^2 = \dotfill\,\text{dm}^2$",
            "ans": (r"$2\,045$", r"$670$"),
        },
        "q5": {
            "a": r"$905 \times 10 = \dotfill$",
            "b": r"$380\,000 : 100 = \dotfill$",
            "ans": (r"$9\,050$", r"$3\,800$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được xếp theo thứ tự từ lớn đến bé?",
            "opts": [
                r"$476\,810;\; 476\,180;\; 467\,810;\; 467\,180$",
                r"$476\,180;\; 476\,810;\; 467\,810;\; 467\,180$",
                r"$467\,180;\; 467\,810;\; 476\,180;\; 476\,810$",
                r"$476\,810;\; 467\,810;\; 476\,180;\; 467\,180$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình bình hành}.",
            "grid": (7, 4),
            "given": [((2, 0), (5, 0)), ((2, 0), (1, 3))],
            "add": [((1, 3), (4, 3)), ((5, 0), (4, 3))],
            "sol_desc": r"Nối $(1;3)$ với $(4;3)$ (dài $3$ ô, song song đáy) và nối $(5;0)$ với $(4;3)$.",
        },
        "q8": {
            "q": r"Hai lớp 4A và 4B quyên góp được $240$ quyển vở. Lớp 4A góp nhiều hơn lớp 4B là $24$ quyển. Số vở lớp 4B góp là:",
            "opts": [r"$108$ quyển", r"$118$ quyển", r"$128$ quyển", r"$132$ quyển"],
            "ans": 0,
        },
        "q9": {
            "a": ("395847 + 467586", r"$395\,847 + 467\,586$", r"$863\,433$"),
            "b": ("741205 - 285648", r"$741\,205 - 285\,648$", r"$455\,557$"),
            "c": ("16345 * 5", r"$16\,345 \times 5$", r"$81\,725$"),
            "d": ("73548 // 6", r"$73\,548 : 6$", r"$12\,258$"),
        },
        "q10": {
            "a_expr": r"$1\,475 + 6\,320 + 8\,525 + 3\,680$",
            "a_sol": r"$(1\,475 + 8\,525) + (6\,320 + 3\,680) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$93 \times 126 - 93 \times 26$",
            "b_sol": r"$93 \times (126 - 26) = 93 \times 100 = 9\,300$",
            "a_val": 20000, "b_val": 9300,
        },
        "q11": {
            "stem": r"Một khu vườn hình chữ nhật có chu vi $160\,\text{m}$, chiều dài hơn chiều rộng $20\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích khu vườn đó. Biết cứ $1\,\text{m}^2$ thu hoạch được $4\,\text{kg}$ khoai, hỏi cả khu vườn thu hoạch được bao nhiêu tấn khoai?",
            "b": r"Người ta kéo dài chiều rộng về một phía để khu vườn trở thành hình vuông. Tính diện tích phần đất tăng thêm.",
            "sol": [
                r"\textbf{a)} Nửa chu vi: $160 : 2 = 80\,(\text{m})$. Dài: $(80+20):2 = 50\,(\text{m})$; Rộng: $30\,(\text{m})$.",
                r"Diện tích khu vườn: $50 \times 30 = 1\,500\,(\text{m}^2)$.",
                r"Sản lượng khoai: $1\,500 \times 4 = 6\,000\,(\text{kg}) = 6$ tấn.",
                r"\textbf{b)} Chiều rộng kéo dài thêm: $50 - 30 = 20\,(\text{m})$.",
                r"Diện tích phần đất tăng thêm: $50 \times 20 = 1\,000\,(\text{m}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một mảnh sân hình chữ nhật kích thước ngoài $30\,\text{m} \times 20\,\text{m}$, xung quanh làm lối đi lát gạch rộng đều $5\,\text{m}$ (phần tô đậm), ở giữa là bãi cỏ như hình vẽ.",
            "a": r"Tính diện tích phần lối đi lát gạch (phần tô đậm).",
            "b": r"Chi phí lát gạch là $90\,000$ đồng mỗi mét vuông. Với ngân sách $37\,000\,000$ đồng, nhà trường có đủ tiền lát gạch không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích cả mảnh sân: $30 \times 20 = 600\,(\text{m}^2)$.",
                r"Bãi cỏ ở giữa dài: $30 - 5 - 5 = 20\,(\text{m})$; rộng: $20 - 5 - 5 = 10\,(\text{m})$.",
                r"Diện tích bãi cỏ: $20 \times 10 = 200\,(\text{m}^2)$. Diện tích lối đi: $600 - 200 = 400\,(\text{m}^2)$.",
                r"\textbf{b)} Số tiền lát gạch: $400 \times 90\,000 = 36\,000\,000$ (đồng).",
                r"Vì $36\,000\,000 < 37\,000\,000$ nên nhà trường \textbf{đủ tiền} (dư $1\,000\,000$ đồng).",
            ],
        },
    },
    # ============================== ĐỀ 08 (408) ==============================
    {
        "num": 8, "code": "408",
        "q1": {
            "a": r"$1$ thế kỉ bằng $100$ năm.",
            "b": r"Số $7\,005\,200$ có chữ số $5$ nằm ở lớp triệu.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Số gồm $8$ triệu, $2$ trăm nghìn, $5$ chục nghìn và $9$ đơn vị viết là:",
            "opts": [r"$8\,250\,009$", r"$8\,205\,009$", r"$8\,025\,009$", r"$8\,250\,090$"],
            "ans": 0,
        },
        "q3": {
            "q": r"Lúc $6$ giờ đúng, kim giờ và kim phút của đồng hồ tạo thành góc nào?",
            "opts": [r"Góc nhọn", r"Góc vuông", r"Góc tù", r"Góc bẹt"],
            "ans": 3,
        },
        "q4": {
            "a": r"$5\,\text{tạ}\,8\,\text{kg} = \dotfill\,\text{kg}$",
            "b": r"$4\,\text{phút}\,10\,\text{giây} = \dotfill\,\text{giây}$",
            "ans": (r"$508$", r"$250$"),
        },
        "q5": {
            "a": r"$312 \times 100 = \dotfill$",
            "b": r"$890\,000 : 1\,000 = \dotfill$",
            "ans": (r"$31\,200$", r"$890$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được viết theo thứ tự từ bé đến lớn?",
            "opts": [
                r"$189\,320;\; 189\,230;\; 198\,230;\; 198\,320$",
                r"$189\,230;\; 189\,320;\; 198\,230;\; 198\,320$",
                r"$198\,320;\; 198\,230;\; 189\,320;\; 189\,230$",
                r"$189\,230;\; 198\,230;\; 189\,320;\; 198\,320$",
            ],
            "ans": 1,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình thoi}.",
            "grid": (6, 4),
            "given": [((5, 2), (3, 3)), ((5, 2), (3, 1))],
            "add": [((3, 3), (1, 2)), ((3, 1), (1, 2))],
            "sol_desc": r"Nối $(3;3)$ với $(1;2)$ và nối $(3;1)$ với $(1;2)$ đối xứng qua đường đứng $x=3$.",
        },
        "q8": {
            "q": r"Bác Hồ ra đi tìm đường cứu nước năm $1911$. Năm $1911$ thuộc thế kỉ nào?",
            "opts": [r"Thế kỉ XVIII", r"Thế kỉ XIX", r"Thế kỉ XX", r"Thế kỉ XXI"],
            "ans": 2,
        },
        "q9": {
            "a": ("468975 + 375468", r"$468\,975 + 375\,468$", r"$844\,443$"),
            "b": ("820341 - 456789", r"$820\,341 - 456\,789$", r"$363\,552$"),
            "c": ("10964 * 9", r"$10\,964 \times 9$", r"$98\,676$"),
            "d": ("95328 // 8", r"$95\,328 : 8$", r"$11\,916$"),
        },
        "q10": {
            "a_expr": r"$2\,840 + 5\,170 + 7\,160 + 4\,830$",
            "a_sol": r"$(2\,840 + 7\,160) + (5\,170 + 4\,830) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$46 \times 81 + 46 \times 19$",
            "b_sol": r"$46 \times (81 + 19) = 46 \times 100 = 4\,600$",
            "a_val": 20000, "b_val": 4600,
        },
        "q11": {
            "stem": r"Một bãi cỏ hình chữ nhật có chiều dài $45\,\text{m}$, chiều rộng $20\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích bãi cỏ đó theo đơn vị $\text{m}^2$ rồi đổi sang $\text{dm}^2$.",
            "b": r"Người ta mở rộng chiều rộng bãi cỏ thêm $6\,\text{m}$ và giữ nguyên chiều dài. Tính diện tích phần bãi cỏ tăng thêm.",
            "sol": [
                r"\textbf{a)} Diện tích bãi cỏ ban đầu là: $45 \times 20 = 900\,(\text{m}^2) = 90\,000\,\text{dm}^2$.",
                r"\textbf{b)} Diện tích phần bãi cỏ mở rộng thêm là: $45 \times 6 = 270\,(\text{m}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Hai khu vườn ghép liền kề nhau như hình vẽ bên: Khu A là hình chữ nhật $30\,\text{m} \times 15\,\text{m}$, Khu B là hình vuông cạnh $20\,\text{m}$.",
            "a": r"Tính tổng diện tích cả hai khu vườn A và B.",
            "b": r"Người ta mua thảm cỏ phủ kín cả hai khu vườn với giá $40\,000$ đồng mỗi mét vuông. Với ngân sách $35\,000\,000$ đồng thì có đủ tiền mua cỏ không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích khu A: $30 \times 15 = 450\,(\text{m}^2)$. Diện tích khu B: $20 \times 20 = 400\,(\text{m}^2)$.",
                r"Tổng diện tích hai khu vườn: $450 + 400 = 850\,(\text{m}^2)$.",
                r"\textbf{b)} Tổng số tiền mua cỏ: $850 \times 40\,000 = 34\,000\,000$ (đồng).",
                r"Vì $34\,000\,000 < 35\,000\,000$ nên \textbf{đủ tiền} (dư $1\,000\,000$ đồng).",
            ],
        },
    },
    # ============================== ĐỀ 09 (409) ==============================
    {
        "num": 9, "code": "409",
        "q1": {
            "a": r"Số chẵn là các số có chữ số tận cùng là $0;\; 2;\; 4;\; 6;\; 8$.",
            "b": r"Hình thoi chỉ có một cặp cạnh đối diện song song.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Giá trị của chữ số $3$ trong số $3\,945\,012$ là:",
            "opts": [r"$30\,000$", r"$300\,000$", r"$3\,000\,000$", r"$30\,000\,000$"],
            "ans": 2,
        },
        "q3": {
            "q": r"Làm tròn số $329\,640$ đến hàng trăm nghìn ta được số:",
            "opts": [r"$300\,000$", r"$330\,000$", r"$400\,000$", r"$320\,000$"],
            "ans": 0,
        },
        "q4": {
            "a": r"$4\,\text{tấn}\,7\,\text{yến} = \dotfill\,\text{kg}$",
            "b": r"$7\,\text{dm}^2\,35\,\text{cm}^2 = \dotfill\,\text{cm}^2$",
            "ans": (r"$4\,070$", r"$735$"),
        },
        "q5": {
            "a": r"$85 \times 1\,000 = \dotfill$",
            "b": r"$56\,000 : 100 = \dotfill$",
            "ans": (r"$85\,000$", r"$560$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được xếp theo thứ tự từ lớn đến bé?",
            "opts": [
                r"$854\,209;\; 854\,029;\; 845\,920;\; 845\,290$",
                r"$854\,029;\; 854\,209;\; 845\,920;\; 845\,290$",
                r"$845\,290;\; 845\,920;\; 854\,029;\; 854\,209$",
                r"$854\,209;\; 845\,920;\; 854\,029;\; 845\,290$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình bình hành}.",
            "grid": (6, 4),
            "given": [((1, 0), (1, 3)), ((1, 0), (4, 1))],
            "add": [((1, 3), (4, 4)), ((4, 1), (4, 4))],
            "sol_desc": r"Nối $(1;3)$ với $(4;4)$ và nối $(4;1)$ với $(4;4)$ (dài $3$ ô, thẳng đứng song song).",
        },
        "q8": {
            "q": r"Một ô tô đi từ A lúc $7$ giờ $15$ phút và đến B lúc $9$ giờ $15$ phút. Quãng đường AB dài $120\,\text{km}$. Trung bình mỗi giờ ô tô đi được:",
            "opts": [r"$50\,\text{km}$", r"$55\,\text{km}$", r"$60\,\text{km}$", r"$65\,\text{km}$"],
            "ans": 2,
        },
        "q9": {
            "a": ("547689 + 298546", r"$547\,689 + 298\,546$", r"$846\,235$"),
            "b": ("910530 - 468754", r"$910\,530 - 468\,754$", r"$441\,776$"),
            "c": ("14732 * 6", r"$14\,732 \times 6$", r"$88\,392$"),
            "d": ("86751 // 7", r"$86\,751 : 7$", r"$12\,393$"),
        },
        "q10": {
            "a_expr": r"$3\,125 + 4\,590 + 6\,875 + 5\,410$",
            "a_sol": r"$(3\,125 + 6\,875) + (4\,590 + 5\,410) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$67 \times 159 - 67 \times 59$",
            "b_sol": r"$67 \times (159 - 59) = 67 \times 100 = 6\,700$",
            "a_val": 20000, "b_val": 6700,
        },
        "q11": {
            "stem": r"Một mảnh vườn hình chữ nhật có tổng chiều dài và chiều rộng là $90\,\text{m}$, chiều dài hơn chiều rộng $30\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích mảnh vườn đó theo đơn vị $\text{m}^2$ rồi đổi sang $\text{dm}^2$.",
            "b": r"Người ta cắt bớt chiều dài để phần còn lại là hình vuông có cạnh bằng chiều rộng. Tính diện tích phần đất đã cắt đi.",
            "sol": [
                r"\textbf{a)} Chiều dài: $(90 + 30) : 2 = 60\,(\text{m})$; Chiều rộng: $90 - 60 = 30\,(\text{m})$.",
                r"Diện tích mảnh vườn: $60 \times 30 = 1\,800\,(\text{m}^2) = 180\,000\,\text{dm}^2$.",
                r"\textbf{b)} Chiều dài phần cắt đi là: $60 - 30 = 30\,(\text{m})$.",
                r"Diện tích phần đất đã cắt đi là: $30 \times 30 = 900\,(\text{m}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một mảnh sân hình dấu cộng được tạo ra từ hình chữ nhật lớn $30\,\text{m} \times 20\,\text{m}$ cắt bỏ $4$ góc là $4$ hình vuông bằng nhau cạnh $5\,\text{m}$ (như hình vẽ).",
            "a": r"Tính diện tích mảnh sân hình dấu cộng đó.",
            "b": r"Giá lát gạch hoa là $70\,000$ đồng mỗi mét vuông. Với ngân sách $34\,000\,000$ đồng, gia đình có đủ tiền lát gạch không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích hình chữ nhật lớn: $30 \times 20 = 600\,(\text{m}^2)$.",
                r"Diện tích $4$ góc vuông cắt bỏ: $4 \times (5 \times 5) = 100\,(\text{m}^2)$.",
                r"Diện tích mảnh sân là: $600 - 100 = 500\,(\text{m}^2)$.",
                r"\textbf{b)} Số tiền lát gạch là: $500 \times 70\,000 = 35\,000\,000$ (đồng).",
                r"Vì $35\,000\,000 > 34\,000\,000$ nên gia đình \textbf{không đủ tiền}.",
            ],
        },
    },
    # ============================== ĐỀ 10 (410) ==============================
    {
        "num": 10, "code": "410",
        "q1": {
            "a": r"Hai đường thẳng song song với nhau không bao giờ cắt nhau.",
            "b": r"Góc có số đo bằng $60^\circ$ là góc tù.",
            "ans": ("Đ", "S"),
        },
        "q2": {
            "q": r"Số gồm $5$ triệu, $6$ trăm nghìn, $3$ nghìn và $7$ đơn vị viết là:",
            "opts": [r"$5\,630\,007$", r"$5\,603\,007$", r"$5\,063\,007$", r"$5\,603\,070$"],
            "ans": 1,
        },
        "q3": {
            "q": r"Giá trị biểu thức $20\,000 - a \times 4$ với $a = 3\,500$ là:",
            "opts": [r"$6\,000$", r"$7\,000$", r"$14\,000$", r"$16\,500$"],
            "ans": 0,
        },
        "q4": {
            "a": r"$15\,\text{m}^2\,4\,\text{dm}^2 = \dotfill\,\text{dm}^2$",
            "b": r"$3\,\text{thế kỉ}\,50\,\text{năm} = \dotfill\,\text{năm}$",
            "ans": (r"$1\,504$", r"$350$"),
        },
        "q5": {
            "a": r"$470 \times 100 = \dotfill$",
            "b": r"$720\,000 : 1\,000 = \dotfill$",
            "ans": (r"$47\,000$", r"$720$"),
        },
        "q6": {
            "q": r"Dãy số nào dưới đây được viết theo thứ tự từ bé đến lớn?",
            "opts": [
                r"$704\,590;\; 704\,950;\; 740\,059;\; 740\,509$",
                r"$704\,950;\; 704\,590;\; 740\,059;\; 740\,509$",
                r"$740\,509;\; 740\,059;\; 704\,950;\; 704\,590$",
                r"$704\,590;\; 740\,059;\; 704\,950;\; 740\,509$",
            ],
            "ans": 0,
        },
        "q7": {
            "q": r"Vẽ thêm $2$ đoạn thẳng trên lưới ô vuông bên cạnh để được một \textbf{hình thoi}.",
            "grid": (6, 4),
            "given": [((2, 2), (3, 4)), ((4, 2), (3, 4))],
            "add": [((2, 2), (3, 0)), ((4, 2), (3, 0))],
            "sol_desc": r"Nối $(2;2)$ với $(3;0)$ và nối $(4;2)$ với $(3;0)$ đối xứng qua đường ngang $y=2$.",
        },
        "q8": {
            "q": r"Một kho chứa $6\,\text{tấn}$ đường. Người ta lấy ra $1\,\text{tấn}\,500\,\text{kg}$ để bán. Trong kho còn lại số đường là:",
            "opts": [r"$4\,500\,\text{kg}$", r"$5\,500\,\text{kg}$", r"$4\,000\,\text{kg}$", r"$4\,050\,\text{kg}$"],
            "ans": 0,
        },
        "q9": {
            "a": ("638475 + 285769", r"$638\,475 + 285\,769$", r"$924\,244$"),
            "b": ("872410 - 396854", r"$872\,410 - 396\,854$", r"$475\,556$"),
            "c": ("12865 * 7", r"$12\,865 \times 7$", r"$90\,055$"),
            "d": ("94672 // 8", r"$94\,672 : 8$", r"$11\,834$"),
        },
        "q10": {
            "a_expr": r"$4\,265 + 3\,180 + 5\,735 + 6\,820$",
            "a_sol": r"$(4\,265 + 5\,735) + (3\,180 + 6\,820) = 10\,000 + 10\,000 = 20\,000$",
            "b_expr": r"$54 \times 68 + 54 \times 32$",
            "b_sol": r"$54 \times (68 + 32) = 54 \times 100 = 5\,400$",
            "a_val": 20000, "b_val": 5400,
        },
        "q11": {
            "stem": r"Một tấm kính hình chữ nhật có chiều dài $80\,\text{cm}$, chiều rộng $30\,\text{cm}$ (như hình vẽ).",
            "a": r"Tính diện tích tấm kính đó theo đơn vị $\text{cm}^2$ rồi đổi sang $\text{dm}^2$.",
            "b": r"Người ta ghép thêm vào chiều rộng một dải kính rộng $7\,\text{cm}$ dọc theo chiều dài $80\,\text{cm}$. Tính diện tích phần kính ghép thêm.",
            "sol": [
                r"\textbf{a)} Diện tích tấm kính ban đầu là: $80 \times 30 = 2\,400\,(\text{cm}^2) = 24\,\text{dm}^2$.",
                r"\textbf{b)} Diện tích phần kính ghép thêm là: $80 \times 7 = 560\,(\text{cm}^2)$.",
            ],
        },
        "q12": {
            "stem": r"Một sân thể thao gồm phần giữa là hình chữ nhật $30\,\text{m} \times 20\,\text{m}$, hai bên trái và phải mỗi bên ghép thêm một sân phụ hình vuông cạnh $10\,\text{m}$ (như hình vẽ).",
            "a": r"Tính tổng diện tích sân thể thao đó.",
            "b": r"Chi phí trải thảm cao su là $60\,000$ đồng mỗi mét vuông. Với ngân sách $45\,000\,000$ đồng, ban tổ chức có đủ tiền trải thảm không? Vì sao?",
            "sol": [
                r"\textbf{a)} Diện tích sân giữa: $30 \times 20 = 600\,(\text{m}^2)$.",
                r"Diện tích $2$ sân phụ hình vuông: $2 \times (10 \times 10) = 200\,(\text{m}^2)$.",
                r"Tổng diện tích sân thể thao: $600 + 200 = 800\,(\text{m}^2)$.",
                r"\textbf{b)} Số tiền trải thảm: $800 \times 60\,000 = 48\,000\,000$ (đồng).",
                r"Vì $48\,000\,000 > 45\,000\,000$ nên ban tổ chức \textbf{không đủ tiền}.",
            ],
        },
    },
]
