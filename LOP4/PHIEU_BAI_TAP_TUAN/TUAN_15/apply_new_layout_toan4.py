# -*- coding: utf-8 -*-
import os
import re
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
TEX_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4.tex")
PDF_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4.pdf")
MD_PATH = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM.md")

CODE_MAP = {
    "401": "1501",
    "402": "1502",
    "403": "1503",
    "404": "1504",
    "405": "1505",
    "406": "1506",
    "407": "1507",
}

O_MA_HS_MACRO = r'''
% 4 ô Mã HS chuẩn (TLTT | 14 | 05 | 2013)
\newcommand{\oMaHS}{%
  \begin{tikzpicture}[baseline=-0.35em]
    \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
    \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
    \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
    \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
  \end{tikzpicture}%
}
'''

def transform_tex(src_tex, dk1=5, dk2_r1=4, dk2_r2=5, dk4=10, dk5=8):
    # 1. Geometry + fancyhdr
    tex = src_tex.replace(
        r"\usepackage[top=0.45cm, bottom=0.45cm, left=0.8cm, right=0.8cm]{geometry}",
        r"\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{geometry}" + "\n" + r"\usepackage{fancyhdr}",
    )

    # 2. Insert \oMaHS before \begin{document} and set fancyhdr footer
    tex = tex.replace(
        r"\begin{document}" + "\n" + r"\pagestyle{empty}",
        O_MA_HS_MACRO + "\n" +
        r"\begin{document}" + "\n" +
        r"\pagestyle{fancy}" + "\n" +
        r"\fancyhf{}" + "\n" +
        r"\renewcommand{\headrulewidth}{0pt}" + "\n" +
        r"\renewcommand{\footrulewidth}{0pt}" + "\n" +
        r"\fancyfoot[C]{\small\textbf{TOÁN 4 - TUẦN 15}}",
    )

    # 3. Transform each code section 401..407 -> 1501..1507
    parts = re.split(r'(% =+\s*\n% =+ MÃ ĐỀ: \d+ =+\s*\n% =+)', tex)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        hdr = parts[i]
        old_code = re.search(r'MÃ ĐỀ:\s*(\d+)', hdr).group(1)
        new_code = CODE_MAP.get(old_code, old_code)
        body = parts[i + 1]

        new_hdr = hdr.replace(f"MÃ ĐỀ: {old_code}", f"MÃ ĐỀ: {new_code}")

        # Replace Trang 1 top header + Họ tên + Điểm số + Bảng đáp án TN block
        p1_block_pattern = re.compile(
            r'(% -------------------- TRANG 1: MẶT TRƯỚC --------------------\s*\n)'
            r'.*?'
            r'(?=\\noindent\\textbf\{\\large PHẦN I\. TRẮC NGHIỆM KHÁCH QUAN)',
            re.S,
        )
        new_p1_top = (
            r'\g<1>'
            r'\noindent' + '\n'
            r'\begin{tabularx}{\linewidth}{|X|c|c|}' + '\n'
            r'\hline' + '\n'
            rf'\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{new_code} - 1}} \\' + '\n'
            r'\hline' + '\n'
            r'\end{tabularx}' + '\n\n'
            r'\vspace{1.5mm}' + '\n\n'
            r'\noindent' + '\n'
            r'\begin{tabularx}{\linewidth}{|p{3.2cm}|X|}' + '\n'
            r'\hline' + '\n'
            r'\centering\textbf{Điểm số} & \centering\textbf{Lời nhận xét của thầy cô} \tabularnewline' + '\n'
            r'\rule{0pt}{1.8cm} & \tabularnewline' + '\n'
            r'\hline' + '\n'
            r'\end{tabularx}' + '\n\n'
            r'\vspace{1.5mm}' + '\n\n'
        )
        body, n_sub = p1_block_pattern.subn(lambda m: m.group(1) + new_p1_top.replace(r'\g<1>', ''), body, count=1)
        assert n_sub == 1, f"Failed to replace Page 1 header in code {old_code}"

        # Replace Bài 1 \oDatTinh[4] -> \oDatTinh[dk1]
        m_b1 = re.search(r'(\\noindent\\textbf\{Bài 1.*?\\end\{tabularx\})', body, re.S)
        assert m_b1, f"Bai 1 not found in {old_code}"
        new_b1 = re.sub(r'\\oDatTinh\[\d+\]', f'\\\\oDatTinh[{dk1}]', m_b1.group(1))
        body = body[:m_b1.start()] + new_b1 + body[m_b1.end():]

        # Replace Trang 2 top header
        p2_hdr_pattern = re.compile(
            r'(% -------------------- TRANG 2: MẶT SAU --------------------\s*\n)'
            r'\\noindent\s*\n\\begin\{tabularx\}\{\\linewidth\}\{\|X\|c\|\}\s*\n\\hline\s*\n.*?\\hline\s*\n\\end\{tabularx\}',
            re.S,
        )
        new_p2_hdr = (
            r'\noindent' + '\n'
            r'\begin{tabularx}{\linewidth}{|X|c|c|}' + '\n'
            r'\hline' + '\n'
            rf'\rule[-4.2mm]{{0pt}}{{11.4mm}}\textbf{{Họ \& Tên:}} & \textbf{{Mã HS:}}\;\oMaHS & \textbf{{{new_code} - 2}} \\' + '\n'
            r'\hline' + '\n'
            r'\end{tabularx}'
        )
        body, n_sub2 = p2_hdr_pattern.subn(lambda m: m.group(1) + new_p2_hdr, body, count=1)
        assert n_sub2 == 1, f"Failed to replace Page 2 header in code {old_code}"

        # Update Bài 2: Row 1 (a, b, c) -> dk2_r1; Row 2 (d, e, f) -> dk2_r2
        m_b2 = re.search(r'(% BÀI 2:.*?\\end\{tabularx\})', body, re.S)
        assert m_b2, f"Bai 2 not found in {old_code}"
        b2_txt = m_b2.group(1)
        b2_txt = re.sub(r'\\oDatTinh\[\d+\](\{[abc]\)\})', rf'\\oDatTinh[{dk2_r1}]\1', b2_txt)
        b2_txt = re.sub(r'\\oDatTinh\[\d+\](\{[def]\)\})', rf'\\oDatTinh[{dk2_r2}]\1', b2_txt)
        body = body[:m_b2.start()] + b2_txt + body[m_b2.end():]

        # Update Bài 4 & Bài 5 line counts
        body = re.sub(r'(% BÀI 4:.*?\\dongke\{)\d+(\})', rf'\g<1>{dk4}\g<2>', body, flags=re.S)
        body = re.sub(r'(% BÀI 5:.*?\\dongke\{)\d+(\})', rf'\g<1>{dk5}\g<2>', body, flags=re.S)

        out.append(new_hdr)
        out.append(body)

    return "".join(out)

