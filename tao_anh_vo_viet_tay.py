"""
CHUYỂN LỜI GIẢI TOÁN LATEX SANG ẢNH CHỮ VIẾT TAY TRÊN GIẤY VỞ HỌC SINH VIỆT NAM
(100% Native: Python + XeLaTeX + TikZ + Patrick Hand + PyMuPDF — Không dùng HTML/Trình duyệt)

Cách dùng nhanh:
  1. Chạy bài mẫu mặc định:
     python tao_anh_vo_viet_tay.py
  2. Truyền trực tiếp đề và lời giải:
     python tao_anh_vo_viet_tay.py --de "Giải PT $$\\sqrt{x}=2$$" --giai "Giải\nĐk: $x \\ge 0$\n$x = 4$"
  3. Đọc từ file văn bản (ngăn cách Đề và Lời giải bằng dòng `---`):
     python tao_anh_vo_viet_tay.py --input bai_toan.txt --out bai_01.png --copy
"""

import os
import re
import sys
import shutil
import argparse
import tempfile
import subprocess
from datetime import datetime
import pymupdf
from PIL import Image

if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
FONTS_DIR = os.path.join(REPO_ROOT, "cham_thi", "assets", "fonts")
FONT_PRESETS = {
    "mali": {
        "regular": "Mali-Regular.ttf",
        "bold": "Mali-Medium.ttf",
        "italic": "Mali-Italic.ttf",
        "text_pt": 13.0,
        "math_pt": 13.5,
        "giai_pt": 14.5,
        "header_pt": 11.0,
        "date_pt": 11.5,
    },
    "patrick": {
        "regular": "PatrickHand-Regular.ttf",
        "bold": None,
        "italic": None,
        "text_pt": 15.5,
        "math_pt": 15.5,
        "giai_pt": 16.5,
        "header_pt": 12.0,
        "date_pt": 13.0,
    },
}

DEFAULT_PROMPT = r"Giải phương trình $$\sqrt{(2\sqrt{x}+3)^2} = \sqrt{x} - 1$$"
DEFAULT_SOLUTION = "\n".join([
    "Giải",
    r"Đk: $x \ge 0$",
    "Ta có PT:",
    r"$|2\sqrt{x}+3| = \sqrt{x} - 1$",
    r"$2\sqrt{x}+3 = \sqrt{x} - 1$",
    r"$\sqrt{x} = -4$ (vô nghiệm)",
    "Vậy PT đã cho vô nghiệm",
])


def escape_plain_text_latex(text: str) -> str:
    """Escape ký tự đặc biệt LaTeX trong phần văn bản thường (ngoài công thức toán)."""
    repl = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    out = []
    for ch in text:
        out.append(repl.get(ch, ch))
    return "".join(out)


def convert_inline_line_to_latex(raw_line: str) -> str:
    """Giữ nguyên công thức inline $...$ hoặc \\(...\\), escape an toàn văn bản tiếng Việt bên ngoài."""
    token_re = re.compile(r"(\\\([\s\S]*?\\\)|(?<!\$)\$(?!\$)[^$\n]+?(?<!\$)\$(?!\$))")
    parts = []
    last = 0
    for m in token_re.finditer(raw_line):
        if m.start() > last:
            parts.append(escape_plain_text_latex(raw_line[last:m.start()]))
        parts.append(m.group(0))
        last = m.end()
    if last < len(raw_line):
        parts.append(escape_plain_text_latex(raw_line[last:]))
    return "".join(parts)


def estimate_display_lines(tex_expr: str) -> int:
    """Ước lượng số dòng kẻ ngang cần chiếm cho công thức display $$...$$."""
    s = tex_expr or ""
    if r"\begin{cases}" in s or r"\begin{aligned}" in s or r"\begin{array}" in s:
        rows = s.count(r"\\") + 1
        return max(2, rows)
    if r"\frac" in s or r"\dfrac" in s:
        return 3 if (r"\sqrt" in s or s.count(r"\frac") >= 2) else 2
    if r"\sqrt" in s:
        return 2
    return 1


