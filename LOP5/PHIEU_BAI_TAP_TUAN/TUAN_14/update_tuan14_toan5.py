# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
from decimal import Decimal
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"
TEX_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan5.tex")
BACKUP_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan5_orig.tex.bak")

def fmt_vn(val):
    """Format Decimal to Vietnamese decimal string (comma, no trailing zeros)."""
    d = Decimal(str(val)).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', '{,}')
    return s

def fmt_md(val):
    return fmt_vn(val).replace('{,}', ',')

# Original answer key for all 7 codes (verified from DAP_AN_VA_THANG_DIEM.md)
OLD_KEY = ['A', 'B', 'C', 'A', 'B', 'A', 'B', 'C', 'A', 'B', 'A', 'B']

# 7 completely distinct, balanced answer keys (each has exactly 3A, 3B, 3C, 3D)
NEW_KEYS = {
    '501': ['C', 'D', 'A', 'B', 'D', 'C', 'A', 'B', 'D', 'A', 'C', 'B'],
    '502': ['B', 'A', 'D', 'C', 'A', 'D', 'C', 'B', 'C', 'D', 'B', 'A'],
    '503': ['D', 'C', 'B', 'A', 'C', 'B', 'D', 'A', 'B', 'C', 'D', 'A'],
    '504': ['A', 'D', 'C', 'B', 'D', 'A', 'B', 'C', 'A', 'D', 'B', 'C'],
    '505': ['B', 'C', 'A', 'D', 'B', 'D', 'A', 'C', 'D', 'B', 'A', 'C'],
    '506': ['C', 'A', 'D', 'B', 'C', 'B', 'D', 'A', 'C', 'A', 'D', 'B'],
    '507': ['D', 'B', 'C', 'A', 'A', 'C', 'B', 'D', 'B', 'D', 'A', 'C'],
}

for k, arr in NEW_KEYS.items():
    assert len(arr) == 12 and all(arr.count(ch) == 3 for ch in 'ABCD'), f"Unbalanced key {k}"

# 4 new Đặt tính items (e, f, g, h) per code: (expr_tex, decimal_answer)
EXTRA_DAT_TINH = {
    '501': [
        (r"$45{,}68 + 27{,}5$", Decimal("45.68") + Decimal("27.5")),
        (r"$92{,}4 - 36{,}75$", Decimal("92.4") - Decimal("36.75")),
        (r"$24{,}5 \times 1{,}6$", Decimal("24.5") * Decimal("1.6")),
        (r"$43{,}96 : 3{,}14$", Decimal("43.96") / Decimal("3.14")),
    ],
    '502': [
        (r"$54{,}76 + 38{,}4$", Decimal("54.76") + Decimal("38.4")),
        (r"$85{,}3 - 29{,}65$", Decimal("85.3") - Decimal("29.65")),
        (r"$32{,}4 \times 2{,}5$", Decimal("32.4") * Decimal("2.5")),
        (r"$56{,}52 : 3{,}14$", Decimal("56.52") / Decimal("3.14")),
    ],
    '503': [
        (r"$63{,}85 + 29{,}7$", Decimal("63.85") + Decimal("29.7")),
        (r"$76{,}2 - 48{,}55$", Decimal("76.2") - Decimal("48.55")),
        (r"$18{,}5 \times 3{,}2$", Decimal("18.5") * Decimal("3.2")),
        (r"$62{,}8 : 3{,}14$", Decimal("62.8") / Decimal("3.14")),
    ],
    '504': [
        (r"$72{,}45 + 19{,}8$", Decimal("72.45") + Decimal("19.8")),
        (r"$94{,}6 - 57{,}85$", Decimal("94.6") - Decimal("57.85")),
        (r"$26{,}4 \times 1{,}5$", Decimal("26.4") * Decimal("1.5")),
        (r"$75{,}36 : 3{,}14$", Decimal("75.36") / Decimal("3.14")),
    ],
    '505': [
        (r"$48{,}95 + 36{,}6$", Decimal("48.95") + Decimal("36.6")),
        (r"$83{,}5 - 45{,}78$", Decimal("83.5") - Decimal("45.78")),
        (r"$35{,}2 \times 2{,}5$", Decimal("35.2") * Decimal("2.5")),
        (r"$87{,}92 : 3{,}14$", Decimal("87.92") / Decimal("3.14")),
    ],
    '506': [
        (r"$59{,}64 + 28{,}9$", Decimal("59.64") + Decimal("28.9")),
        (r"$91{,}2 - 53{,}45$", Decimal("91.2") - Decimal("53.45")),
        (r"$42{,}5 \times 1{,}6$", Decimal("42.5") * Decimal("1.6")),
        (r"$94{,}2 : 3{,}14$", Decimal("94.2") / Decimal("3.14")),
    ],
    '507': [
        (r"$67{,}82 + 24{,}5$", Decimal("67.82") + Decimal("24.5")),
        (r"$88{,}4 - 39{,}65$", Decimal("88.4") - Decimal("39.65")),
        (r"$28{,}5 \times 2{,}4$", Decimal("28.5") * Decimal("2.4")),
        (r"$100{,}48 : 3{,}14$", Decimal("100.48") / Decimal("3.14")),
    ],
}

