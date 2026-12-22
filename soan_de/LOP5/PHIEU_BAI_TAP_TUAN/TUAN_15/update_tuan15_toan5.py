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
TEX_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan5.tex")
BACKUP_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan5_orig.tex.bak")

def fmt_vn(val):
    """Format Decimal to Vietnamese decimal string (comma, no trailing zeros)."""
    d = Decimal(str(val)).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', '{,}')
    return s

# Original answer key for all 7 codes in Tuan 15 (from DAP_AN_VA_THANG_DIEM.md)
OLD_KEY = ['A', 'B', 'A', 'C', 'B', 'A', 'B', 'C', 'A', 'B', 'A', 'B']

# 7 completely distinct, balanced answer keys (each has exactly 3A, 3B, 3C, 3D)
NEW_KEYS = {
    '501': ['B', 'D', 'C', 'A', 'D', 'B', 'A', 'C', 'B', 'D', 'C', 'A'],
    '502': ['C', 'A', 'D', 'B', 'A', 'C', 'D', 'B', 'A', 'C', 'B', 'D'],
    '503': ['D', 'C', 'A', 'B', 'C', 'D', 'B', 'A', 'D', 'B', 'A', 'C'],
    '504': ['A', 'B', 'D', 'C', 'B', 'A', 'C', 'D', 'C', 'A', 'D', 'B'],
    '505': ['C', 'D', 'B', 'A', 'D', 'C', 'A', 'B', 'B', 'A', 'D', 'C'],
    '506': ['B', 'A', 'C', 'D', 'A', 'D', 'C', 'B', 'D', 'C', 'A', 'B'],
    '507': ['D', 'B', 'A', 'C', 'C', 'B', 'D', 'A', 'A', 'D', 'B', 'C'],
}

for k, arr in NEW_KEYS.items():
    assert len(arr) == 12 and all(arr.count(ch) == 3 for ch in 'ABCD'), f"Unbalanced key {k}"

# 4 new Đặt tính items (e, f, g, h) per code: (expr_tex, decimal_answer)
# Every division yields an exact clean terminating decimal/integer!
EXTRA_DAT_TINH = {
    '501': [
        (r"$47{,}65 + 38{,}48$", Decimal("47.65") + Decimal("38.48")),
        (r"$86{,}4 - 39{,}75$", Decimal("86.4") - Decimal("39.75")),
        (r"$34{,}5 \times 2{,}6$", Decimal("34.5") * Decimal("2.6")),
        (r"$91{,}2 : 3{,}8$", Decimal("91.2") / Decimal("3.8")),
    ],
    '502': [
        (r"$53{,}84 + 29{,}67$", Decimal("53.84") + Decimal("29.67")),
        (r"$91{,}3 - 45{,}68$", Decimal("91.3") - Decimal("45.68")),
        (r"$26{,}4 \times 3{,}5$", Decimal("26.4") * Decimal("3.5")),
        (r"$86{,}4 : 3{,}6$", Decimal("86.4") / Decimal("3.6")),
    ],
    '503': [
        (r"$64{,}75 + 28{,}56$", Decimal("64.75") + Decimal("28.56")),
        (r"$83{,}2 - 47{,}65$", Decimal("83.2") - Decimal("47.65")),
        (r"$42{,}5 \times 1{,}8$", Decimal("42.5") * Decimal("1.8")),
        (r"$95{,}2 : 3{,}4$", Decimal("95.2") / Decimal("3.4")),
    ],
    '504': [
        (r"$58{,}94 + 34{,}78$", Decimal("58.94") + Decimal("34.78")),
        (r"$96{,}5 - 58{,}74$", Decimal("96.5") - Decimal("58.74")),
        (r"$36{,}8 \times 2{,}5$", Decimal("36.8") * Decimal("2.5")),
        (r"$109{,}2 : 4{,}2$", Decimal("109.2") / Decimal("4.2")),
    ],
    '505': [
        (r"$67{,}48 + 25{,}85$", Decimal("67.48") + Decimal("25.85")),
        (r"$89{,}4 - 52{,}68$", Decimal("89.4") - Decimal("52.68")),
        (r"$28{,}6 \times 3{,}5$", Decimal("28.6") * Decimal("3.5")),
        (r"$119{,}6 : 4{,}6$", Decimal("119.6") / Decimal("4.6")),
    ],
    '506': [
        (r"$74{,}56 + 38{,}79$", Decimal("74.56") + Decimal("38.79")),
        (r"$97{,}2 - 49{,}85$", Decimal("97.2") - Decimal("49.85")),
        (r"$46{,}5 \times 2{,}4$", Decimal("46.5") * Decimal("2.4")),
        (r"$129{,}6 : 5{,}4$", Decimal("129.6") / Decimal("5.4")),
    ],
    '507': [
        (r"$82{,}74 + 45{,}68$", Decimal("82.74") + Decimal("45.68")),
        (r"$105{,}3 - 67{,}85$", Decimal("105.3") - Decimal("67.85")),
        (r"$52{,}4 \times 2{,}5$", Decimal("52.4") * Decimal("2.5")),
        (r"$145{,}6 : 5{,}6$", Decimal("145.6") / Decimal("5.6")),
    ],
}

