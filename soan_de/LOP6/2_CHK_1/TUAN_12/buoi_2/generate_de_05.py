import json
import os
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

data_05 = {
    "base_filename": "Phieu_Kiem_Tra_Tuan_12_Buoi_02_Ma05",
    "title_p1": "PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 6 - TUẦN 12 - BUỔI 2",
    "title_p2": "TOÁN 6 - TUẦN 12 - BUỔI 2",
    "code": "05",
    "short": [
        ["Tính: $(-8) \\cdot 9 =$", "-72"],
        ["Tính: $(-14) \\cdot (-5) =$", "70"],
        ["Tính giá trị: $(-2)^3 =$", "-8"],
        ["Tính nhanh: $24 \\cdot (-7) + 24 \\cdot (-3) =$", "-240"],
        ["Tích của 7 số nguyên âm và 2 số nguyên dương mang dấu gì?", "Âm"],
        ["Điền dấu thích hợp ($<, >, =$): $(-17) \\cdot 5 \\dots 0$", "<"],
        ["Số trục đối xứng của hình vuông là:", "4"],
        ["Hình nào có tâm đối xứng: Tam giác đều hay Hình thoi?", "Hình thoi"],
        ["Hình thoi có hai đường chéo $14\\text{ cm}$ và $8\\text{ cm}$. Diện tích là:", "56\\text{ cm}^2"],
        ["Nhiệt độ $5^\\circ\\text{C}$, giảm $4^\\circ\\text{C}$/giờ. Sau 4 giờ nhiệt độ là:", "-11^\\circ\\text{C}"]
    ],
    "q11": {
        "a": "(-14) \\cdot 5 + (-30)",
        "b": "(-25) \\cdot 58 \\cdot (-4)",
        "c": "43 \\cdot (-56) + 43 \\cdot (-44)",
        "d": "155 \\cdot (-36) + (-155) \\cdot 64",
        "e": "(-2)^3 \\cdot 7 - (-3)^2 \\cdot 5",
        "f": "(-45) \\cdot 73 + (-45) \\cdot 28 + 45"
    },
    "q12": {
        "a": "8x = -64",
        "b": "5x + 35 = -15",
        "c": "(x - 8)(x + 6) = 0",
        "d": "Cho $x \\in \\mathbb{Z}$ và $-7 \\le x \\le 2$. Tính tích của tất cả các số nguyên $x$."
    },
    "q13": {
        "de": "Một cửa hàng thể thao nhập về 100 chiếc áo bóng đá. Trong tháng đầu: Đợt 1 bán được 65 chiếc áo, mỗi chiếc lãi $40$ nghìn đồng (ghi $+40$). Đợt 2 thanh lý nốt 35 chiếc áo còn lại, mỗi chiếc chịu lỗ $20$ nghìn đồng (ghi $-20$).",
        "a": "Tính tổng số tiền lãi cửa hàng thu được từ đợt bán hàng đầu tiên.",
        "b": "Tính tổng lợi nhuận của cửa hàng sau cả hai đợt và cho biết cửa hàng lãi hay lỗ bao nhiêu."
    },
    "q14": {
        "de": "Tìm tất cả các số nguyên $x$ để phân số $A = \\dfrac{5}{x - 4}$ nhận giá trị là một số nguyên."
    }
}

def format_math(expr):
    expr = expr.strip()
    if expr.startswith('$') and expr.endswith('$'):
        return expr
    return f"${expr}$"

def build_tex(data, ob11=7, vsa="0.25mm", ob12_ab=5, ob12_cd=6, dk13=10, dk14=8):
    t_p1 = data["title_p1"]
    t_p2 = data["title_p2"]
    c = data["code"]
    cd = data
    
    preamble = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{tabularx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=0.6cm, bottom=0.6cm, left=0.6cm, right=0.6cm]{geometry}
\usepackage[dethi]{ex_test}

\SAOPTN{widthSA=2.8,heightSA=0.62}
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

