# -*- coding: utf-8 -*-
import os
import shutil
import subprocess
import pymupdf
import pypdf

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(CUR_DIR, "images")
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"

DINOS = [
    {
        "id": "01",
        "name": "Chú Khủng Long T-Rex Vui Vẻ",
        "desc": "Chú khủng long bạo chúa tí hon thân thiện đang vẫy tay cười chào bé.",
        "cheer": "$\\star$ Bé hãy chọn màu xanh lá cây hoặc cam thật tươi để tô chú T-Rex nhé! $\\star$",
        "file": "dino_01.png"
    },
    {
        "id": "02",
        "name": "Khủng Long Cổ Dài Ăn Lá Cây",
        "desc": "Chú khủng long cổ dài hiền lành đang với ăn chiếc lá trên cành cây nhỏ.",
        "cheer": "$\\star$ Chiếc cổ dài thật cao! Bé tô lá màu xanh và thân khủng long nhé! $\\star$",
        "file": "dino_02.png"
    },
    {
        "id": "03",
        "name": "Khủng Long Ba Sừng Đội Mũ Tiệc Tùng",
        "desc": "Chú khủng long ba sừng tròn xoe đang đội chiếc nón sinh nhật ngộ nghĩnh.",
        "cheer": "$\\star$ Hôm nay là sinh nhật của chú khủng long! Bé tô nón thật nhiều màu nhé! $\\star$",
        "file": "dino_03.png"
    },
    {
        "id": "04",
        "name": "Khủng Long Con Nở Từ Quả Trứng",
        "desc": "Chú khủng long con bé xíu vừa nở, đang thò đầu ngơ ngác nhìn thế giới.",
        "cheer": "$\\star$ Oa, chú khủng long con chào đời rồi! Bé tô quả trứng chấm bi thật đẹp nhé! $\\star$",
        "file": "dino_04.png"
    },
    {
        "id": "05",
        "name": "Khủng Long Vây Tròn Ăn Dưa Hấu",
        "desc": "Chú khủng long có hàng gai tròn trên lưng đang ngồi thưởng thức dưa hấu.",
        "cheer": "$\\star$ Dưa hấu vỏ xanh ruột đỏ ngọt lịm! Bé tô màu thật ngon mắt nào! $\\star$",
        "file": "dino_05.png"
    },
    {
        "id": "06",
        "name": "Khủng Long Có Cánh Bay Lượn",
        "desc": "Chú khủng long bay sải cánh vi vu giữa những đám mây và ngôi sao lấp lánh.",
        "cheer": "$\\star$ Bầu trời xanh và những đám mây bồng bềnh đang chờ bé tô màu đấy! $\\star$",
        "file": "dino_06.png"
    },
    {
        "id": "07",
        "name": "Khủng Long Giáp Gai Đeo Ba Lô Đi Học",
        "desc": "Chú khủng long mũm mĩm có chiếc đuôi chùy tròn, tung tăng mang ba lô đến trường.",
        "cheer": "$\\star$ Bé cùng chú khủng long chuẩn bị đồ dùng để đi học ngoan nào! $\\star$",
        "file": "dino_07.png"
    },
    {
        "id": "08",
        "name": "Khủng Long Mào Dài Cầm Bóng Bay",
        "desc": "Chú khủng long mào cong xinh xắn đang dắt chùm bóng bay hình trái tim.",
        "cheer": "$\\star$ Những quả bóng bay trái tim rực rỡ sắc màu bay lên trời cao! $\\star$",
        "file": "dino_08.png"
    },
    {
        "id": "09",
        "name": "Khủng Long Con Tắm Bọt Xà Phòng",
        "desc": "Chú khủng long con nghịch nước trong bồn tắm cùng bạn vịt cao su màu vàng.",
        "cheer": "$\\star$ Bọt xà phòng lung linh trắng muốt và chú vịt con thật đáng yêu! $\\star$",
        "file": "dino_09.png"
    },
    {
        "id": "10",
        "name": "Khủng Long Con Ôm Gấu Ngủ Ngoan",
        "desc": "Chú khủng long con cuộn tròn ngủ say trên đám mây mềm, tay ôm chú gấu bông nhỏ.",
        "cheer": "$\\star$ Chúc chú khủng long con ngủ thật ngon và có những giấc mơ đẹp nhé! $\\star$",
        "file": "dino_10.png"
    }
]