def parse_block_to_entries(raw_text: str, color_name: str, is_solution: bool = False, center_giai: bool = True) -> list:
    """
    Chuyển văn bản có $...$, $$...$$ và khối hình vẽ [[TIKZ:span]]...[[/TIKZ]]
    thành danh sách item để đặt chính xác lên lưới dòng kẻ:
      {"kind": "line"|"display"|"empty"|"giai"|"tikz", "latex": str, "color": str, "span": int}
    """
    if not raw_text or not raw_text.strip():
        return []

    block_re = re.compile(
        r"\[\[TIKZ:(\d+)\]\]([\s\S]*?)\[\[/TIKZ\]\]|\$\$([\s\S]*?)\$\$|\\\[([\s\S]*?)\\\]"
    )
    segments = []
    last = 0
    for m in block_re.finditer(raw_text):
        if m.start() > last:
            segments.append(("text", raw_text[last:m.start()], 0))
        if m.group(1) is not None:
            segments.append(("tikz", m.group(2).strip(), int(m.group(1))))
        else:
            expr = (m.group(3) if m.group(3) is not None else m.group(4)).strip()
            if expr:
                segments.append(("display", expr, 0))
        last = m.end()
    if last < len(raw_text):
        segments.append(("text", raw_text[last:], 0))

    entries = []
    for idx, (kind, val, custom_span) in enumerate(segments):
        if kind == "tikz":
            entries.append({
                "kind": "tikz",
                "latex": val,
                "color": color_name,
                "span": max(2, custom_span),
            })
        elif kind == "display":
            entries.append({
                "kind": "display",
                "latex": val,
                "color": color_name,
                "span": estimate_display_lines(val),
            })
        else:
            chunk = val
            if idx > 0 and segments[idx - 1][0] in ("display", "tikz"):
                chunk = re.sub(r"^\r?\n", "", chunk)
            if idx < len(segments) - 1 and segments[idx + 1][0] in ("display", "tikz"):
                chunk = re.sub(r"\r?\n$", "", chunk)
            if not chunk:
                continue
            for line in chunk.splitlines():
                trimmed = line.strip()
                if not trimmed:
                    entries.append({"kind": "empty", "latex": "", "color": color_name, "span": 1})
                elif is_solution and center_giai and re.match(r"^(giải|bài\s+giải|lời\s+giải)\s*:?$", trimmed, re.IGNORECASE):
                    entries.append({
                        "kind": "giai",
                        "latex": escape_plain_text_latex(trimmed),
                        "color": color_name,
                        "span": 1,
                    })
                else:
                    span = 2 if r"\dfrac" in trimmed else 1
                    entries.append({
                        "kind": "line",
                        "latex": convert_inline_line_to_latex(line),
                        "color": color_name,
                        "span": span,
                    })
    return entries