for code, items in EXTRA_DAT_TINH.items():
    # Ensure exact integer quotients for the 4th item (division)
    q = items[3][1]
    assert q == int(q), f"Non-integer division in {code}: {q}"

# 2 new Tìm x items (e, f) per code: (expr_tex, expected_decimal, steps_md)
EXTRA_TIM_X = {
    '501': [
        (r"$65{,}4 - x = 28{,}75$", Decimal("65.4") - Decimal("28.75"),
         r"$65{,}4 - x = 28{,}75 \implies x = 65{,}4 - 28{,}75 \implies \mathbf{x = 36{,}65}$"),
        (r"$x \times 2{,}4 + 5{,}6 = 24{,}8$", (Decimal("24.8") - Decimal("5.6")) / Decimal("2.4"),
         r"$x \times 2{,}4 = 24{,}8 - 5{,}6 = 19{,}2 \implies x = 19{,}2 : 2{,}4 \implies \mathbf{x = 8}$"),
    ],
    '502': [
        (r"$72{,}5 - x = 34{,}86$", Decimal("72.5") - Decimal("34.86"),
         r"$72{,}5 - x = 34{,}86 \implies x = 72{,}5 - 34{,}86 \implies \mathbf{x = 37{,}64}$"),
        (r"$x \times 3{,}2 - 4{,}8 = 24$", (Decimal("24") + Decimal("4.8")) / Decimal("3.2"),
         r"$x \times 3{,}2 = 24 + 4{,}8 = 28{,}8 \implies x = 28{,}8 : 3{,}2 \implies \mathbf{x = 9}$"),
    ],
    '503': [
        (r"$84{,}2 - x = 39{,}65$", Decimal("84.2") - Decimal("39.65"),
         r"$84{,}2 - x = 39{,}65 \implies x = 84{,}2 - 39{,}65 \implies \mathbf{x = 44{,}55}$"),
        (r"$x \times 2{,}5 + 8{,}5 = 38{,}5$", (Decimal("38.5") - Decimal("8.5")) / Decimal("2.5"),
         r"$x \times 2{,}5 = 38{,}5 - 8{,}5 = 30 \implies x = 30 : 2{,}5 \implies \mathbf{x = 12}$"),
    ],
    '504': [
        (r"$91{,}6 - x = 46{,}85$", Decimal("91.6") - Decimal("46.85"),
         r"$91{,}6 - x = 46{,}85 \implies x = 91{,}6 - 46{,}85 \implies \mathbf{x = 44{,}75}$"),
        (r"$x \times 1{,}8 + 7{,}4 = 29$", (Decimal("29") - Decimal("7.4")) / Decimal("1.8"),
         r"$x \times 1{,}8 = 29 - 7{,}4 = 21{,}6 \implies x = 21{,}6 : 1{,}8 \implies \mathbf{x = 12}$"),
    ],
    '505': [
        (r"$78{,}5 - x = 32{,}74$", Decimal("78.5") - Decimal("32.74"),
         r"$78{,}5 - x = 32{,}74 \implies x = 78{,}5 - 32{,}74 \implies \mathbf{x = 45{,}76}$"),
        (r"$x \times 3{,}5 - 9{,}5 = 32{,}5$", (Decimal("32.5") + Decimal("9.5")) / Decimal("3.5"),
         r"$x \times 3{,}5 = 32{,}5 + 9{,}5 = 42 \implies x = 42 : 3{,}5 \implies \mathbf{x = 12}$"),
    ],
    '506': [
        (r"$86{,}4 - x = 41{,}85$", Decimal("86.4") - Decimal("41.85"),
         r"$86{,}4 - x = 41{,}85 \implies x = 86{,}4 - 41{,}85 \implies \mathbf{x = 44{,}55}$"),
        (r"$x \times 4{,}2 + 6{,}4 = 48{,}4$", (Decimal("48.4") - Decimal("6.4")) / Decimal("4.2"),
         r"$x \times 4{,}2 = 48{,}4 - 6{,}4 = 42 \implies x = 42 : 4{,}2 \implies \mathbf{x = 10}$"),
    ],
    '507': [
        (r"$95{,}2 - x = 53{,}64$", Decimal("95.2") - Decimal("53.64"),
         r"$95{,}2 - x = 53{,}64 \implies x = 95{,}2 - 53{,}64 \implies \mathbf{x = 41{,}56}$"),
        (r"$x \times 2{,}8 - 6{,}4 = 35{,}6$", (Decimal("35.6") + Decimal("6.4")) / Decimal("2.8"),
         r"$x \times 2{,}8 = 35{,}6 + 6{,}4 = 42 \implies x = 42 : 2{,}8 \implies \mathbf{x = 15}$"),
    ],
}