# 2 new Tìm x items (e, f) per code: (expr_tex, answer_str, steps_md)
EXTRA_TIM_X = {
    '501': [
        (r"$x - 12{,}56 = 18{,}84$", "31,4", r"$x - 12{,}56 = 18{,}84 \implies x = 18{,}84 + 12{,}56 \implies \mathbf{x = 31{,}4}$"),
        (r"$x \times 2{,}5 + 7{,}5 = 25$", "7", r"$x \times 2{,}5 = 25 - 7{,}5 = 17{,}5 \implies x = 17{,}5 : 2{,}5 \implies \mathbf{x = 7}$"),
    ],
    '502': [
        (r"$x - 15{,}7 = 25{,}12$", "40,82", r"$x - 15{,}7 = 25{,}12 \implies x = 25{,}12 + 15{,}7 \implies \mathbf{x = 40{,}82}$"),
        (r"$x \times 1{,}5 + 6{,}5 = 21{,}5$", "10", r"$x \times 1{,}5 = 21{,}5 - 6{,}5 = 15 \implies x = 15 : 1{,}5 \implies \mathbf{x = 10}$"),
    ],
    '503': [
        (r"$45{,}2 - x = 18{,}84$", "26,36", r"$x = 45{,}2 - 18{,}84 \implies \mathbf{x = 26{,}36}$"),
        (r"$x \times 2{,}4 + 5{,}2 = 29{,}2$", "10", r"$x \times 2{,}4 = 29{,}2 - 5{,}2 = 24 \implies x = 24 : 2{,}4 \implies \mathbf{x = 10}$"),
    ],
    '504': [
        (r"$52{,}6 - x = 21{,}98$", "30,62", r"$x = 52{,}6 - 21{,}98 \implies \mathbf{x = 30{,}62}$"),
        (r"$x \times 3{,}2 - 4{,}6 = 27{,}4$", "10", r"$x \times 3{,}2 = 27{,}4 + 4{,}6 = 32 \implies x = 32 : 3{,}2 \implies \mathbf{x = 10}$"),
    ],
    '505': [
        (r"$x + 18{,}84 = 50{,}24$", "31,4", r"$x = 50{,}24 - 18{,}84 \implies \mathbf{x = 31{,}4}$"),
        (r"$x \times 2{,}5 - 8{,}5 = 21{,}5$", "12", r"$x \times 2{,}5 = 21{,}5 + 8{,}5 = 30 \implies x = 30 : 2{,}5 \implies \mathbf{x = 12}$"),
    ],
    '506': [
        (r"$x + 25{,}12 = 62{,}8$", "37,68", r"$x = 62{,}8 - 25{,}12 \implies \mathbf{x = 37{,}68}$"),
        (r"$x \times 1{,}6 + 4{,}8 = 20{,}8$", "10", r"$x \times 1{,}6 = 20{,}8 - 4{,}8 = 16 \implies x = 16 : 1{,}6 \implies \mathbf{x = 10}$"),
    ],
    '507': [
        (r"$64{,}5 - x = 28{,}26$", "36,24", r"$x = 64{,}5 - 28{,}26 \implies \mathbf{x = 36{,}24}$"),
        (r"$x \times 2{,}5 + 12{,}5 = 37{,}5$", "10", r"$x \times 2{,}5 = 37{,}5 - 12{,}5 = 25 \implies x = 25 : 2{,}5 \implies \mathbf{x = 10}$"),
    ],
}