% Định nghĩa ô bài tập tự luận trong bảng
\newcommand{\oBaiTap}[3][6]{%
  \vspace{1.0mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}

\begin{document}
\pagestyle{empty}
'''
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

\\vspace{{1.0mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|p{{3.2cm}}|X|}}
\\hline
\\centering\\textbf{{Điểm số}} & \\centering\\textbf{{Lời nhận xét của thầy cô}} \\tabularnewline
\\rule{{0pt}}{{1.8cm}} & \\\\
\\hline
\\end{{tabularx}}

\\vspace{{1.0mm}}
'''
    for i, q in enumerate(cd["short"], 1):
        p1 += f"\\noindent\\textbf{{Câu {i} (0,25 điểm).}} {q[0]} \\shortans{{{q[1]}}}\\par\\vspace{{{vsa}}}\n"
    
    p1 += f'''
\\vspace{{0.3mm}}
\\noindent\\textbf{{Câu 11 (3,0 điểm). Thực hiện phép tính (hợp lý nếu có thể):}}
\\vspace{{0.4mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|X|}}
\\hline
\\oBaiTap[{ob11}]{{a)}}{{{format_math(cd["q11"]["a"])}}} & \\oBaiTap[{ob11}]{{b)}}{{{format_math(cd["q11"]["b"])}}} \\\\
\\hline
\\oBaiTap[{ob11}]{{c)}}{{{format_math(cd["q11"]["c"])}}} & \\oBaiTap[{ob11}]{{d)}}{{{format_math(cd["q11"]["d"])}}} \\\\
\\hline
\\oBaiTap[{ob11}]{{e)}}{{{format_math(cd["q11"]["e"])}}} & \\oBaiTap[{ob11}]{{f)}}{{{format_math(cd["q11"]["f"])}}} \\\\
\\hline
\\end{{tabularx}}
\\newpage
'''
    # --- TRANG 2 ---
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

\\noindent\\textbf{{Câu 12 (2,0 điểm). Tìm số nguyên $x$, biết:}}
\\vspace{{0.5mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|X|}}
\\hline
\\oBaiTap[{ob12_ab}]{{a)}}{{{format_math(cd["q12"]["a"])}}} & \\oBaiTap[{ob12_ab}]{{b)}}{{{format_math(cd["q12"]["b"])}}} \\\\
\\hline
\\oBaiTap[{ob12_cd}]{{c)}}{{{format_math(cd["q12"]["c"])}}} & \\oBaiTap[{ob12_cd}]{{d)}}{{{cd["q12"]["d"]}}} \\\\
\\hline
\\end{{tabularx}}

\\vspace{{1.2mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|}}
\\hline
\\vspace{{0.4mm}}
\\textbf{{Câu 13 (2,0 điểm).}} {cd["q13"]["de"]}\\par\\vspace{{0.3mm}}
\\textbf{{a) (1,0 điểm)}} {cd["q13"]["a"]}\\par\\vspace{{0.3mm}}
\\textbf{{b) (1,0 điểm)}} {cd["q13"]["b"]}\\par
\\vspace{{0.4mm}}
\\noindent\\textit{{Bài giải:}}\\dongke{{{dk13}}}
\\\\ \\hline
\\end{{tabularx}}

\\vspace{{1.2mm}}

\\noindent
\\begin{{tabularx}}{{\\linewidth}}{{|X|}}
\\hline
\\vspace{{0.4mm}}
\\textbf{{Câu 14 (0,5 điểm).}} {cd["q14"]["de"]}\\par
\\vspace{{0.4mm}}
\\noindent\\textit{{Bài giải:}}\\dongke{{{dk14}}}
\\\\ \\hline
\\end{{tabularx}}
\\end{{document}}
'''
    return preamble + p1 + p2

def check_pdf_margins(pdf_path):
    doc = pymupdf.open(pdf_path)
    margins = []
    for i, page in enumerate(doc):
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

def write_dap_an_md():
    md_content = '''# ĐÁP ÁN & THANG ĐIỂM CHI TIẾT - MÃ ĐỀ 05
## PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 6 - TUẦN 12 - BUỔI 02
### CHỦ ĐỀ: BÀI 16: PHÉP NHÂN HAI SỐ NGUYÊN & TÍNH CHẤT CỦA PHÉP NHÂN
### (Bản chuyên dụng dành cho Thầy Cô giảng dạy & chữa bài trực quan)
### Đơn vị biên soạn: Lớp Toán Thầy Lĩnh (loptoanthaylinh.vn)

---

## 📋 PHẦN I. ĐÁP ÁN 10 CÂU TRẢ LỜI NGẮN (2,5 ĐIỂM - MỖI CÂU 0,25 ĐIỂM)