def build_notebook_tex(
    prompt_text: str,
    solution_text: str,
    prompt_hex: str = "C62828",
    solution_hex: str = "1648A0",
    date_text: str = "... / ... / ...",
    subject_text: str = "Toán học",
    extra_lines: int = 3,
    min_lines: int = 12,
    center_giai: bool = True,
    font_name: str = "mali",
) -> str:
    """Sinh mã XeLaTeX + TikZ mô phỏng trang vở kẻ ngang học sinh Việt Nam chuẩn từng milimet."""
    prompt_hex = prompt_hex.lstrip("#").upper()
    solution_hex = solution_hex.lstrip("#").upper()

    preset = FONT_PRESETS.get((font_name or "mali").lower(), FONT_PRESETS["mali"])
    reg_file = os.path.join(FONTS_DIR, preset["regular"])
    if not os.path.exists(reg_file):
        preset = FONT_PRESETS["patrick"]
        reg_file = os.path.join(FONTS_DIR, preset["regular"])

    text_pt = preset["text_pt"]
    math_pt = preset["math_pt"]
    giai_pt = preset["giai_pt"]
    header_pt = preset["header_pt"]
    date_pt = preset["date_pt"]

    entries = []
    entries.extend(parse_block_to_entries(prompt_text, "inkprompt", is_solution=False, center_giai=False))
    entries.extend(parse_block_to_entries(solution_text, "inksol", is_solution=True, center_giai=center_giai))

    # Thông số hình học trang vở (đơn vị cm)
    page_w = 17.4        # Khổ rộng trang vở học sinh B5/chuẩn VN gọn đẹp, dư lề phải cho font Mali
    header_h = 1.65      # Phần lề trên có tiêu đề + ô ngày tháng
    line_h = 0.88        # Khoảng cách chính xác giữa 2 dòng kẻ ngang (8.8mm - chuẩn vở kẻ ngang VN)
    margin_x = 1.75      # Vị trí lề dọc màu đỏ bên trái
    text_x = 2.15        # Vị trí bắt đầu viết chữ (cách lề đỏ 4mm)
    right_pad = 0.75
    text_w = page_w - text_x - right_pad
    center_x = text_x + text_w / 2.0

    used_lines = sum(e["span"] for e in entries)
    total_lines = max(min_lines, used_lines + max(1, extra_lines))
    bottom_pad = 0.55
    page_h = round(header_h + total_lines * line_h + bottom_pad, 3)

    # Thiết lập font viết tay (mặc định Mali Regular/Medium/Italic, đồng bộ cả chữ số & biến toán học)
    if os.path.exists(reg_file):
        font_dir = FONTS_DIR.replace("\\", "/") + "/"
        reg_stem = os.path.splitext(preset["regular"])[0]
        bold_stem = os.path.splitext(preset["bold"])[0] if preset.get("bold") and os.path.exists(os.path.join(FONTS_DIR, preset["bold"])) else None
        ital_stem = os.path.splitext(preset["italic"])[0] if preset.get("italic") and os.path.exists(os.path.join(FONTS_DIR, preset["italic"])) else None

        bold_opt = f"  BoldFont = {bold_stem},\n" if bold_stem else f"  BoldFont = {reg_stem},\n  BoldFeatures = {{FakeBold=1.8}},\n"
        ital_opt = f"  ItalicFont = {ital_stem}\n" if ital_stem else f"  ItalicFont = {reg_stem},\n  ItalicFeatures = {{FakeSlant=0.16}}\n"
        latin_math = (
            f"\\setmathsfont(Latin)[Path={{{font_dir}}}, Extension=.ttf]{{{ital_stem}}}\n"
            if ital_stem else
            f"\\setmathsfont(Latin)[Path={{{font_dir}}}, Extension=.ttf, FakeSlant=0.14]{{{reg_stem}}}\n"
        )
        font_block = (
            "\\usepackage{mathspec}\n"
            f"\\setmainfont{{{reg_stem}}}[\n"
            f"  Path = {{{font_dir}}},\n"
            "  Extension = .ttf,\n"
            f"{bold_opt}"
            f"{ital_opt}"
            "]\n"
            f"\\setmathsfont(Digits)[Path={{{font_dir}}}, Extension=.ttf]{{{reg_stem}}}\n"
            f"{latin_math}"
        )
    else:
        font_block = "\\usepackage{fontspec}\n\\setmainfont{Arial}\n"

    # Sinh lệnh vẽ các dòng kẻ ngang màu xanh nhạt
    rule_lines_tex = []
    for k in range(1, total_lines + 1):
        y = header_h + k * line_h
        rule_lines_tex.append(
            f"  \\draw[ruleblue, line width=0.45pt] (0, -{y:.3f}cm) -- ({page_w:.3f}cm, -{y:.3f}cm);"
        )

    # Sinh từng dòng chữ / công thức khớp TUYỆT ĐỐI vào lưới dòng kẻ ngang
    content_nodes = []
    cursor_line = 0  # Đếm dòng đã dùng (1-indexed tại dòng kẻ đáy của dòng)
    for e in entries:
        span = e["span"]
        kind = e["kind"]
        col = e["color"]
        if kind == "empty":
            cursor_line += span
            continue

        if kind == "tikz":
            y_top = header_h + cursor_line * line_h
            y_bot = header_h + (cursor_line + span) * line_h
            y_mid = (y_top + y_bot) / 2.0
            content_nodes.append(
                f"  \\node[anchor=center, text={col}, inner sep=0pt] "
                f"at ({center_x:.3f}cm, -{y_mid:.3f}cm) {{\n"
                f"    \\begin{{tikzpicture}}[color={col}, line cap=round, line join=round]\n"
                f"{e['latex']}\n"
                f"    \\end{{tikzpicture}}\n"
                f"  }};"
            )
            cursor_line += span
        elif kind == "display":
            # Đặt đáy công thức tựa gọn trên dòng kẻ dưới cùng (với span=1 hoặc span=2 không phân số/hệ) hoặc căn giữa nếu là hệ/phân số nhiều tầng
            y_top = header_h + cursor_line * line_h
            y_bot = header_h + (cursor_line + span) * line_h
            is_multiline = (r"\begin{cases}" in e["latex"] or r"\begin{aligned}" in e["latex"] or r"\begin{array}" in e["latex"])
            if span == 1 or (span == 2 and not is_multiline and r"\frac" not in e["latex"] and r"\dfrac" not in e["latex"]):
                y_base = y_bot - (0.14 if span == 1 else 0.18)
                content_nodes.append(
                    f"  \\node[anchor=base, text={col}, inner sep=0pt] "
                    f"at ({center_x:.3f}cm, -{y_base:.3f}cm) "
                    f"{{\\fontsize{{{math_pt}}}{{{math_pt + 3}}}\\selectfont $\\displaystyle {e['latex']}$}};"
                )
            else:
                y_mid = (y_top + y_bot) / 2.0 - 0.04
                content_nodes.append(
                    f"  \\node[anchor=center, text={col}, inner sep=0pt] "
                    f"at ({center_x:.3f}cm, -{y_mid:.3f}cm) "
                    f"{{\\fontsize{{{math_pt}}}{{{math_pt + 3}}}\\selectfont $\\displaystyle {e['latex']}$}};"
                )
            cursor_line += span
        elif kind == "giai":
            cursor_line += 1
            y_base = header_h + cursor_line * line_h - 0.13
            content_nodes.append(
                f"  \\node[anchor=base, text={col}, inner sep=0pt] "
                f"at ({center_x:.3f}cm, -{y_base:.3f}cm) "
                f"{{\\fontsize{{{giai_pt}}}{{{giai_pt + 3}}}\\selectfont\\underline{{\\,{e['latex']}\\,}}}};"
            )
        else:
            # Văn bản + inline math đặt chân chữ (baseline) ngồi đúng trên dòng kẻ ngang
            cursor_line += span
            y_base = header_h + cursor_line * line_h - (0.14 if span == 1 else 0.32)
            content_nodes.append(
                f"  \\node[anchor=base west, text={col}, inner sep=0pt, align=left] "
                f"at ({text_x:.3f}cm, -{y_base:.3f}cm) "
                f"{{\\fontsize{{{text_pt}}}{{{text_pt + 3}}}\\selectfont {e['latex']}}};"
            )

    safe_date = escape_plain_text_latex(date_text.strip() or "... / ... / ...")
    safe_subject = escape_plain_text_latex(subject_text.strip())

    tex = f"""\\documentclass{{article}}
\\usepackage[paperwidth={page_w:.3f}cm, paperheight={page_h:.3f}cm, margin=0pt]{{geometry}}
\\usepackage{{amsmath,amssymb}}
\\usepackage{{xcolor}}
\\usepackage{{tikz}}
{font_block}
\\definecolor{{paperbg}}{{HTML}}{{FAF8F5}}
\\definecolor{{paperedge}}{{HTML}}{{EFE9DF}}
\\definecolor{{ruleblue}}{{HTML}}{{BFD7EE}}
\\definecolor{{headerblue}}{{HTML}}{{95BCE2}}
\\definecolor{{marginred}}{{HTML}}{{DC4A56}}
\\definecolor{{inkprompt}}{{HTML}}{{{prompt_hex}}}
\\definecolor{{inksol}}{{HTML}}{{{solution_hex}}}
\\definecolor{{mutedgray}}{{HTML}}{{64748B}}

\\pagestyle{{empty}}
\\begin{{document}}
\\noindent
\\begin{{tikzpicture}}[remember picture, overlay, shift={{(current page.north west)}}]
  % 1. Nền giấy vở học sinh trắng ngả vàng nhạt (#FAF8F5) + bóng gáy nhẹ bên trái
  \\fill[paperbg] (0, 0) rectangle ({page_w:.3f}cm, -{page_h:.3f}cm);
  \\shade[left color=paperedge, right color=paperbg] (0, 0) rectangle (0.45cm, -{page_h:.3f}cm);

  % 2. Đường kẻ đôi phân cách phần tiêu đề đầu trang
  \\draw[headerblue, line width=0.85pt] (0, -{header_h:.3f}cm) -- ({page_w:.3f}cm, -{header_h:.3f}cm);
  \\draw[headerblue!60!white, line width=0.45pt] (0, -{header_h + 0.09:.3f}cm) -- ({page_w:.3f}cm, -{header_h + 0.09:.3f}cm);

  % 3. Hệ thống dòng kẻ ngang xanh nhạt đều tăm tắp
{chr(10).join(rule_lines_tex)}

  % 4. Lề dọc đôi màu đỏ bên trái (đặc trưng vở kẻ ngang học sinh Việt Nam)
  \\draw[marginred!78!white, line width=0.85pt] ({margin_x:.3f}cm, 0) -- ({margin_x:.3f}cm, -{page_h:.3f}cm);
  \\draw[marginred!30!white, line width=0.45pt] ({margin_x + 0.09:.3f}cm, 0) -- ({margin_x + 0.09:.3f}cm, -{page_h:.3f}cm);

  % 5. Tiêu đề mờ góc trái & Ô ngày tháng góc trên bên phải
  \\node[anchor=base west, text=mutedgray!75!white, inner sep=0pt]
    at ({text_x:.3f}cm, -{header_h - 0.28:.3f}cm)
    {{\\fontsize{{{header_pt}}}{{{header_pt + 2}}}\\selectfont {safe_subject}}};
  \\node[anchor=base east, text=mutedgray!95!black, inner sep=0pt]
    at ({page_w - right_pad:.3f}cm, -{header_h - 0.28:.3f}cm)
    {{\\fontsize{{{date_pt}}}{{{date_pt + 2}}}\\selectfont {safe_date}}};

  % 6. Nội dung Đề bài (đỏ) và Lời giải (xanh mực) khớp dòng kẻ
{chr(10).join(content_nodes)}

  % Viền giấy mảnh tinh tế
  \\draw[black!12!white, line width=0.5pt] (0.01cm, -0.01cm) rectangle ({page_w - 0.01:.3f}cm, -{page_h - 0.01:.3f}cm);
\\end{{tikzpicture}}
\\end{{document}}
"""
    return tex