# Verify EXTRA_TIM_X mathematically
assert Decimal("18.84") + Decimal("12.56") == Decimal("31.4")
assert (Decimal("25") - Decimal("7.5")) / Decimal("2.5") == Decimal("7")
assert Decimal("25.12") + Decimal("15.7") == Decimal("40.82")
assert (Decimal("21.5") - Decimal("6.5")) / Decimal("1.5") == Decimal("10")
assert Decimal("45.2") - Decimal("18.84") == Decimal("26.36")
assert (Decimal("29.2") - Decimal("5.2")) / Decimal("2.4") == Decimal("10")
assert Decimal("52.6") - Decimal("21.98") == Decimal("30.62")
assert (Decimal("27.4") + Decimal("4.6")) / Decimal("3.2") == Decimal("10")
assert Decimal("50.24") - Decimal("18.84") == Decimal("31.4")
assert (Decimal("21.5") + Decimal("8.5")) / Decimal("2.5") == Decimal("12")
assert Decimal("62.8") - Decimal("25.12") == Decimal("37.68")
assert (Decimal("20.8") - Decimal("4.8")) / Decimal("1.6") == Decimal("10")
assert Decimal("64.5") - Decimal("28.26") == Decimal("36.24")
assert (Decimal("37.5") - Decimal("12.5")) / Decimal("2.5") == Decimal("10")