| Câu | Nội dung câu hỏi kiểm tra | Đáp án chính xác | Điểm |
| :---: | :--- | :---: | :---: |
| **Câu 1** | Tính: $(-8) \\cdot 9 =$ | $\\mathbf{-72}$ | $0{,}25$ đ |
| **Câu 2** | Tính: $(-14) \\cdot (-5) =$ | $\\mathbf{70}$ | $0{,}25$ đ |
| **Câu 3** | Tính giá trị: $(-2)^3 =$ | $\\mathbf{-8}$ | $0{,}25$ đ |
| **Câu 4** | Tính nhanh: $24 \\cdot (-7) + 24 \\cdot (-3) =$ | $\\mathbf{-240}$ | $0{,}25$ đ |
| **Câu 5** | Tích của 7 số nguyên âm và 2 số nguyên dương mang dấu gì? | $\\mathbf{\\text{Âm}}$ | $0{,}25$ đ |
| **Câu 6** | Điền dấu thích hợp ($<, >, =$): $(-17) \\cdot 5 \\dots 0$ | $\\mathbf{<}$ | $0{,}25$ đ |
| **Câu 7** | Số trục đối xứng của hình vuông là: | $\\mathbf{4}$ | $0{,}25$ đ |
| **Câu 8** | Hình nào có tâm đối xứng: Tam giác đều hay Hình thoi? | $\\mathbf{\\text{Hình thoi}}$ | $0{,}25$ đ |
| **Câu 9** | Hình thoi có hai đường chéo $14\\text{ cm}$ và $8\\text{ cm}$. Diện tích là: | $\\mathbf{56\\text{ cm}^2}$ | $0{,}25$ đ |
| **Câu 10** | Nhiệt độ $5^\\circ\\text{C}$, giảm $4^\\circ\\text{C}$/giờ. Sau 4 giờ nhiệt độ là: | $\\mathbf{-11^\\circ\\text{C}}$ | $0{,}25$ đ |

---

## 📝 PHẦN II. BAREM ĐIỂM VÀ LỜI GIẢI CHI TIẾT PHẦN TỰ LUẬN (7,5 ĐIỂM)

### Câu 11 (3,0 điểm). Thực hiện phép tính (hợp lý nếu có thể)

* **a) (0,5 điểm)** $(-14) \\cdot 5 + (-30)$
  * $= -70 + (-30)$ *(0,25 đ)*
  * $= -100$ *(0,25 đ)*

* **b) (0,5 điểm)** $(-25) \\cdot 58 \\cdot (-4)$
  * $= [(-25) \\cdot (-4)] \\cdot 58$ *(0,25 đ)*
  * $= 100 \\cdot 58 = 5800$ *(0,25 đ)*

* **c) (0,5 điểm)** $43 \\cdot (-56) + 43 \\cdot (-44)$
  * $= 43 \\cdot [(-56) + (-44)]$ *(0,25 đ)*
  * $= 43 \\cdot (-100) = -4300$ *(0,25 đ)*

* **d) (0,5 điểm)** $155 \\cdot (-36) + (-155) \\cdot 64$
  * $= 155 \\cdot (-36) + 155 \\cdot (-64)$ *(0,25 đ)*
  * $= 155 \\cdot [(-36) + (-64)] = 155 \\cdot (-100) = -15500$ *(0,25 đ)*

* **e) (0,5 điểm)** $(-2)^3 \\cdot 7 - (-3)^2 \\cdot 5$
  * $= (-8) \\cdot 7 - 9 \\cdot 5$ *(0,25 đ)*
  * $= -56 - 45 = -101$ *(0,25 đ)*

* **f) (0,5 điểm)** $(-45) \\cdot 73 + (-45) \\cdot 28 + 45$
  * $= (-45) \\cdot 73 + (-45) \\cdot 28 - (-45) \\cdot 1$ *(0,25 đ)*
  * $= (-45) \\cdot (73 + 28 - 1) = (-45) \\cdot 100 = -4500$ *(0,25 đ)*

---

### Câu 12 (2,0 điểm). Tìm số nguyên $x$, biết:

* **a) (0,5 điểm)** $8x = -64$
  * $x = (-64) : 8$
  * $x = -8$. Vậy $x = -8$. *(0,5 đ)*

* **b) (0,5 điểm)** $5x + 35 = -15$
  * $5x = -15 - 35$
  * $5x = -50$ *(0,25 đ)*
  * $x = (-50) : 5 = -10$. Vậy $x = -10$. *(0,25 đ)*

* **c) (0,5 điểm)** $(x - 8)(x + 6) = 0$
  * $\\Rightarrow x - 8 = 0$ hoặc $x + 6 = 0$ *(0,25 đ)*
  * $\\Rightarrow x = 8$ hoặc $x = -6$.
  * Vậy $x \\in \\{8; -6\\}$. *(0,25 đ)*

