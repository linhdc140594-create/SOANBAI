import os
import sys
import json
import re
import argparse
import subprocess
import shutil

# Đảm bảo in tiếng Việt chuẩn trên Windows
if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def md_to_latex(text: str) -> str:
    """Chuyển đổi text/markdown sang LaTeX hợp lệ, giữ nguyên công thức toán $...$."""
    if not text:
        return ""

    # Tách các đoạn công thức $...$ ra để không escape nhầm
    parts = re.split(r'(\$[^\$]+\$)', text)
    processed = []
    
    for part in parts:
        if part.startswith('$') and part.endswith('$'):
            # Giữ nguyên công thức toán
            processed.append(part)
        else:
            p = part
            p = p.replace('\\', '\\textbackslash{}')
            p = p.replace('&', '\\&')
            p = p.replace('%', '\\%')
            p = p.replace('#', '\\#')
            p = p.replace('_', '\\_')
            p = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', p)
            p = re.sub(r'\*(.+?)\*', r'\\textit{\1}', p)
            processed.append(p)
            
    full_text = "".join(processed)

    # Chuyển đổi bullet points
    lines = full_text.split('\n')
    new_lines = []
    
    for line in lines:
        s_line = line.strip()
        if s_line.startswith(('-', '*')) and len(s_line) > 1 and s_line[1] == ' ':
            content = s_line[2:].strip()
            new_lines.append(r"\par\quad $\bullet$ " + content)
        elif s_line.startswith(r"\textbackslash{}item") or s_line.startswith(r"\item"):
            content = s_line.replace(r"\textbackslash{}item", "").replace(r"\item", "").strip()
            new_lines.append(r"\par\quad $\bullet$ " + content)
        else:
            if s_line:
                new_lines.append(line + r"\par")
            else:
                new_lines.append(r"\vspace{1mm}")

    return "\n".join(new_lines)