# 12 Unit conversion items per code (4 length, 4 mass, 4 area) — distinct for every code 501-507
# Format: (lhs_tex, rhs_unit_tex, answer_str)
UNIT_CONVERSIONS = {
    '501': [
        (r"$3{,}5\,\text{km}$", r"$\text{m}$", "3500"),
        (r"$4\,\text{m } 25\,\text{cm}$", r"$\text{m}$", "4,25"),
        (r"$750\,\text{m}$", r"$\text{km}$", "0,75"),
        (r"$6{,}8\,\text{dm}$", r"$\text{cm}$", "68"),
        (r"$2{,}4\,\text{tấn}$", r"$\text{kg}$", "2400"),
        (r"$5\,\text{tấn } 60\,\text{kg}$", r"$\text{tấn}$", "5,06"),
        (r"$850\,\text{g}$", r"$\text{kg}$", "0,85"),
        (r"$3{,}5\,\text{tạ}$", r"$\text{kg}$", "350"),
        (r"$4{,}5\,\text{ha}$", r"$\text{m}^2$", "45000"),
        (r"$6\,\text{m}^2\ 8\,\text{dm}^2$", r"$\text{m}^2$", "6,08"),
        (r"$250\,\text{cm}^2$", r"$\text{dm}^2$", "2,5"),
        (r"$1{,}2\,\text{km}^2$", r"$\text{ha}$", "120"),
    ],
    '502': [
        (r"$4{,}2\,\text{km}$", r"$\text{m}$", "4200"),
        (r"$5\,\text{m } 36\,\text{cm}$", r"$\text{m}$", "5,36"),
        (r"$640\,\text{m}$", r"$\text{km}$", "0,64"),
        (r"$8{,}5\,\text{dm}$", r"$\text{cm}$", "85"),
        (r"$3{,}6\,\text{tấn}$", r"$\text{kg}$", "3600"),
        (r"$4\,\text{tấn } 75\,\text{kg}$", r"$\text{tấn}$", "4,075"),
        (r"$920\,\text{g}$", r"$\text{kg}$", "0,92"),
        (r"$4{,}2\,\text{tạ}$", r"$\text{kg}$", "420"),
        (r"$3{,}8\,\text{ha}$", r"$\text{m}^2$", "38000"),
        (r"$5\,\text{m}^2\ 9\,\text{dm}^2$", r"$\text{m}^2$", "5,09"),
        (r"$340\,\text{cm}^2$", r"$\text{dm}^2$", "3,4"),
        (r"$1{,}5\,\text{km}^2$", r"$\text{ha}$", "150"),
    ],
    '503': [
        (r"$2{,}8\,\text{km}$", r"$\text{m}$", "2800"),
        (r"$6\,\text{m } 18\,\text{cm}$", r"$\text{m}$", "6,18"),
        (r"$450\,\text{m}$", r"$\text{km}$", "0,45"),
        (r"$9{,}4\,\text{dm}$", r"$\text{cm}$", "94"),
        (r"$5{,}2\,\text{tấn}$", r"$\text{kg}$", "5200"),
        (r"$7\,\text{tấn } 40\,\text{kg}$", r"$\text{tấn}$", "7,04"),
        (r"$650\,\text{g}$", r"$\text{kg}$", "0,65"),
        (r"$6{,}5\,\text{tạ}$", r"$\text{kg}$", "650"),
        (r"$2{,}6\,\text{ha}$", r"$\text{m}^2$", "26000"),
        (r"$8\,\text{m}^2\ 5\,\text{dm}^2$", r"$\text{m}^2$", "8,05"),
        (r"$480\,\text{cm}^2$", r"$\text{dm}^2$", "4,8"),
        (r"$2{,}4\,\text{km}^2$", r"$\text{ha}$", "240"),
    ],
    '504': [
        (r"$5{,}6\,\text{km}$", r"$\text{m}$", "5600"),
        (r"$7\,\text{m } 42\,\text{cm}$", r"$\text{m}$", "7,42"),
        (r"$820\,\text{m}$", r"$\text{km}$", "0,82"),
        (r"$7{,}3\,\text{dm}$", r"$\text{cm}$", "73"),
        (r"$4{,}5\,\text{tấn}$", r"$\text{kg}$", "4500"),
        (r"$6\,\text{tấn } 85\,\text{kg}$", r"$\text{tấn}$", "6,085"),
        (r"$780\,\text{g}$", r"$\text{kg}$", "0,78"),
        (r"$5{,}8\,\text{tạ}$", r"$\text{kg}$", "580"),
        (r"$5{,}2\,\text{ha}$", r"$\text{m}^2$", "52000"),
        (r"$4\,\text{m}^2\ 7\,\text{dm}^2$", r"$\text{m}^2$", "4,07"),
        (r"$560\,\text{cm}^2$", r"$\text{dm}^2$", "5,6"),
        (r"$1{,}8\,\text{km}^2$", r"$\text{ha}$", "180"),
    ],
    '505': [
        (r"$6{,}4\,\text{km}$", r"$\text{m}$", "6400"),
        (r"$8\,\text{m } 15\,\text{cm}$", r"$\text{m}$", "8,15"),
        (r"$560\,\text{m}$", r"$\text{km}$", "0,56"),
        (r"$5{,}9\,\text{dm}$", r"$\text{cm}$", "59"),
        (r"$1{,}8\,\text{tấn}$", r"$\text{kg}$", "1800"),
        (r"$3\,\text{tấn } 50\,\text{kg}$", r"$\text{tấn}$", "3,05"),
        (r"$420\,\text{g}$", r"$\text{kg}$", "0,42"),
        (r"$7{,}4\,\text{tạ}$", r"$\text{kg}$", "740"),
        (r"$6{,}5\,\text{ha}$", r"$\text{m}^2$", "65000"),
        (r"$9\,\text{m}^2\ 4\,\text{dm}^2$", r"$\text{m}^2$", "9,04"),
        (r"$620\,\text{cm}^2$", r"$\text{dm}^2$", "6,2"),
        (r"$3{,}2\,\text{km}^2$", r"$\text{ha}$", "320"),
    ],
    '506': [
        (r"$7{,}5\,\text{km}$", r"$\text{m}$", "7500"),
        (r"$3\,\text{m } 48\,\text{cm}$", r"$\text{m}$", "3,48"),
        (r"$380\,\text{m}$", r"$\text{km}$", "0,38"),
        (r"$4{,}6\,\text{dm}$", r"$\text{cm}$", "46"),
        (r"$6{,}3\,\text{tấn}$", r"$\text{kg}$", "6300"),
        (r"$8\,\text{tấn } 25\,\text{kg}$", r"$\text{tấn}$", "8,025"),
        (r"$540\,\text{g}$", r"$\text{kg}$", "0,54"),
        (r"$8{,}6\,\text{tạ}$", r"$\text{kg}$", "860"),
        (r"$7{,}4\,\text{ha}$", r"$\text{m}^2$", "74000"),
        (r"$7\,\text{m}^2\ 6\,\text{dm}^2$", r"$\text{m}^2$", "7,06"),
        (r"$750\,\text{cm}^2$", r"$\text{dm}^2$", "7,5"),
        (r"$2{,}5\,\text{km}^2$", r"$\text{ha}$", "250"),
    ],
    '507': [
        (r"$8{,}3\,\text{km}$", r"$\text{m}$", "8300"),
        (r"$9\,\text{m } 24\,\text{cm}$", r"$\text{m}$", "9,24"),
        (r"$950\,\text{m}$", r"$\text{km}$", "0,95"),
        (r"$3{,}7\,\text{dm}$", r"$\text{cm}$", "37"),
        (r"$7{,}5\,\text{tấn}$", r"$\text{kg}$", "7500"),
        (r"$2\,\text{tấn } 90\,\text{kg}$", r"$\text{tấn}$", "2,09"),
        (r"$360\,\text{g}$", r"$\text{kg}$", "0,36"),
        (r"$9{,}2\,\text{tạ}$", r"$\text{kg}$", "920"),
        (r"$8{,}2\,\text{ha}$", r"$\text{m}^2$", "82000"),
        (r"$3\,\text{m}^2\ 5\,\text{dm}^2$", r"$\text{m}^2$", "3,05"),
        (r"$840\,\text{cm}^2$", r"$\text{dm}^2$", "8,4"),
        (r"$4{,}5\,\text{km}^2$", r"$\text{ha}$", "450"),
    ],
}