* **d) (0,5 điểm)** Cho $x \\in \\mathbb{Z}$ và $-7 \\le x \\le 2$. Tính tích của tất cả các số nguyên $x$.
  * Các số nguyên $x$ thỏa mãn là: $x \\in \\{-7; -6; -5; -4; -3; -2; -1; 0; 1; 2\\}$. *(0,25 đ)*
  * Trong các số nguyên trên có chứa số $0$, do đó tích:
    $$T = (-7) \\cdot (-6) \\dots \\cdot (-1) \\cdot 0 \\cdot 1 \\cdot 2 = 0.$$
  * Vậy tích cần tìm bằng $0$. *(0,25 đ)*

---

### Câu 13 (2,0 điểm). Bài toán thực tế

* **a) (1,0 điểm)**
  * Tổng số tiền lãi cửa hàng thu được từ đợt bán hàng đầu tiên là:
    $$65 \\cdot 40 = 2600 \\text{ (nghìn đồng)} = 2.600.000 \\text{ đồng}.$$ *(1,0 đ)*

* **b) (1,0 điểm)**
  * Tổng lợi nhuận của cửa hàng sau cả hai đợt bán là:
    $$65 \\cdot 40 + 35 \\cdot (-20) = 2600 - 700 = 1900 \\text{ (nghìn đồng)} = 1.900.000 \\text{ đồng}.$$ *(0,75 đ)*
  * Vì $1.900.000 > 0$ nên sau cả hai đợt cửa hàng **lãi $1.900.000$ đồng** (hay $1900$ nghìn đồng). *(0,25 đ)*

---

### Câu 14 (0,5 điểm). Vận dụng cao - Phân số nhận giá trị nguyên

* Điều kiện: $x - 4 \\ne 0 \\iff x \\ne 4$ ($x \\in \\mathbb{Z}$). *(0,1 đ)*
* Để phân số $A = \\dfrac{5}{x - 4}$ nhận giá trị là một số nguyên thì $5$ phải chia hết cho $(x - 4)$, tức là:
  $$(x - 4) \\in \\text{Ư}(5) = \\{1; -1; 5; -5\\}.$$ *(0,15 đ)*
* Ta có bảng giá trị tương ứng:
  $$\\begin{array}{|c|c|c|c|c|}
  \\hline
  x - 4 & 1 & -1 & 5 & -5 \\\\
  \\hline
  x & 5 & 3 & 9 & -1 \\\\
  \\hline
  \\text{ĐK } (x \\ne 4) & \\text{TM} & \\text{TM} & \\text{TM} & \\text{TM} \\\\
  \\hline
  \\end{array}$$ *(0,15 đ)*
* Vậy các số nguyên $x$ thỏa mãn là $x \\in \\{-1; 3; 5; 9\\}$. *(0,1 đ)*
'''
    md_path = os.path.join(CUR_DIR, "DAP_AN_MA_05.md")
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
    print(f"Created {md_path}")

def main():
    base_name = data_05["base_filename"]
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")
    
    cfg = {"ob11": 7, "vsa": "0.25mm", "ob12_ab": 5, "ob12_cd": 6, "dk13": 10, "dk14": 8}
    print(f"Generating TeX for Ma 05 with config: {cfg}...")
    tex_content = build_tex(data_05, **cfg)
    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write(tex_content)
        
    cmd = ["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"]
    print("Compiling pdflatex (run 1)...")
    subprocess.run(cmd, cwd=CUR_DIR, capture_output=True)
    print("Compiling pdflatex (run 2)...")
    subprocess.run(cmd, cwd=CUR_DIR, capture_output=True)
    
    if not os.path.exists(pdf_path):
        print("Compilation error! Check log.")
        return
        
    reader = pypdf.PdfReader(pdf_path)
    num_pages = len(reader.pages)
    margins = check_pdf_margins(pdf_path)
    print(f"Total pages: {num_pages}")
    for idx, m in enumerate(margins):
        print(f"Page {idx+1:02d} (Mã 05 - Trang {idx+1}/2): bottom margin = {m:.2f} mm")
        
    # Render preview pngs
    doc = pymupdf.open(pdf_path)
    for p_no in range(num_pages):
        pix = doc[p_no].get_pixmap(dpi=150)
        out_img = os.path.join(CUR_DIR, f"page_{p_no+1}_ma05.png")
        pix.save(out_img)
        # copy to brain dir as well
        brain_img = os.path.join(BRAIN_DIR, f"page_{p_no+1}_ma05.png")
        pix.save(brain_img)
        print(f"Rendered {out_img} and {brain_img}")
    doc.close()
    
    write_dap_an_md()
    
    if num_pages == 2 and all(10.0 <= m <= 15.5 for m in margins):
        print(">>> SUCCESS: Exactly 2 pages and all margins within 10-15 mm! <<<")
    else:
        print("Review margin details above.")

if __name__ == "__main__":
    main()