def copy_png_to_windows_clipboard(png_path: str) -> bool:
    """Sao chép trực tiếp file ảnh PNG vào Clipboard Windows (Ctrl+V dán thẳng sang Zalo/Word)."""
    abs_p = os.path.abspath(png_path).replace("'", "''")
    ps_cmd = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "Add-Type -AssemblyName System.Drawing; "
        f"$img = [System.Drawing.Image]::FromFile('{abs_p}'); "
        "[System.Windows.Forms.Clipboard]::SetImage($img); "
        "$img.Dispose()"
    )
    res = subprocess.run(["powershell", "-NoProfile", "-STA", "-Command", ps_cmd], capture_output=True, text=True)
    return res.returncode == 0


def render_notebook_png(
    prompt_text: str,
    solution_text: str,
    out_png: str,
    prompt_hex: str = "C62828",
    solution_hex: str = "1648A0",
    date_text: str = "... / ... / ...",
    subject_text: str = "Toán học",
    dpi: int = 240,
    extra_lines: int = 3,
    min_lines: int = 12,
    center_giai: bool = True,
    font_name: str = "mali",
) -> str:
    tex_src = build_notebook_tex(
        prompt_text=prompt_text,
        solution_text=solution_text,
        prompt_hex=prompt_hex,
        solution_hex=solution_hex,
        date_text=date_text,
        subject_text=subject_text,
        extra_lines=extra_lines,
        min_lines=min_lines,
        center_giai=center_giai,
        font_name=font_name,
    )

    with tempfile.TemporaryDirectory(prefix="vo_viet_tay_") as tmpdir:
        tex_path = os.path.join(tmpdir, "page.tex")
        pdf_path = os.path.join(tmpdir, "page.pdf")
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(tex_src)

        # Biên dịch 2 lượt để TikZ (remember picture, overlay) khóa tọa độ tuyệt đối
        for _ in range(2):
            proc = subprocess.run(
                ["xelatex", "-interaction=nonstopmode", "page.tex"],
                cwd=tmpdir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=90,
            )
            if proc.returncode != 0 and not os.path.exists(pdf_path):
                log_tail = "\n".join(proc.stdout.splitlines()[-30:])
                raise RuntimeError(f"XeLaTeX biên dịch lỗi:\n{log_tail}")

        if not os.path.exists(pdf_path):
            raise RuntimeError("Không tạo được file PDF trung gian từ XeLaTeX.")

        out_dir = os.path.dirname(os.path.abspath(out_png))
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)

        doc = pymupdf.open(pdf_path)
        page = doc[0]
        pix = page.get_pixmap(dpi=dpi, alpha=False)
        ext = os.path.splitext(out_png)[1].lower()
        if ext in (".jpg", ".jpeg"):
            # JPG chất lượng cao 4:4:4 (subsampling=0) tối ưu gửi Zalo: nhẹ ~300KB, nét căng chữ đỏ/xanh
            im = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            im.save(out_png, format="JPEG", quality=94, subsampling=0, optimize=True)
        else:
            pix.save(out_png)
        doc.close()

    return os.path.abspath(out_png)