def parse_cmd_args(s, pos, n_args):
    args = []
    for _ in range(n_args):
        while pos < len(s) and s[pos].isspace():
            pos += 1
        assert s[pos] == '{', f"Expected '{{' at {pos}: {s[pos:pos+30]}"
        depth = 0
        start = pos + 1
        while pos < len(s):
            if s[pos] == '{':
                depth += 1
            elif s[pos] == '}':
                depth -= 1
                if depth == 0:
                    args.append(s[start:pos])
                    pos += 1
                    break
            pos += 1
    return args, pos

def permute_tn_in_body(body, code):
    new_key = NEW_KEYS[code]
    out = []
    last = 0
    q_idx = 0
    for m in re.finditer(r'\\cauTN(?:haiDong)?', body):
        cmd = m.group(0)
        args, end_pos = parse_cmd_args(body, m.end(), 6)
        q_num, q_text = args[0], args[1]
        opts = args[2:6]
        old_ans_idx = ord(OLD_KEY[q_idx]) - ord('A')
        new_ans_idx = ord(new_key[q_idx]) - ord('A')
        correct_opt = opts[old_ans_idx]
        distractors = [opts[j] for j in range(4) if j != old_ans_idx]
        # Deterministic rotation of distractors per code & question for extra variety
        rot = (int(code) + q_idx) % 3
        distractors = distractors[rot:] + distractors[:rot]
        new_opts = [None] * 4
        new_opts[new_ans_idx] = correct_opt
        d_ptr = 0
        for j in range(4):
            if new_opts[j] is None:
                new_opts[j] = distractors[d_ptr]
                d_ptr += 1
        rebuilt = f"{cmd}{{{q_num}}}{{{q_text}}}{{{new_opts[0]}}}{{{new_opts[1]}}}{{{new_opts[2]}}}{{{new_opts[3]}}}"
        out.append(body[last:m.start()])
        out.append(rebuilt)
        last = end_pos
        q_idx += 1
    assert q_idx == 12, f"Code {code}: expected 12 TN, got {q_idx}"
    out.append(body[last:])
    return "".join(out)

def update_bai1_in_body(body, code, dk_dt=4):
    # Locate Bài 1 table
    m = re.search(
        r'(\\noindent\\textbf\{Bài 1 \(2,0 điểm\)\. Đặt tính rồi tính:\}.*?\\begin\{tabularx\}\{\\linewidth\}\{\|X\|X\|X\|X\|\}\s*\\hline\s*)(.*?)(\\hline\s*\\end\{tabularx\})',
        body, re.S
    )
    assert m, f"Bai 1 not found in code {code}"
    row1 = m.group(2).strip()
    # Replace \oDatTinh[4] with \oDatTinh[dk_dt]
    row1 = re.sub(r'\\oDatTinh\[\d+\]', f'\\\\oDatTinh[{dk_dt}]', row1)
    ex = EXTRA_DAT_TINH[code]
    row2 = (
        f"\\oDatTinh[{dk_dt}]{{e)}}{{{ex[0][0]}}} & \n"
        f"\\oDatTinh[{dk_dt}]{{f)}}{{{ex[1][0]}}} & \n"
        f"\\oDatTinh[{dk_dt}]{{g)}}{{{ex[2][0]}}} & \n"
        f"\\oDatTinh[{dk_dt}]{{h)}}{{{ex[3][0]}}} \\tabularnewline"
    )
    new_b1 = m.group(1) + row1 + "\n\\hline\n" + row2 + "\n" + m.group(3)
    return body[:m.start()] + new_b1 + body[m.end():]