# Verify EXTRA_TIM_X mathematically
assert EXTRA_TIM_X['501'][0][1] == Decimal("36.65") and EXTRA_TIM_X['501'][1][1] == Decimal("8")
assert EXTRA_TIM_X['502'][0][1] == Decimal("37.64") and EXTRA_TIM_X['502'][1][1] == Decimal("9")
assert EXTRA_TIM_X['503'][0][1] == Decimal("44.55") and EXTRA_TIM_X['503'][1][1] == Decimal("12")
assert EXTRA_TIM_X['504'][0][1] == Decimal("44.75") and EXTRA_TIM_X['504'][1][1] == Decimal("12")
assert EXTRA_TIM_X['505'][0][1] == Decimal("45.76") and EXTRA_TIM_X['505'][1][1] == Decimal("12")
assert EXTRA_TIM_X['506'][0][1] == Decimal("44.55") and EXTRA_TIM_X['506'][1][1] == Decimal("10")
assert EXTRA_TIM_X['507'][0][1] == Decimal("41.56") and EXTRA_TIM_X['507'][1][1] == Decimal("15")

# 12 Unit conversion items per code (4 length, 4 mass, 4 area) — fresh numbers distinct from Tuan 14!
UNIT_CONVERSIONS = {
    '501': [
        (r"$2{,}6\,\text{km}$", r"$\text{m}$", "2600"),
        (r"$3\,\text{m } 45\,\text{cm}$", r"$\text{m}$", "3,45"),
        (r"$840\,\text{m}$", r"$\text{km}$", "0,84"),
        (r"$7{,}2\,\text{dm}$", r"$\text{cm}$", "72"),
        (r"$3{,}2\,\text{tấn}$", r"$\text{kg}$", "3200"),
        (r"$6\,\text{tấn } 45\,\text{kg}$", r"$\text{tấn}$", "6,045"),
        (r"$720\,\text{g}$", r"$\text{kg}$", "0,72"),
        (r"$4{,}8\,\text{tạ}$", r"$\text{kg}$", "480"),
        (r"$3{,}4\,\text{ha}$", r"$\text{m}^2$", "34000"),
        (r"$5\,\text{m}^2\ 6\,\text{dm}^2$", r"$\text{m}^2$", "5,06"),
        (r"$360\,\text{cm}^2$", r"$\text{dm}^2$", "3,6"),
        (r"$1{,}6\,\text{km}^2$", r"$\text{ha}$", "160"),
    ],
    '502': [
        (r"$3{,}8\,\text{km}$", r"$\text{m}$", "3800"),
        (r"$6\,\text{m } 28\,\text{cm}$", r"$\text{m}$", "6,28"),
        (r"$520\,\text{m}$", r"$\text{km}$", "0,52"),
        (r"$5{,}4\,\text{dm}$", r"$\text{cm}$", "54"),
        (r"$4{,}5\,\text{tấn}$", r"$\text{kg}$", "4500"),
        (r"$5\,\text{tấn } 80\,\text{kg}$", r"$\text{tấn}$", "5,08"),
        (r"$640\,\text{g}$", r"$\text{kg}$", "0,64"),
        (r"$5{,}6\,\text{tạ}$", r"$\text{kg}$", "560"),
        (r"$4{,}2\,\text{ha}$", r"$\text{m}^2$", "42000"),
        (r"$7\,\text{m}^2\ 4\,\text{dm}^2$", r"$\text{m}^2$", "7,04"),
        (r"$420\,\text{cm}^2$", r"$\text{dm}^2$", "4,2"),
        (r"$2{,}3\,\text{km}^2$", r"$\text{ha}$", "230"),
    ],
    '503': [
        (r"$4{,}7\,\text{km}$", r"$\text{m}$", "4700"),
        (r"$5\,\text{m } 16\,\text{cm}$", r"$\text{m}$", "5,16"),
        (r"$680\,\text{m}$", r"$\text{km}$", "0,68"),
        (r"$8{,}6\,\text{dm}$", r"$\text{cm}$", "86"),
        (r"$2{,}9\,\text{tấn}$", r"$\text{kg}$", "2900"),
        (r"$8\,\text{tấn } 35\,\text{kg}$", r"$\text{tấn}$", "8,035"),
        (r"$480\,\text{g}$", r"$\text{kg}$", "0,48"),
        (r"$7{,}2\,\text{tạ}$", r"$\text{kg}$", "720"),
        (r"$5{,}5\,\text{ha}$", r"$\text{m}^2$", "55000"),
        (r"$9\,\text{m}^2\ 3\,\text{dm}^2$", r"$\text{m}^2$", "9,03"),
        (r"$540\,\text{cm}^2$", r"$\text{dm}^2$", "5,4"),
        (r"$2{,}8\,\text{km}^2$", r"$\text{ha}$", "280"),
    ],
    '504': [
        (r"$5{,}4\,\text{km}$", r"$\text{m}$", "5400"),
        (r"$8\,\text{m } 32\,\text{cm}$", r"$\text{m}$", "8,32"),
        (r"$740\,\text{m}$", r"$\text{km}$", "0,74"),
        (r"$6{,}5\,\text{dm}$", r"$\text{cm}$", "65"),
        (r"$5{,}8\,\text{tấn}$", r"$\text{kg}$", "5800"),
        (r"$4\,\text{tấn } 90\,\text{kg}$", r"$\text{tấn}$", "4,09"),
        (r"$860\,\text{g}$", r"$\text{kg}$", "0,86"),
        (r"$6{,}4\,\text{tạ}$", r"$\text{kg}$", "640"),
        (r"$6{,}2\,\text{ha}$", r"$\text{m}^2$", "62000"),
        (r"$3\,\text{m}^2\ 9\,\text{dm}^2$", r"$\text{m}^2$", "3,09"),
        (r"$680\,\text{cm}^2$", r"$\text{dm}^2$", "6,8"),
        (r"$3{,}4\,\text{km}^2$", r"$\text{ha}$", "340"),
    ],
    '505': [
        (r"$6{,}8\,\text{km}$", r"$\text{m}$", "6800"),
        (r"$7\,\text{m } 24\,\text{cm}$", r"$\text{m}$", "7,24"),
        (r"$460\,\text{m}$", r"$\text{km}$", "0,46"),
        (r"$4{,}9\,\text{dm}$", r"$\text{cm}$", "49"),
        (r"$3{,}7\,\text{tấn}$", r"$\text{kg}$", "3700"),
        (r"$9\,\text{tấn } 55\,\text{kg}$", r"$\text{tấn}$", "9,055"),
        (r"$580\,\text{g}$", r"$\text{kg}$", "0,58"),
        (r"$8{,}5\,\text{tạ}$", r"$\text{kg}$", "850"),
        (r"$7{,}6\,\text{ha}$", r"$\text{m}^2$", "76000"),
        (r"$6\,\text{m}^2\ 5\,\text{dm}^2$", r"$\text{m}^2$", "6,05"),
        (r"$720\,\text{cm}^2$", r"$\text{dm}^2$", "7,2"),
        (r"$3{,}6\,\text{km}^2$", r"$\text{ha}$", "360"),
    ],
    '506': [
        (r"$7{,}2\,\text{km}$", r"$\text{m}$", "7200"),
        (r"$4\,\text{m } 65\,\text{cm}$", r"$\text{m}$", "4,65"),
        (r"$350\,\text{m}$", r"$\text{km}$", "0,35"),
        (r"$9{,}2\,\text{dm}$", r"$\text{cm}$", "92"),
        (r"$6{,}4\,\text{tấn}$", r"$\text{kg}$", "6400"),
        (r"$3\,\text{tấn } 70\,\text{kg}$", r"$\text{tấn}$", "3,07"),
        (r"$390\,\text{g}$", r"$\text{kg}$", "0,39"),
        (r"$9{,}4\,\text{tạ}$", r"$\text{kg}$", "940"),
        (r"$8{,}5\,\text{ha}$", r"$\text{m}^2$", "85000"),
        (r"$8\,\text{m}^2\ 7\,\text{dm}^2$", r"$\text{m}^2$", "8,07"),
        (r"$860\,\text{cm}^2$", r"$\text{dm}^2$", "8,6"),
        (r"$4{,}2\,\text{km}^2$", r"$\text{ha}$", "420"),
    ],
    '507': [
        (r"$8{,}6\,\text{km}$", r"$\text{m}$", "8600"),
        (r"$9\,\text{m } 18\,\text{cm}$", r"$\text{m}$", "9,18"),
        (r"$920\,\text{m}$", r"$\text{km}$", "0,92"),
        (r"$3{,}8\,\text{dm}$", r"$\text{cm}$", "38"),
        (r"$8{,}2\,\text{tấn}$", r"$\text{kg}$", "8200"),
        (r"$7\,\text{tấn } 65\,\text{kg}$", r"$\text{tấn}$", "7,065"),
        (r"$450\,\text{g}$", r"$\text{kg}$", "0,45"),
        (r"$7{,}8\,\text{tạ}$", r"$\text{kg}$", "780"),
        (r"$9{,}4\,\text{ha}$", r"$\text{m}^2$", "94000"),
        (r"$4\,\text{m}^2\ 8\,\text{dm}^2$", r"$\text{m}^2$", "4,08"),
        (r"$950\,\text{cm}^2$", r"$\text{dm}^2$", "9,5"),
        (r"$5{,}4\,\text{km}^2$", r"$\text{ha}$", "540"),
    ],
}