def main():
    parser = argparse.ArgumentParser(description="Chuyển lời giải Toán LaTeX thành ảnh chữ viết tay trên giấy vở học sinh VN (XeLaTeX + Mali)")
    parser.add_argument("--de", default=None, help="Nội dung đề bài (hỗ trợ $...$ và $$...$$)")
    parser.add_argument("--giai", default=None, help="Nội dung lời giải (dùng \\n để xuống dòng)")
    parser.add_argument("--input", default=None, help="Đọc đề & lời giải từ file text (ngăn cách bởi dòng '---')")
    parser.add_argument("--out", default=os.path.join(REPO_ROOT, "vo_viet_tay.jpg"), help="Đường dẫn ảnh đầu ra (.jpg tối ưu Zalo hoặc .png)")
    parser.add_argument("--font", choices=["mali", "patrick"], default="mali", help="Font chữ viết tay (mặc định: mali)")
    parser.add_argument("--de-color", default="#C62828", help="Màu bút đề bài (mặc định đỏ #C62828)")
    parser.add_argument("--giai-color", default="#1648A0", help="Màu bút lời giải (mặc định xanh mực #1648A0)")
    parser.add_argument("--date", default="... / ... / ...", help="Ngày tháng góc trên phải (hoặc 'today' để lấy hôm nay)")
    parser.add_argument("--subject", default="Toán học", help="Tiêu đề mờ góc trên trái")
    parser.add_argument("--dpi", type=int, default=240, help="Độ phân giải ảnh (mặc định 240 DPI ~ 1560px rộng, tối ưu Zalo)")
    parser.add_argument("--extra-lines", type=int, default=3, help="Số dòng kẻ trống cuối trang")
    parser.add_argument("--no-center-giai", action="store_true", help="Không căn giữa/gạch chân dòng 'Giải'")
    parser.add_argument("--copy", action="store_true", help="Tự động sao chép ảnh vào Clipboard Windows (Ctrl+V dán luôn vào Zalo)")
    args = parser.parse_args()

    prompt_text = DEFAULT_PROMPT
    solution_text = DEFAULT_SOLUTION

    if args.input:
        raw = open(args.input, "r", encoding="utf-8").read()
        if "\n---\n" in raw:
            prompt_text, solution_text = raw.split("\n---\n", 1)
        else:
            prompt_text, solution_text = "", raw
    else:
        if args.de is not None:
            prompt_text = args.de.replace("\\n", "\n")
        if args.giai is not None:
            solution_text = args.giai.replace("\\n", "\n")

    date_text = datetime.now().strftime("%d / %m / %Y") if args.date.strip().lower() == "today" else args.date

    out_path = render_notebook_png(
        prompt_text=prompt_text,
        solution_text=solution_text,
        out_png=args.out,
        prompt_hex=args.de_color,
        solution_hex=args.giai_color,
        date_text=date_text,
        subject_text=args.subject,
        dpi=args.dpi,
        extra_lines=args.extra_lines,
        center_giai=not args.no_center_giai,
        font_name=args.font,
    )
    sz_kb = os.path.getsize(out_path) / 1024.0
    print(f"[V] Đã xuất ảnh vở viết tay sắc nét: {out_path} ({sz_kb:.0f} KB)")

    if args.copy:
        ok = copy_png_to_windows_clipboard(out_path)
        print("[V] Đã sao chép ảnh vào Clipboard (nhấn Ctrl+V để dán)." if ok else "[!] Không sao chép được vào Clipboard.")


if __name__ == "__main__":
    main()