def update_bai2_in_body(body, code, dk_x=3):
    m = re.search(r'% BÀI 2:.*?(?=\s*\\vspace\{[^}]+\}\s*\n\s*% BÀI 3:)', body, re.S)
    assert m, f"Bai 2 not found in code {code}"
    old_b2 = m.group(0)
    # Extract existing a, b, c, d
    found = {}
    for letter in ['a', 'b', 'c', 'd']:
        mm = re.search(rf'\\textbf\{{{letter}\)\}}\s*([^\n]+?)\\par', old_b2)
        assert mm, f"Missing {letter}) in Bai 2 of code {code}"
        found[letter] = mm.group(1).strip()
    ex = EXTRA_TIM_X[code]
    found['e'] = ex[0][0]
    found['f'] = ex[1][0]

    new_b2 = (
        "% BÀI 2: TÌM X (6 Ý - CHIA 3 CỘT)\n"
        "\\noindent\\textbf{Bài 2 (1,5 điểm). Tìm $x$:}\\par\\vspace{0.5mm}\n"
        "\\noindent\n"
        "\\begin{tabularx}{\\linewidth}{|X|X|X|}\n"
        "\\hline\n"
        f"\\oDatTinh[{dk_x}]{{a)}}{{{found['a']}}} & "
        f"\\oDatTinh[{dk_x}]{{b)}}{{{found['b']}}} & "
        f"\\oDatTinh[{dk_x}]{{c)}}{{{found['c']}}} \\tabularnewline\n"
        "\\hline\n"
        f"\\oDatTinh[{dk_x}]{{d)}}{{{found['d']}}} & "
        f"\\oDatTinh[{dk_x}]{{e)}}{{{found['e']}}} & "
        f"\\oDatTinh[{dk_x}]{{f)}}{{{found['f']}}} \\tabularnewline\n"
        "\\hline\n"
        "\\end{tabularx}"
    )
    return body[:m.start()] + new_b2 + body[m.end():]

def update_bai3_in_body(body, code):
    m = re.search(r'% BÀI 3:.*?(?=\s*\\vspace\{[^}]+\}\s*\n\s*% BÀI 4:)', body, re.S)
    assert m, f"Bai 3 not found in code {code}"
    items = UNIT_CONVERSIONS[code]
    assert len(items) == 12
    rows_tex = []
    for r in range(4):
        cells = []
        for c in range(3):
            idx = r * 3 + c
            lhs, unit, _ = items[idx]
            cells.append(f"\\textbf{{{idx+1})}} {lhs} $= \\dotfill\\,${unit}")
        rows_tex.append(" & ".join(cells) + r" \\[1.6mm]")
    # Remove extra spacing on last row
    rows_tex[-1] = rows_tex[-1].replace(r" \\[1.6mm]", r" \\")
    table_body = "\n    ".join(rows_tex)

    new_b3 = (
        "% BÀI 3: ĐỔI ĐƠN VỊ ĐO (12 Ý - CHIA 3 CỘT)\n"
        "\\khungBaiTap{%\n"
        "  \\textbf{Bài 3 (1,0 điểm). Viết số thích hợp vào chỗ chấm (Đổi đơn vị đo):}\\par\\vspace{0.8mm}\n"
        "  \\noindent\n"
        "  \\begin{tabularx}{\\linewidth}{@{}X@{\\hspace{4mm}}X@{\\hspace{4mm}}X@{}}\n"
        f"    {table_body}\n"
        "  \\end{tabularx}\n"
        "}"
    )
    return body[:m.start()] + new_b3 + body[m.end():]

def update_bai4_5_lines(body, dk4=13, dk5=9):
    body = re.sub(r'(% BÀI 4:.*?\\dongke\{)\d+(\})', rf'\g<1>{dk4}\g<2>', body, flags=re.S)
    body = re.sub(r'(% BÀI 5:.*?\\dongke\{)\d+(\})', rf'\g<1>{dk5}\g<2>', body, flags=re.S)
    return body