# Clean Bài 5 expressions (fixing broken math-mode Vietnamese text in original Tuan 15)
CLEAN_BAI5 = {
    '501': r"$A = 0{,}1 + 0{,}2 + 0{,}3 + \dots + 0{,}9$",
    '502': r"$B = 1{,}25 \times 3{,}7 + 1{,}25 \times 6{,}3$",
    '503': r"$C = 0{,}25 \times 0{,}4 \times 8 \times 12{,}5$",
    '504': r"$D = 2{,}5 \times 4{,}8 + 2{,}5 \times 5{,}2$",
    '505': r"$E = 0{,}5 + 0{,}5 + 0{,}5 + 0{,}5 + 0{,}5 + 0{,}5$",
    '506': r"$F = 0{,}12 \times 5 + 0{,}12 \times 95$",
    '507': r"$G = 0{,}25 \times 1{,}2 + 0{,}25 \times 8{,}8$",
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

def update_student_info_box(body):
    old_box = (
        r"\begin{tabularx}{\linewidth}{|X|p{3.5cm}|}" + "\n"
        r"\hline" + "\n"
        r"\rule[-2mm]{0pt}{7.5mm}\textbf{Họ và tên:} \dotfill & \textbf{Lớp:} \makebox[2cm]{\dotfill} \\" + "\n"
        r"\hline" + "\n"
        r"\end{tabularx}"
    )
    new_box = (
        r"\begin{tabularx}{\linewidth}{|X|p{4.8cm}|}" + "\n"
        r"\hline" + "\n"
        r"\rule[-2mm]{0pt}{7.5mm}\textbf{Họ và tên:} \dotfill & \textbf{Mã học sinh:} \dotfill \\" + "\n"
        r"\hline" + "\n"
        r"\end{tabularx}"
    )
    assert old_box in body, "Student info box not found!"
    return body.replace(old_box, new_box, 1)

def permute_tn_in_body(body, code):
    new_key = NEW_KEYS[code]
    out = []
    last = 0
    q_idx = 0
    for m in re.finditer(r'\\cauTN(?:haiDong)?', body):
        args, end_pos = parse_cmd_args(body, m.end(), 6)
        q_num, q_text = args[0], args[1]
        opts = args[2:6]
        old_ans_idx = ord(OLD_KEY[q_idx]) - ord('A')
        new_ans_idx = ord(new_key[q_idx]) - ord('A')
        correct_opt = opts[old_ans_idx]
        distractors = [opts[j] for j in range(4) if j != old_ans_idx]
        rot = (int(code) + q_idx) % 3
        distractors = distractors[rot:] + distractors[:rot]
        new_opts = [None] * 4
        new_opts[new_ans_idx] = correct_opt
        d_ptr = 0
        for j in range(4):
            if new_opts[j] is None:
                new_opts[j] = distractors[d_ptr]
                d_ptr += 1
        # Use \cauTNhaiDong for Q1 & Q2 (long Vietnamese text / 4-term inequalities)
        # Use \cauTN (1 row of 4 options) for Q3..Q12 (short numbers/amounts) so Page 1 fits 8 Đặt tính cleanly!
        cmd = r'\cauTNhaiDong' if q_idx in (0, 1) else r'\cauTN'
        rebuilt = f"{cmd}{{{q_num}}}{{{q_text}}}{{{new_opts[0]}}}{{{new_opts[1]}}}{{{new_opts[2]}}}{{{new_opts[3]}}}"
        out.append(body[last:m.start()])
        out.append(rebuilt)
        last = end_pos
        q_idx += 1
    assert q_idx == 12, f"Code {code}: expected 12 TN, got {q_idx}"
    out.append(body[last:])
    return "".join(out)

def update_bai1_in_body(body, code, dk_dt=4):
    m = re.search(
        r'(\\noindent\\textbf\{Bài 1 \(2,0 điểm\)\. Đặt tính rồi tính:\}.*?\\begin\{tabularx\}\{\\linewidth\}\{\|X\|X\|X\|X\|\}\s*\\hline\s*)(.*?)(\\hline\s*\\end\{tabularx\})',
        body, re.S
    )
    assert m, f"Bai 1 not found in code {code}"
    row1 = m.group(2).strip()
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

def update_bai4_5_in_body(body, code, dk4=13, dk5=10):
    # Fix missing space typo in 506 Bài 4: "đáy$12$ m" -> "đáy $12$ m"
    body = body.replace("đáy$12$", "đáy $12$")
    # Update Bài 4 lines
    body = re.sub(r'(% BÀI 4:.*?\\dongke\{)\d+(\})', rf'\g<1>{dk4}\g<2>', body, flags=re.S)
    # Fix broken Bài 5 math-mode Vietnamese string & update Bài 5 lines
    clean_b5 = (
        f"% BÀI 5: TOÁN NÂNG CAO ({dk5} DÒNG KẺ)\n"
        "\\khungBaiTap{%\n"
        f"  \\textbf{{Bài 5 (1,0 điểm).}} Tính bằng cách thuận tiện nhất:\\par\\vspace{{0.5mm}}\\centerline{{{CLEAN_BAI5[code]}}}\n"
        "  \\par\\vspace{0.3mm}%\n"
        "  \\noindent\\textit{Bài làm:}\n"
        f"  \\dongke{{{dk5}}}\n"
        "}"
    )
    body = re.sub(r'% BÀI 5:.*?\n\\khungBaiTap\{.*?\n\}', lambda _: clean_b5, body, flags=re.S)
    if code == '502':
        # Trim 3 inter-box gaps on Page 2 slightly so bottom margin lands cleanly inside 10-15 mm
        p2_marker = "% -------------------- TRANG 2: MẶT SAU --------------------"
        idx = body.find(p2_marker)
        if idx != -1:
            body = body[:idx] + body[idx:].replace(r"\vspace{0.8mm}", r"\vspace{0.4mm}")
    return body

def build_full_tex(orig_tex, dk_dt=4, dk_x=3, dk4=13, dk5=10):
    parts = re.split(r'(% =+\s*\n% =+ MÃ ĐỀ: \d+ =+\s*\n% =+)', orig_tex)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        header = parts[i]
        code = re.search(r'MÃ ĐỀ:\s*(\d+)', header).group(1)
        body = parts[i + 1]
        body = update_student_info_box(body)
        body = permute_tn_in_body(body, code)
        body = update_bai1_in_body(body, code, dk_dt=dk_dt)
        body = update_bai2_in_body(body, code, dk_x=dk_x)
        body = update_bai3_in_body(body, code)
        body = update_bai4_5_in_body(body, code, dk4=dk4, dk5=dk5)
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

def update_dap_an_md():
    md_path = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM.md")
    md_bak = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM_orig.md.bak")
    if not os.path.exists(md_bak):
        shutil.copy2(md_path, md_bak)
    with open(md_bak, "r", encoding="utf-8") as f:
        old_md = f.read()

    code_sections = {}
    splits = re.split(r'### 📌 MÃ ĐỀ:\s*(\d+)', old_md)
    for i in range(1, len(splits), 2):
        c = splits[i]
        sec = splits[i + 1]
        b1_lines = re.findall(r'^- [a-d]\).*$', sec, re.M)
        b2_lines = re.findall(r'^- [a-d]\).*$', sec[sec.find('**Bài 2'):sec.find('**Bài 3')], re.M)
        b4_b5 = sec[sec.find('**Bài 4'):].strip().rstrip('-').strip().replace("đáy$12$", "đáy $12$")
        code_sections[c] = (b1_lines, b2_lines, b4_b5)

    topics = [
        "Đọc, viết và xác định giá trị theo hàng của số thập phân",
        "So sánh và sắp xếp các số thập phân",
        "Làm tròn số thập phân đến hàng phần mười",
        "Viết số đo diện tích dưới dạng số thập phân",
        "Kỹ năng tính toán với số thập phân",
        "Giá trị biểu thức phối hợp số thập phân",
        "Diện tích hình tam giác",
        "Diện tích hình thang",
        "Chu vi và diện tích hình tròn",
        "Tính diện tích hình phẳng hỗn hợp",
        "Bài toán thực tế lát sàn / trồng cỏ",
        "Bài toán chi phí và tiền công thực tế",
    ]

    lines = [
        "# BẢNG ĐÁP ÁN & BAREM THANG ĐIỂM CHI TIẾT",
        "## PHIẾU BÀI TẬP CUỐI TUẦN -- TOÁN LỚP 5 (TUẦN 15)",
        "### Chủ đề: Luyện tập chung hình phẳng -- Ôn tập số thập phân -- Đặt tính, Tìm $x$ & Đổi đơn vị đo",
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
    if not os.path.exists(BACKUP_PATH):
        shutil.copy2(TEX_PATH, BACKUP_PATH)
    with open(BACKUP_PATH, "r", encoding="utf-8") as f:
        orig_tex = f.read()

    cfg = {"dk_dt": 4, "dk_x": 3, "dk4": 13, "dk5": 10}
    tex_out = build_full_tex(orig_tex, **cfg)
    with open(TEX_PATH, "w", encoding="utf-8") as f:
        f.write(tex_out)

    for pass_no in (1, 2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_15_Toan5.tex"],
            cwd=CUR_DIR, capture_output=True, text=True, errors="replace"
        )
        if pass_no == 2 and res.returncode != 0:
            print("pdflatex error:", res.stdout[-1200:])

    pdf_path = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan5.pdf")
    reader = pypdf.PdfReader(pdf_path)
    num_pages = len(reader.pages)
    margins = check_margins(pdf_path)
    print(f"Config {cfg} -> Total pages: {num_pages} (Target: 14)")
    for i, m in enumerate(margins, 1):
        print(f"  Page {i:02d}: bottom margin = {m:.2f} mm")

    doc = pymupdf.open(pdf_path)
    if len(doc) >= 2:
        doc[0].get_pixmap(dpi=150).save(os.path.join(CUR_DIR, "page_1.png"))
        doc[1].get_pixmap(dpi=150).save(os.path.join(CUR_DIR, "page_2.png"))
    doc.close()

    for ext in (".aux", ".log"):
        p = os.path.join(CUR_DIR, f"Phieu_Bai_Tap_Tuan_15_Toan5{ext}")
        if os.path.exists(p):
            os.remove(p)

    update_dap_an_md()

if __name__ == "__main__":
    main()