def generate_barem_tex(matrix_path: str, out_tex_path: str = None) -> str:
    with open(matrix_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    exam_info = data.get("exam_info", {})
    scoring_matrix = data.get("scoring_matrix", {})

    subject = exam_info.get("subject", "Toán")
    topic = exam_info.get("topic", "Kiểm tra định kỳ")
    period = exam_info.get("period", "")
    total_score = exam_info.get("total_score", 10.0)
    mcq_score = exam_info.get("mcq_max_score", 2.5)
    essay_score = exam_info.get("essay_max_score", 7.5)

    if not out_tex_path:
        base = os.path.splitext(matrix_path)[0]
        out_tex_path = f"{base}.tex"

    ma_de_list = sorted(list(scoring_matrix.keys()))
    
    # 1. Bảng Trắc nghiệm so sánh các mã đề
    mcq_table_code = ""
    if ma_de_list:
        sample_code = ma_de_list[0]
        sample_mcq = scoring_matrix[sample_code].get("mcq", {})
        answers_sample = sample_mcq.get("answers", {})
        score_per_q = sample_mcq.get("score_per_question", 0.5)
        num_questions = sorted([int(k) for k in answers_sample.keys()])

        cols_fmt = "|c|" + "".join([">{\\centering\\arraybackslash}X|" for _ in ma_de_list]) + "c|"
        header_cols = " & ".join([f"\\textbf{{Mã {m}}}" for m in ma_de_list])

        rows = []
        for q in num_questions:
            q_str = str(q)
            row_vals = [scoring_matrix[m].get("mcq", {}).get("answers", {}).get(q_str, "-") for m in ma_de_list]
            rows.append(f"\\textbf{{Câu {q}}} & " + " & ".join([f"\\textbf{{{v}}}" for v in row_vals]) + f" & {score_per_q}đ \\\\ \\hline")

        rows_joined = "\n".join(rows)
        mcq_table_code = (
            "\\noindent\\textbf{\\large I. BẢNG ĐÁP ÁN TRẮC NGHIỆM TỔNG HỢP (" + str(mcq_score) + " điểm)}\n"
            "\\vspace{1.5mm}\n\n"
            "\\noindent\n"
            "\\renewcommand{\\arraystretch}{1.3}\n"
            "\\begin{tabularx}{\\linewidth}{" + cols_fmt + "}\n"
            "\\hline\n"
            "\\rowcolor{gray!20}\n"
            "\\textbf{Câu hỏi} & " + header_cols + " & \\textbf{Điểm} \\\\ \\hline\n"
            + rows_joined + "\n"
            "\\end{tabularx}\n"
            "\\renewcommand{\\arraystretch}{1.0}\n"
            "\\vspace{4mm}\n"
        )

    # 2. Hướng dẫn chấm Tự luận chi tiết
    essay_sections = []
    for idx, m in enumerate(ma_de_list):
        m_essay = scoring_matrix[m].get("essay", {})
        if not m_essay:
            continue
        
        m_items = []
        for q_key, q_val in m_essay.items():
            q_name = q_key.replace("_", " ").title()
            max_sc = q_val.get("max_score", 0.0)
            results = q_val.get("results", [])
            desc = q_val.get("description", "")
            
            res_str = ", ".join([f"${str(r)}$" if any(c in str(r) for c in "+-*/^=<>\\") else str(r) for r in results])
            desc_latex = md_to_latex(desc)
            
            box_text = (
                "\\begin{tcolorbox}[\n"
                "  breakable,\n"
                "  colback=white,\n"
                "  colframe=blue!75!black,\n"
                "  arc=1.5mm,\n"
                "  boxrule=0.7pt,\n"
                "  title={\\textbf{" + q_name + "} \\hfill \\textbf{" + str(max_sc) + " điểm}},\n"
                "  coltitle=white,\n"
                "  fonttitle=\\bfseries,\n"
                "  left=3.5mm, right=3.5mm, top=2.5mm, bottom=2.5mm\n"
                "]\n"
                "  \\noindent\\textbf{Đáp số chuẩn / Tập nghiệm:} " + res_str + "\n"
                "  \\vspace{1.2mm}\n\n"
                "  \\noindent\\textbf{Hướng dẫn chấm sư phạm \\& Biểu điểm chi tiết:}\n"
                "  \\vspace{0.8mm}\n\n"
                "  " + desc_latex + "\n"
                "\\end{tcolorbox}\n"
                "\\vspace{2mm}\n"
            )
            m_items.append(box_text)

        items_joined = "\n".join(m_items)
        page_break_str = "\\newpage\n" if idx > 0 else ""
        sec = (
            page_break_str +
            "\\subsection*{PHẦN TỰ LUẬN -- MÃ ĐỀ " + str(m) + "}\n"
            "\\vspace{1mm}\n"
            + items_joined + "\n"
        )
        essay_sections.append(sec)

    essay_all = "\n".join(essay_sections)

    tex_content = (
        "\\documentclass[11pt,a4paper]{article}\n"
        "\\usepackage{fontspec}\n"
        "\\setmainfont{Arial}\n"
        "\\usepackage{amsmath,amssymb}\n"
        "\\usepackage{tabularx}\n"
        "\\usepackage{xcolor}\n"
        "\\usepackage{colortbl}\n"
        "\\usepackage[most]{tcolorbox}\n"
        "\\usepackage{geometry}\n"
        "\\geometry{top=1.5cm, bottom=1.5cm, left=1.5cm, right=1.5cm}\n\n"
        "\\setlength{\\parindent}{0pt}\n"
        "\\setlength{\\parskip}{2pt}\n\n"
        "\\begin{document}\n\n"
        "% HEADER\n"
        "\\begin{center}\n"
        "  {\\Large\\bfseries BAREM ĐÁP ÁN \\& HƯỚNG DẪN CHẤM CHI TIẾT}\\par\\vspace{1.5mm}\n"
        "  {\\large\\bfseries MÔN: " + subject.upper() + " -- " + period.upper() + "}\\par\\vspace{1mm}\n"
        "  {\\normalsize\\textit{Chủ đề: " + topic + "}}\\par\\vspace{1.5mm}\n"
        "  {\\small Thang điểm: \\textbf{" + str(total_score) + " điểm} (Trắc nghiệm: " + str(mcq_score) + "đ | Tự luận: " + str(essay_score) + "đ)}\\par\n"
        "  \\rule{0.8\\linewidth}{0.6pt}\n"
        "\\end{center}\n"
        "\\vspace{2mm}\n\n"
        + mcq_table_code + "\n"
        "\\noindent\\textbf{\\large II. HƯỚNG DẪN CHẤM TỰ LUẬN CHI TIẾT (" + str(essay_score) + " điểm)}\\par\\vspace{1mm}\n"
        "\\textit{(Gồm biểu điểm chi tiết, các hướng giải tương đương và lưu ý sư phạm cho từng mã đề)}\\par\\vspace{2mm}\n\n"
        + essay_all + "\n\n"
        "\\end{document}\n"
    )

    with open(out_tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)

    print(f"[V] Đã tạo mã nguồn LaTeX: {out_tex_path}")
    return out_tex_path

def compile_pdf(tex_path: str, out_pdf: str = None) -> str:
    tex_dir = os.path.dirname(os.path.abspath(tex_path))
    base_name = os.path.splitext(os.path.basename(tex_path))[0]
    if not out_pdf:
        out_pdf = os.path.join(tex_dir, f"{base_name}.pdf")

    compiler = shutil.which("xelatex") or "xelatex"
    print(f"[*] Đang biên dịch bằng {os.path.basename(compiler)}...")

    cmd = [
        compiler,
        "-interaction=nonstopmode",
        f"-output-directory={tex_dir}",
        tex_path
    ]

    for _ in range(2):
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, errors="replace")

    gen_pdf = os.path.join(tex_dir, f"{base_name}.pdf")
    if os.path.exists(gen_pdf):
        if os.path.abspath(gen_pdf) != os.path.abspath(out_pdf):
            shutil.move(gen_pdf, out_pdf)
        
        # Xóa các file rác sinh ra trong quá trình biên dịch
        for ext in [".aux", ".log", ".out"]:
            junk = os.path.join(tex_dir, f"{base_name}{ext}")
            if os.path.exists(junk):
                try:
                    os.remove(junk)
                except Exception:
                    pass

        print(f"[V] XUẤT THÀNH CÔNG BAREM PDF: {out_pdf}")
        return out_pdf
    else:
        print("[!] Lỗi khi biên dịch LaTeX ra PDF!")
        if res.stdout:
            print("Chi tiết lỗi:", res.stdout[-800:])
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Xuất file Barem PDF từ matrix_*.json")
    parser.add_argument("--matrix", required=True, help="Đường dẫn file matrix_*.json")
    parser.add_argument("--output", default=None, help="Đường dẫn file PDF đầu ra (tùy chọn)")
    args = parser.parse_args()

    tex_file = generate_barem_tex(args.matrix)
    pdf_file = compile_pdf(tex_file, args.output)
    if pdf_file:
        print(f"\n[HOÀN TẤT] File Barem PDF đã sẵn sàng tại:\n{pdf_file}")
    else:
        sys.exit(1)