def build_latex_content():
    header = r'''\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{vietnam}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{tikz}
\usepackage{xcolor}
\usepackage[top=1.2cm, bottom=1.2cm, left=1.2cm, right=1.2cm]{geometry}

\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}

\begin{document}
\pagestyle{empty}
'''
    pages = []
    for idx, dino in enumerate(DINOS, 1):
        img_name = dino['file']
        page = f'''
% =============================================================================
% TRANG {idx}: {dino["name"].upper()}
% =============================================================================
\\begin{{tikzpicture}}[remember picture, overlay]
  % Khung viền đôi phong cách đáng yêu
  \\draw[line width=2.5pt, rounded corners=16pt, color=black] 
    ([xshift=0.9cm, yshift=-0.9cm]current page.north west) 
    rectangle 
    ([xshift=-0.9cm, yshift=0.9cm]current page.south east);
  \\draw[line width=1.0pt, rounded corners=12pt, dashed, color=gray!75] 
    ([xshift=1.15cm, yshift=-1.15cm]current page.north west) 
    rectangle 
    ([xshift=-1.15cm, yshift=1.15cm]current page.south east);
  
  % Hoa văn 4 góc ngôi sao dễ thương
  \\node at ([xshift=1.6cm, yshift=-1.6cm]current page.north west) {{\\Large $\\bigstar$}};
  \\node at ([xshift=-1.6cm, yshift=-1.6cm]current page.north east) {{\\Large $\\bigstar$}};
  \\node at ([xshift=1.6cm, yshift=1.6cm]current page.south west) {{\\Large $\\bigstar$}};
  \\node at ([xshift=-1.6cm, yshift=1.6cm]current page.south east) {{\\Large $\\bigstar$}};
\\end{{tikzpicture}}

\\begin{{center}}
  {{\\fontsize{{20pt}}{{24pt}}\\selectfont \\textbf{{BÉ TẬP TÔ MÀU • BÉ 3 TUỔI}}}}\\\\[2.5mm]
  {{\\fontsize{{14pt}}{{18pt}}\\selectfont \\textbf{{Tranh {idx}: {dino["name"]}}}}}\\\\[3.5mm]
  
  \\noindent
  \\begin{{tabular*}}{{\\linewidth}}{{@{{\\extracolsep{{\\fill}}}}lr@{{}}}}
    \\textbf{{Họ và tên bé:}} \\dotfill\\phantom{{MMMMMMMMMMMM}} & \\textbf{{Ngày tô:}} ..... / ..... / 2026
  \\end{{tabular*}}
  
  \\vspace{{3mm}}
  \\begin{{center}}
    \\includegraphics[width=0.88\\linewidth, height=0.70\\textheight, keepaspectratio]{{images/{img_name}}}
  \\end{{center}}
  
  \\vfill
  {{\\normalsize \\textbf{{{dino["cheer"]}}}}}\\\\[1.5mm]
  {{\\scriptsize \\color{{gray!80}} Lớp Toán Thầy Lĩnh • Bộ phiếu tranh tô màu phát triển tư duy và thẩm mỹ mầm non}}
\\end{{center}}
'''
        if idx < len(DINOS):
            page += "\n\\newpage\n"
        pages.append(page)
        
    footer = r"\end{document}"
    return header + "".join(pages) + footer

def compile_pdf():
    base_name = "Bo_10_Tranh_To_Mau_Khung_Long_3_Tuoi"
    tex_path = os.path.join(CUR_DIR, f"{base_name}.tex")
    pdf_path = os.path.join(CUR_DIR, f"{base_name}.pdf")
    
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(build_latex_content())
    print("Generated LaTeX file.")
    
    cmd = ["pdflatex", "-interaction=nonstopmode", f"{base_name}.tex"]
    res = subprocess.run(cmd, cwd=CUR_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if res.returncode == 0:
        print("Compiled PDF successfully with return code 0!")
    else:
        print(f"Compilation warning/code: {res.returncode}")
        
    if os.path.exists(pdf_path):
        reader = pypdf.PdfReader(pdf_path)
        print(f"Total pages: {len(reader.pages)}")
        
        # Xuất preview từng trang
        doc = pymupdf.open(pdf_path)
        for i in range(len(doc)):
            pix = doc[i].get_pixmap(dpi=150)
            preview_name = f"preview_dino_{i+1:02d}.png"
            preview_path = os.path.join(CUR_DIR, preview_name)
            pix.save(preview_path)
            
            # Copy to brain dir
            if os.path.exists(BRAIN_DIR):
                shutil.copy2(preview_path, os.path.join(BRAIN_DIR, preview_name))
        doc.close()
        print("Exported all preview images!")
        
        # Tạo từng file PDF đơn lẻ cho phụ huynh in lẻ từng tranh
        single_dir = os.path.join(CUR_DIR, "cac_tranh_le")
        os.makedirs(single_dir, exist_ok=True)
        for i in range(len(reader.pages)):
            writer = pypdf.PdfWriter()
            writer.add_page(reader.pages[i])
            single_path = os.path.join(single_dir, f"Tranh_{i+1:02d}_{DINOS[i]['file'][:-4]}.pdf")
            with open(single_path, "wb") as f_out:
                writer.write(f_out)
        print("Created individual PDF sheets in cac_tranh_le/.")

if __name__ == "__main__":
    compile_pdf()