def measure_body_margins(pdf_path):
    """Measure bottom margin of main body (excluding the centered footer at bottom ~10mm)."""
    doc = pymupdf.open(pdf_path)
    total = len(doc)
    body_margins = []
    for idx, page in enumerate(doc):
        pix = page.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        gray = np.mean(img, axis=2) if pix.n >= 3 else img[:, :, 0]
        # Exclude bottom 12 mm where footer "TOÁN 4 - TUẦN 15" lives
        footer_cut = pix.h - int((12.0 / 25.4) * 150)
        ys = np.where(gray[:footer_cut, :] < 250)[0]
        m = ((pix.h - ys[-1]) / 150.0) * 25.4 if len(ys) else 0.0
        body_margins.append(m)
    if total >= 2:
        doc[0].get_pixmap(dpi=150).save(os.path.join(CUR_DIR, "page_1.png"))
        doc[1].get_pixmap(dpi=150).save(os.path.join(CUR_DIR, "page_2.png"))
    doc.close()
    return total, body_margins

def update_md_codes():
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md = f.read()
    for old_c, new_c in CODE_MAP.items():
        md = md.replace(f"Mã {old_c}", f"Mã {new_c}")
        md = md.replace(f"MÃ ĐỀ: {old_c}", f"MÃ ĐỀ: {new_c}")
        md = md.replace(f" {old_c} ", f" {new_c} ")
        md = md.replace(f" {old_c} (", f" {new_c} (")
        md = md.replace(f": {old_c} --", f": {new_c} --")
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write(md)
    print("Updated codes 401-407 -> 1501-1507 in DAP_AN_VA_THANG_DIEM.md")

def main():
    with open(TEX_PATH, "r", encoding="utf-8") as f:
        src_tex = f.read()

    # Keep backup of old layout before editing just during tuning
    bak_path = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4_pre_newlayout.tex.bak")
    if not os.path.exists(bak_path):
        with open(bak_path, "w", encoding="utf-8") as f:
            f.write(src_tex)
    else:
        with open(bak_path, "r", encoding="utf-8") as f:
            src_tex = f.read()

    cfg = dict(dk1=5, dk2_r1=4, dk2_r2=5, dk4=10, dk5=8)
    new_tex = transform_tex(src_tex, **cfg)
    with open(TEX_PATH, "w", encoding="utf-8") as f:
        f.write(new_tex)

    for pass_no in (1, 2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_15_Toan4.tex"],
            cwd=CUR_DIR, capture_output=True, text=True, errors="replace"
        )
        if pass_no == 2 and res.returncode != 0:
            print("pdflatex error:", res.stdout[-1200:])

    total, margins = measure_body_margins(PDF_PATH)
    print(f"Config {cfg} -> Total pages: {total} (Target: 14)")
    for i, m in enumerate(margins, 1):
        print(f"  Page {i:02d}: body bottom to paper edge = {m:.2f} mm (gap above ~10mm footer = {m - 10.0:.2f} mm)")

    for ext in (".aux", ".log"):
        p = os.path.join(CUR_DIR, f"Phieu_Bai_Tap_Tuan_15_Toan4{ext}")
        if os.path.exists(p):
            os.remove(p)

if __name__ == "__main__":
    main()