def build_full_tex(orig_tex, dk_dt=4, dk_x=3, dk4=12, dk5=9):
    parts = re.split(r'(% =+\s*\n% =+ MÃ ĐỀ: \d+ =+\s*\n% =+)', orig_tex)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        header = parts[i]
        code = re.search(r'MÃ ĐỀ:\s*(\d+)', header).group(1)
        body = parts[i + 1]
        body = permute_tn_in_body(body, code)
        body = update_bai1_in_body(body, code, dk_dt=dk_dt)
        body = update_bai2_in_body(body, code, dk_x=dk_x)
        body = update_bai3_in_body(body, code)
        body = update_bai4_5_lines(body, dk4=dk4, dk5=dk5)
        out.append(header)
        out.append(body)
    return "".join(out)

def check_margins(pdf_path):
    doc = pymupdf.open(pdf_path)
    margins = []
    for page in doc:
        pix = page.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        gray = np.mean(img, axis=2) if pix.n >= 3 else img[:, :, 0]
        ys = np.where(gray < 250)[0]
        m = ((pix.h - ys[-1]) / 150.0) * 25.4 if len(ys) else 0.0
        margins.append(m)
    doc.close()
    return margins

def update_dap_an_md(orig_tex):
    # Read existing DAP_AN_VA_THANG_DIEM.md to preserve Bài 1 a-d, Bài 2 a-d, Bài 4, Bài 5 text cleanly
    md_path = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM.md")
    with open(md_path, "r", encoding="utf-8") as f:
        old_md = f.read()

    # Extract each code's Bài 1 (a-d), Bài 2 (a-d), Bài 4, Bài 5 from old_md
    code_sections = {}
    splits = re.split(r'### 📌 MÃ ĐỀ:\s*(\d+)', old_md)
    for i in range(1, len(splits), 2):
        c = splits[i]
        sec = splits[i + 1]
        b1_lines = re.findall(r'^- [a-d]\).*$', sec, re.M)
        # Fix old typo in 506 a) 81.5 * 3.14 = 255.91
        if c == '506':
            b1_lines = [ln.replace('254{,}91', '255{,}91') for ln in b1_lines]
        b2_lines = re.findall(r'^- [a-d]\).*$', sec[sec.find('**Bài 2'):sec.find('**Bài 3')], re.M)
        b4_b5 = sec[sec.find('**Bài 4'):].strip().rstrip('-').strip()
        code_sections[c] = (b1_lines, b2_lines, b4_b5)

    topics = [
        "Nhận biết tâm, bán kính, đường kính của hình tròn",
        "Công thức tính chu vi hình tròn",
        "Tính chu vi hình tròn khi biết bán kính",
        "Tính chu vi hình tròn khi biết đường kính",
        "Tìm bán kính hoặc đường kính khi biết chu vi",
        "Công thức tính diện tích hình tròn",
        "Tính diện tích hình tròn khi biết bán kính",
        "Tính diện tích hình tròn khi biết đường kính",
        "Bài toán bánh xe lăn: Tính quãng đường sau N vòng",
        "Bài toán bánh xe lăn: Tính số vòng trên quãng đường",
        "Diện tích hình vành khuyên (giữa hai hình tròn)",
        "Diện tích phần tô đậm ghép giữa hình vuông và hình tròn",
    ]

    lines = [
        "# BẢNG ĐÁP ÁN & BAREM THANG ĐIỂM CHI TIẾT",
        "## PHIẾU BÀI TẬP CUỐI TUẦN -- TOÁN LỚP 5 (TUẦN 14)",
        "### Chủ đề: Đường tròn -- Chu vi & Diện tích hình tròn -- Đặt tính, Tìm $x$ & Đổi đơn vị đo",
        "### Bộ 7 Mã Đề: 501 -- 502 -- 503 -- 504 -- 505 -- 506 -- 507 (Lớp Toán Thầy Lĩnh)",
        "",
        "---",
        "",
        "## I. BẢNG ĐÁP ÁN TRẮC NGHIỆM (3,0 ĐIỂM -- 0,25 ĐIỂM/CÂU -- ĐÃ ĐA DẠNG HÓA 3A/3B/3C/3D)",
        "",
        "| Câu | Mã 501 | Mã 502 | Mã 503 | Mã 504 | Mã 505 | Mã 506 | Mã 507 | Nội dung kiến thức |",
        "| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |",
    ]
    codes = ['501', '502', '503', '504', '505', '506', '507']
    for q in range(12):
        row_keys = " | ".join(f"**{NEW_KEYS[c][q]}**" for c in codes)
        lines.append(f"| **{q+1}** | {row_keys} | {topics[q]} |")

    lines += ["", "---", "", "## II. BAREM ĐIỂM TỰ LUẬN (7,0 ĐIỂM)", ""]

    for c in codes:
        b1_old, b2_old, b4_b5 = code_sections[c]
        lines.append(f"### 📌 MÃ ĐỀ: {c}")
        lines.append("")
        lines.append("**Bài 1 (2,0 điểm -- 8 ý, mỗi ý 0,25 điểm): Đặt tính rồi tính**")
        for ln in b1_old:
            lines.append(ln.replace("*(0,5đ)*", "*(0,25đ)*"))
        for idx, letter in enumerate(['e', 'f', 'g', 'h']):
            expr, ans_dec = EXTRA_DAT_TINH[c][idx]
            expr_clean = expr.strip('$')
            lines.append(f"- {letter}) ${expr_clean} = \\mathbf{{{fmt_vn(ans_dec)}}}$ *(0,25đ)*")
        lines.append("")

        lines.append("**Bài 2 (1,5 điểm -- 6 ý chia 3 cột, mỗi ý 0,25 điểm): Tìm $x$**")
        for ln in b2_old:
            ln2 = re.sub(r'\*\(0,\d+đ\)\*', '*(0,25đ)*', ln)
            lines.append(ln2)
        for idx, letter in enumerate(['e', 'f']):
            _, _, step_md = EXTRA_TIM_X[c][idx]
            lines.append(f"- {letter}) {step_md} *(0,25đ)*")
        lines.append("")

        lines.append("**Bài 3 (1,0 điểm -- 12 câu đổi đơn vị đo chia 3 cột): Viết số thích hợp vào chỗ chấm**")
        u_items = UNIT_CONVERSIONS[c]
        for r in range(4):
            row_parts = []
            for col in range(3):
                idx = r * 3 + col
                lhs, unit, ans_s = u_items[idx]
                row_parts.append(f"**{idx+1})** {lhs} $= \\mathbf{{{ans_s.replace(',', '{,}')}}}\\,${unit}")
            lines.append("- " + " \\; | \\; ".join(row_parts))
        lines.append("")
        lines.append(b4_b5)
        lines.append("")
        lines.append("---")
        lines.append("")

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Updated {md_path} successfully!")

def main():
    # Use backup if it exists so re-runs are 100% idempotent
    if not os.path.exists(BACKUP_PATH):
        shutil.copy2(TEX_PATH, BACKUP_PATH)
    with open(BACKUP_PATH, "r", encoding="utf-8") as f:
        orig_tex = f.read()

    # Build & test layout parameters to keep strictly 14 pages & clean margins
    cfg = {"dk_dt": 4, "dk_x": 3, "dk4": 14, "dk5": 10}
    tex_out = build_full_tex(orig_tex, **cfg)
    with open(TEX_PATH, "w", encoding="utf-8") as f:
        f.write(tex_out)

    print("Compiling pdflatex (pass 1)...")
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_14_Toan5.tex"], cwd=CUR_DIR, capture_output=True)
    print("Compiling pdflatex (pass 2)...")
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_14_Toan5.tex"], cwd=CUR_DIR, capture_output=True)

    pdf_path = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan5.pdf")
    reader = pypdf.PdfReader(pdf_path)
    num_pages = len(reader.pages)
    margins = check_margins(pdf_path)
    print(f"Config {cfg} -> Total pages: {num_pages} (Target: 14)")
    for i, m in enumerate(margins, 1):
        print(f"  Page {i:02d}: bottom margin = {m:.2f} mm")

    # Export preview of Mã 501 (Page 1 & Page 2) + Mã 502 (Page 3)
    doc = pymupdf.open(pdf_path)
    if len(doc) >= 2:
        p1 = os.path.join(CUR_DIR, "page_1.png")
        p2 = os.path.join(CUR_DIR, "page_2.png")
        doc[0].get_pixmap(dpi=150).save(p1)
        doc[1].get_pixmap(dpi=150).save(p2)
        if os.path.exists(BRAIN_DIR):
            shutil.copy2(p1, os.path.join(BRAIN_DIR, "lop5_tuan14_p1.png"))
            shutil.copy2(p2, os.path.join(BRAIN_DIR, "lop5_tuan14_p2.png"))
        print(f"Saved previews {p1} and {p2}")
    doc.close()

    update_dap_an_md(orig_tex)

if __name__ == "__main__":
    main()
