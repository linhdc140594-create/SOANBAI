# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
BRAIN_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\0c8f089e-0c5d-4300-ba60-02f73af7a436"
TEX_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan4.tex")
BACKUP_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan4_orig.tex.bak")
MD_PATH = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM.md")
MD_BACKUP_PATH = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM_orig.md.bak")

def fmt_int(n):
    """Format integer with thin space \, for thousands in LaTeX."""
    s = f"{int(n):,}".replace(",", r"\,")
    return s

def fmt_int_plain(n):
    return f"{int(n):,}".replace(",", " ")

# -------------------------------------------------------------------------
# 1. EXTRA 4 ĐẶT TÍNH RỒI TÍNH (e, f, g, h) cho 7 mã đề 401-407 (100% số tự nhiên)
# -------------------------------------------------------------------------
EXTRA_DAT_TINH = {
    '401': [
        (r"$428\,567 + 195\,846$", 428567 + 195846),
        (r"$860\,425 - 274\,658$", 860425 - 274658),
        (r"$23\,418 \times 6$", 23418 * 6),
        (r"$65\,394 : 7$", 65394 // 7),
    ],
    '402': [
        (r"$516\,784 + 284\,539$", 516784 + 284539),
        (r"$912\,340 - 458\,675$", 912340 - 458675),
        (r"$18\,625 \times 7$", 18625 * 7),
        (r"$74\,296 : 8$", 74296 // 8),
    ],
    '403': [
        (r"$379\,648 + 452\,785$", 379648 + 452785),
        (r"$835\,210 - 369\,548$", 835210 - 369548),
        (r"$26\,345 \times 4$", 26345 * 4),
        (r"$58\,464 : 6$", 58464 // 6),
    ],
    '404': [
        (r"$645\,293 + 187\,859$", 645293 + 187859),
        (r"$904\,620 - 528\,765$", 904620 - 528765),
        (r"$19\,472 \times 8$", 19472 * 8),
        (r"$82\,548 : 9$", 82548 // 9),
    ],
    '405': [
        (r"$492\,836 + 348\,579$", 492836 + 348579),
        (r"$781\,450 - 295\,684$", 781450 - 295684),
        (r"$27\,164 \times 5$", 27164 * 5),
        (r"$45\,738 : 6$", 45738 // 6),
    ],
    '406': [
        (r"$568\,472 + 275\,869$", 568472 + 275869),
        (r"$850\,315 - 384\,769$", 850315 - 384769),
        (r"$21\,835 \times 6$", 21835 * 6),
        (r"$67\,431 : 7$", 67431 // 7),
    ],
    '407': [
        (r"$384\,956 + 467\,388$", 384956 + 467388),
        (r"$923\,540 - 476\,895$", 923540 - 476895),
        (r"$17\,584 \times 9$", 17584 * 9),
        (r"$76\,352 : 8$", 76352 // 8),
    ],
}

# Verify exact divisibility of all h) items!
assert 65394 % 7 == 0 and 74296 % 8 == 0 and 58464 % 6 == 0 and 82548 % 9 == 0
assert 45738 % 6 == 0 and 67431 % 7 == 0 and 76352 % 8 == 0

# -------------------------------------------------------------------------
# 2. EXTRA 2 TÌM X (e, f) cho 7 mã đề -> Tổng 6 ý chia 3 cột
# -------------------------------------------------------------------------
EXTRA_TIM_X = {
    '401': [
        (r"$x \times 6 = 45\,120$", 7520, r"$x = 45\,120 : 6 \implies \mathbf{x = 7\,520}$"),
        (r"$x \times 4 + 1\,200 = 9\,600$", 2100, r"$x \times 4 = 8\,400 \implies \mathbf{x = 2\,100}$"),
    ],
    '402': [
        (r"$x \times 7 = 58\,240$", 8320, r"$x = 58\,240 : 7 \implies \mathbf{x = 8\,320}$"),
        (r"$x \times 5 + 1\,500 = 14\,000$", 2500, r"$x \times 5 = 12\,500 \implies \mathbf{x = 2\,500}$"),
    ],
    '403': [
        (r"$x \times 8 = 67\,360$", 8420, r"$x = 67\,360 : 8 \implies \mathbf{x = 8\,420}$"),
        (r"$x \times 6 - 1\,800 = 10\,200$", 2000, r"$x \times 6 = 12\,000 \implies \mathbf{x = 2\,000}$"),
    ],
    '404': [
        (r"$x \times 9 = 74\,160$", 8240, r"$x = 74\,160 : 9 \implies \mathbf{x = 8\,240}$"),
        (r"$x \times 5 - 2\,400 = 12\,600$", 3000, r"$x \times 5 = 15\,000 \implies \mathbf{x = 3\,000}$"),
    ],
    '405': [
        (r"$x \times 5 = 48\,650$", 9730, r"$x = 48\,650 : 5 \implies \mathbf{x = 9\,730}$"),
        (r"$x \times 4 + 2\,600 = 11\,400$", 2200, r"$x \times 4 = 8\,800 \implies \mathbf{x = 2\,200}$"),
    ],
    '406': [
        (r"$x \times 6 = 56\,160$", 9360, r"$x = 56\,160 : 6 \implies \mathbf{x = 9\,360}$"),
        (r"$x \times 7 - 1\,400 = 19\,600$", 3000, r"$x \times 7 = 21\,000 \implies \mathbf{x = 3\,000}$"),
    ],
    '407': [
        (r"$x \times 8 = 73\,200$", 9150, r"$x = 73\,200 : 8 \implies \mathbf{x = 9\,150}$"),
        (r"$x \times 6 + 3\,200 = 15\,800$", 2100, r"$x \times 6 = 12\,600 \implies \mathbf{x = 2\,100}$"),
    ],
}
assert 45120 // 6 == 7520 and (9600 - 1200) // 4 == 2100
assert 58240 // 7 == 8320 and (14000 - 1500) // 5 == 2500
assert 67360 // 8 == 8420 and (10200 + 1800) // 6 == 2000
assert 74160 // 9 == 8240 and (12600 + 2400) // 5 == 3000
assert 48650 // 5 == 9730 and (11400 - 2600) // 4 == 2200
assert 56160 // 6 == 9360 and (19600 + 1400) // 7 == 3000
assert 73200 // 8 == 9150 and (15800 - 3200) // 6 == 2100

# -------------------------------------------------------------------------
# 3. EXTRA 8 ĐỔI ĐƠN VỊ ĐO (5..12) kết hợp 4 câu cũ (1..4) -> 12 câu chia 3 cột
# -------------------------------------------------------------------------
EXTRA_UNITS = {
    '401': [
        (r"$6\,\text{tạ}\,35\,\text{kg}$", r"$\text{kg}$", "635"),
        (r"$8\,\text{yến}\,5\,\text{kg}$", r"$\text{kg}$", "85"),
        (r"$3\,500\,\text{kg}$", r"$\text{tạ}$", "35"),
        (r"$4\,\text{dm}^2\,25\,\text{cm}^2$", r"$\text{cm}^2$", "425"),
        (r"$9\,\text{m}^2\,6\,\text{dm}^2$", r"$\text{dm}^2$", "906"),
        (r"$5\,000\,\text{cm}^2$", r"$\text{dm}^2$", "50"),
        (r"$3\,\text{giờ}\,20\,\text{phút}$", r"$\text{phút}$", "200"),
        (r"$2\,\text{ngày}\,6\,\text{giờ}$", r"$\text{giờ}$", "54"),
    ],
    '402': [
        (r"$8\,\text{tạ}\,42\,\text{kg}$", r"$\text{kg}$", "842"),
        (r"$7\,\text{yến}\,9\,\text{kg}$", r"$\text{kg}$", "79"),
        (r"$4\,800\,\text{kg}$", r"$\text{tạ}$", "48"),
        (r"$6\,\text{dm}^2\,18\,\text{cm}^2$", r"$\text{cm}^2$", "618"),
        (r"$5\,\text{m}^2\,8\,\text{dm}^2$", r"$\text{dm}^2$", "508"),
        (r"$7\,000\,\text{cm}^2$", r"$\text{dm}^2$", "70"),
        (r"$4\,\text{giờ}\,15\,\text{phút}$", r"$\text{phút}$", "255"),
        (r"$3\,\text{ngày}\,4\,\text{giờ}$", r"$\text{giờ}$", "76"),
    ],
    '403': [
        (r"$5\,\text{tạ}\,76\,\text{kg}$", r"$\text{kg}$", "576"),
        (r"$9\,\text{yến}\,4\,\text{kg}$", r"$\text{kg}$", "94"),
        (r"$6\,200\,\text{kg}$", r"$\text{tạ}$", "62"),
        (r"$7\,\text{dm}^2\,34\,\text{cm}^2$", r"$\text{cm}^2$", "734"),
        (r"$8\,\text{m}^2\,5\,\text{dm}^2$", r"$\text{dm}^2$", "805"),
        (r"$9\,000\,\text{cm}^2$", r"$\text{dm}^2$", "90"),
        (r"$2\,\text{giờ}\,45\,\text{phút}$", r"$\text{phút}$", "165"),
        (r"$2\,\text{ngày}\,12\,\text{giờ}$", r"$\text{giờ}$", "60"),
    ],
    '404': [
        (r"$9\,\text{tạ}\,28\,\text{kg}$", r"$\text{kg}$", "928"),
        (r"$6\,\text{yến}\,8\,\text{kg}$", r"$\text{kg}$", "68"),
        (r"$5\,400\,\text{kg}$", r"$\text{tạ}$", "54"),
        (r"$5\,\text{dm}^2\,60\,\text{cm}^2$", r"$\text{cm}^2$", "560"),
        (r"$4\,\text{m}^2\,9\,\text{dm}^2$", r"$\text{dm}^2$", "409"),
        (r"$8\,000\,\text{cm}^2$", r"$\text{dm}^2$", "80"),
        (r"$5\,\text{giờ}\,10\,\text{phút}$", r"$\text{phút}$", "310"),
        (r"$3\,\text{ngày}\,8\,\text{giờ}$", r"$\text{giờ}$", "80"),
    ],
    '405': [
        (r"$4\,\text{tạ}\,85\,\text{kg}$", r"$\text{kg}$", "485"),
        (r"$5\,\text{yến}\,6\,\text{kg}$", r"$\text{kg}$", "56"),
        (r"$7\,600\,\text{kg}$", r"$\text{tạ}$", "76"),
        (r"$8\,\text{dm}^2\,45\,\text{cm}^2$", r"$\text{cm}^2$", "845"),
        (r"$6\,\text{m}^2\,7\,\text{dm}^2$", r"$\text{dm}^2$", "607"),
        (r"$4\,000\,\text{cm}^2$", r"$\text{dm}^2$", "40"),
        (r"$3\,\text{giờ}\,35\,\text{phút}$", r"$\text{phút}$", "215"),
        (r"$2\,\text{ngày}\,10\,\text{giờ}$", r"$\text{giờ}$", "58"),
    ],
    '406': [
        (r"$7\,\text{tạ}\,19\,\text{kg}$", r"$\text{kg}$", "719"),
        (r"$4\,\text{yến}\,7\,\text{kg}$", r"$\text{kg}$", "47"),
        (r"$8\,500\,\text{kg}$", r"$\text{tạ}$", "85"),
        (r"$9\,\text{dm}^2\,12\,\text{cm}^2$", r"$\text{cm}^2$", "912"),
        (r"$7\,\text{m}^2\,4\,\text{dm}^2$", r"$\text{dm}^2$", "704"),
        (r"$6\,000\,\text{cm}^2$", r"$\text{dm}^2$", "60"),
        (r"$4\,\text{giờ}\,25\,\text{phút}$", r"$\text{phút}$", "265"),
        (r"$3\,\text{ngày}\,6\,\text{giờ}$", r"$\text{giờ}$", "78"),
    ],
    '407': [
        (r"$3\,\text{tạ}\,92\,\text{kg}$", r"$\text{kg}$", "392"),
        (r"$8\,\text{yến}\,3\,\text{kg}$", r"$\text{kg}$", "83"),
        (r"$9\,300\,\text{kg}$", r"$\text{tạ}$", "93"),
        (r"$3\,\text{dm}^2\,75\,\text{cm}^2$", r"$\text{cm}^2$", "375"),
        (r"$5\,\text{m}^2\,3\,\text{dm}^2$", r"$\text{dm}^2$", "503"),
        (r"$3\,000\,\text{cm}^2$", r"$\text{dm}^2$", "30"),
        (r"$5\,\text{giờ}\,30\,\text{phút}$", r"$\text{phút}$", "330"),
        (r"$2\,\text{ngày}\,15\,\text{giờ}$", r"$\text{giờ}$", "63"),
    ],
}

# -------------------------------------------------------------------------
# 4. BÀI 4: 2 BÀI TOÁN GIẢI RIÊNG BIỆT Ở 2 CỘT (CHUẨN TOÁN LỚP 4 - SỐ TỰ NHIÊN)
# Left col = Bài 4a (Tổng - Hiệu), Right col = Bài 4b (Chu vi & Diện tích HCN)
# -------------------------------------------------------------------------
BAI_4_DATA = {
    '401': {
        'a_de': r"Hai kho chứa tất cả $450$ tấn thóc. Kho thứ nhất chứa nhiều hơn kho thứ hai $70$ tấn thóc. Hỏi mỗi kho chứa bao nhiêu tấn thóc?",
        'a_sol': "Kho thứ nhất: $(450 + 70) : 2 = 260$ (tấn); Kho thứ hai: $260 - 70 = 190$ (tấn).",
        'b_de': r"Một mảnh vườn hình chữ nhật có chu vi $120\,\text{m}$, chiều dài hơn chiều rộng $14\,\text{m}$. Tính diện tích mảnh vườn đó.",
        'b_sol': "Nửa chu vi: $120 : 2 = 60$ (m); Dài: $(60+14):2 = 37$ (m); Rộng: $37 - 14 = 23$ (m); Diện tích: $37 \\times 23 = 851$ (m$^2$).",
    },
    '402': {
        'a_de': r"Cả hai lớp 4A và 4B quyên góp được $380$ quyển vở. Lớp 4A góp nhiều hơn lớp 4B là $44$ quyển vở. Hỏi mỗi lớp góp bao nhiêu quyển vở?",
        'a_sol': "Lớp 4A: $(380 + 44) : 2 = 212$ (quyển); Lớp 4B: $212 - 44 = 168$ (quyển).",
        'b_de': r"Một thửa ruộng hình chữ nhật có chu vi $140\,\text{m}$, chiều dài hơn chiều rộng $16\,\text{m}$. Tính diện tích thửa ruộng đó.",
        'b_sol': "Nửa chu vi: $140 : 2 = 70$ (m); Dài: $(70+16):2 = 43$ (m); Rộng: $43 - 16 = 27$ (m); Diện tích: $43 \\times 27 = 1\\,161$ (m$^2$).",
    },
    '403': {
        'a_de': r"Hai thùng đựng tất cả $260$ lít dầu. Thùng thứ nhất đựng nhiều hơn thùng thứ hai $36$ lít dầu. Hỏi mỗi thùng đựng bao nhiêu lít dầu?",
        'a_sol': "Thùng thứ nhất: $(260 + 36) : 2 = 148$ (lít); Thùng thứ hai: $148 - 36 = 112$ (lít).",
        'b_de': r"Một sân chơi hình chữ nhật có chu vi $100\,\text{m}$, chiều dài hơn chiều rộng $12\,\text{m}$. Tính diện tích sân chơi đó.",
        'b_sol': "Nửa chu vi: $100 : 2 = 50$ (m); Dài: $(50+12):2 = 31$ (m); Rộng: $31 - 12 = 19$ (m); Diện tích: $31 \\times 19 = 589$ (m$^2$).",
    },
    '404': {
        'a_de': r"Một trường tiểu học có $640$ học sinh. Số học sinh nữ ít hơn số học sinh nam là $48$ em. Hỏi trường có bao nhiêu học sinh nam, bao nhiêu học sinh nữ?",
        'a_sol': "Học sinh nam: $(640 + 48) : 2 = 344$ (em); Học sinh nữ: $344 - 48 = 296$ (em).",
        'b_de': r"Một khu đất hình chữ nhật có chu vi $160\,\text{m}$, chiều dài hơn chiều rộng $18\,\text{m}$. Tính diện tích khu đất đó.",
        'b_sol': "Nửa chu vi: $160 : 2 = 80$ (m); Dài: $(80+18):2 = 49$ (m); Rộng: $49 - 18 = 31$ (m); Diện tích: $49 \\times 31 = 1\\,519$ (m$^2$).",
    },
    '405': {
        'a_de': r"Hai đội công nhân sửa được $520\,\text{m}$ đường. Đội thứ nhất sửa được nhiều hơn đội thứ hai $64\,\text{m}$. Hỏi mỗi đội sửa được bao nhiêu mét đường?",
        'a_sol': "Đội 1: $(520 + 64) : 2 = 292$ (m); Đội 2: $292 - 64 = 228$ (m).",
        'b_de': r"Một vườn hoa hình chữ nhật có chu vi $110\,\text{m}$, chiều dài hơn chiều rộng $15\,\text{m}$. Tính diện tích vườn hoa đó.",
        'b_sol': "Nửa chu vi: $110 : 2 = 55$ (m); Dài: $(55+15):2 = 35$ (m); Rộng: $35 - 15 = 20$ (m); Diện tích: $35 \\times 20 = 700$ (m$^2$).",
    },
    '406': {
        'a_de': r"Hai xe chở tất cả $420$ bao gạo. Xe thứ nhất chở ít hơn xe thứ hai $56$ bao gạo. Hỏi mỗi xe chở bao nhiêu bao gạo?",
        'a_sol': "Xe thứ hai: $(420 + 56) : 2 = 238$ (bao); Xe thứ nhất: $238 - 56 = 182$ (bao).",
        'b_de': r"Một bãi cỏ hình chữ nhật có chu vi $130\,\text{m}$, chiều dài hơn chiều rộng $15\,\text{m}$. Tính diện tích bãi cỏ đó.",
        'b_sol': "Nửa chu vi: $130 : 2 = 65$ (m); Dài: $(65+15):2 = 40$ (m); Rộng: $40 - 15 = 25$ (m); Diện tích: $40 \\times 25 = 1\\,000$ (m$^2$).",
    },
    '407': {
        'a_de': r"Cả hai ngày cửa hàng bán được $580\,\text{kg}$ đường. Ngày thứ nhất bán nhiều hơn ngày thứ hai $84\,\text{kg}$. Hỏi mỗi ngày bán được bao nhiêu ki-lô-gam đường?",
        'a_sol': "Ngày 1: $(580 + 84) : 2 = 332$ (kg); Ngày 2: $332 - 84 = 248$ (kg).",
        'b_de': r"Một sân bóng mini hình chữ nhật có chu vi $150\,\text{m}$, chiều dài hơn chiều rộng $19\,\text{m}$. Tính diện tích sân bóng đó.",
        'b_sol': "Nửa chu vi: $150 : 2 = 75$ (m); Dài: $(75+19):2 = 47$ (m); Rộng: $47 - 19 = 28$ (m); Diện tích: $47 \\times 28 = 1\\,316$ (m$^2$).",
    },
}

# Verify all Bài 4 arithmetic!
assert (450+70)//2 == 260 and 37*23 == 851
assert (380+44)//2 == 212 and 43*27 == 1161
assert (260+36)//2 == 148 and 31*19 == 589
assert (640+48)//2 == 344 and 49*31 == 1519
assert (520+64)//2 == 292 and 35*20 == 700
assert (420+56)//2 == 238 and 40*25 == 1000
assert (580+84)//2 == 332 and 47*28 == 1316

# -------------------------------------------------------------------------
# 5. BÀI 5 (HÌNH HỌC LỚP 4 CÓ HÌNH VẼ TikZ SẮC NÉT)
# Dạng 1 (401, 403, 405, 407): Hình chữ nhật ABCD khoét hình vuông ở giữa (cạnh vuông góc + diện tích tô đậm)
# Dạng 2 (402, 404, 406): Hình chữ L ghép từ HCN ABED và HV EFCG (đếm góc vuông + diện tích hình ghép)
# -------------------------------------------------------------------------
BAI_5_DATA = {
    '401': {
        'type': 'rect_hole', 'L': 18, 'W': 12, 'a': 6,
        'de': r"Quan sát hình chữ nhật $ABCD$ có kích thước $18\,\text{cm} \times 12\,\text{cm}$, bên trong khoét bỏ một hình vuông cạnh $6\,\text{cm}$ như hình bên. a) Kể tên $2$ cặp cạnh vuông góc của hình chữ nhật $ABCD$. b) Tính diện tích phần tô đậm.",
        'fig': r"\hinhCNKhoetHV{18\,\text{cm}}{12\,\text{cm}}{6\,\text{cm}}",
        'sol': r"a) Hai cặp cạnh vuông góc: $AB \perp BC$ và $AD \perp DC$ (hoặc $AB \perp AD$, $BC \perp CD$). b) $S_{\text{HCN}} = 18 \times 12 = 216\,\text{cm}^2$; $S_{\text{HV}} = 6 \times 6 = 36\,\text{cm}^2$; $S_{\text{tô đậm}} = 216 - 36 = \mathbf{180\,\text{cm}^2}$.",
    },
    '402': {
        'type': 'L_shape', 'L': 16, 'W': 8, 'a': 6,
        'de': r"Cho hình tô đậm ghép từ hình chữ nhật $ABED$ ($16\,\text{cm} \times 8\,\text{cm}$) và hình vuông $EGFC$ (cạnh $6\,\text{cm}$) như hình bên. a) Kể tên $2$ cặp cạnh vuông góc có trong hình. b) Tính tổng diện tích hình tô đậm.",
        'fig': r"\hinhGhepChuL{16\,\text{cm}}{8\,\text{cm}}{6\,\text{cm}}",
        'sol': r"a) Hai cặp cạnh vuông góc: $AB \perp BE$ và $AD \perp DE$ (hoặc $GF \perp FC$, $FC \perp CE$). b) $S_{ABED} = 16 \times 8 = 128\,\text{cm}^2$; $S_{EGFC} = 6 \times 6 = 36\,\text{cm}^2$; $S_{\text{tô đậm}} = 128 + 36 = \mathbf{164\,\text{cm}^2}$.",
    },
    '403': {
        'type': 'rect_hole', 'L': 20, 'W': 14, 'a': 8,
        'de': r"Quan sát hình chữ nhật $ABCD$ có kích thước $20\,\text{cm} \times 14\,\text{cm}$, bên trong khoét bỏ một hình vuông cạnh $8\,\text{cm}$ như hình bên. a) Kể tên $2$ cặp cạnh vuông góc của hình chữ nhật $ABCD$. b) Tính diện tích phần tô đậm.",
        'fig': r"\hinhCNKhoetHV{20\,\text{cm}}{14\,\text{cm}}{8\,\text{cm}}",
        'sol': r"a) Hai cặp cạnh vuông góc: $AB \perp BC$ và $AD \perp DC$. b) $S_{\text{HCN}} = 20 \times 14 = 280\,\text{cm}^2$; $S_{\text{HV}} = 8 \times 8 = 64\,\text{cm}^2$; $S_{\text{tô đậm}} = 280 - 64 = \mathbf{216\,\text{cm}^2}$.",
    },
    '404': {
        'type': 'L_shape', 'L': 15, 'W': 9, 'a': 7,
        'de': r"Cho hình tô đậm ghép từ hình chữ nhật $ABED$ ($15\,\text{cm} \times 9\,\text{cm}$) và hình vuông $EGFC$ (cạnh $7\,\text{cm}$) như hình bên. a) Kể tên $2$ cặp cạnh vuông góc có trong hình. b) Tính tổng diện tích hình tô đậm.",
        'fig': r"\hinhGhepChuL{15\,\text{cm}}{9\,\text{cm}}{7\,\text{cm}}",
        'sol': r"a) Hai cặp cạnh vuông góc: $AB \perp BE$ và $AD \perp DE$ (hoặc $GF \perp FC$, $FC \perp CE$). b) $S_{ABED} = 15 \times 9 = 135\,\text{cm}^2$; $S_{EGFC} = 7 \times 7 = 49\,\text{cm}^2$; $S_{\text{tô đậm}} = 135 + 49 = \mathbf{184\,\text{cm}^2}$.",
    },
    '405': {
        'type': 'rect_hole', 'L': 22, 'W': 15, 'a': 7,
        'de': r"Quan sát hình chữ nhật $ABCD$ có kích thước $22\,\text{cm} \times 15\,\text{cm}$, bên trong khoét bỏ một hình vuông cạnh $7\,\text{cm}$ như hình bên. a) Kể tên $2$ cặp cạnh vuông góc của hình chữ nhật $ABCD$. b) Tính diện tích phần tô đậm.",
        'fig': r"\hinhCNKhoetHV{22\,\text{cm}}{15\,\text{cm}}{7\,\text{cm}}",
        'sol': r"a) Hai cặp cạnh vuông góc: $AB \perp BC$ và $AD \perp DC$. b) $S_{\text{HCN}} = 22 \times 15 = 330\,\text{cm}^2$; $S_{\text{HV}} = 7 \times 7 = 49\,\text{cm}^2$; $S_{\text{tô đậm}} = 330 - 49 = \mathbf{281\,\text{cm}^2}$.",
    },
    '406': {
        'type': 'L_shape', 'L': 18, 'W': 10, 'a': 8,
        'de': r"Cho hình tô đậm ghép từ hình chữ nhật $ABED$ ($18\,\text{cm} \times 10\,\text{cm}$) và hình vuông $EGFC$ (cạnh $8\,\text{cm}$) như hình bên. a) Kể tên $2$ cặp cạnh vuông góc có trong hình. b) Tính tổng diện tích hình tô đậm.",
        'fig': r"\hinhGhepChuL{18\,\text{cm}}{10\,\text{cm}}{8\,\text{cm}}",
        'sol': r"a) Hai cặp cạnh vuông góc: $AB \perp BE$ và $AD \perp DE$ (hoặc $GF \perp FC$, $FC \perp CE$). b) $S_{ABED} = 18 \times 10 = 180\,\text{cm}^2$; $S_{EGFC} = 8 \times 8 = 64\,\text{cm}^2$; $S_{\text{tô đậm}} = 180 + 64 = \mathbf{244\,\text{cm}^2}$.",
    },
    '407': {
        'type': 'rect_hole', 'L': 25, 'W': 16, 'a': 9,
        'de': r"Quan sát hình chữ nhật $ABCD$ có kích thước $25\,\text{cm} \times 16\,\text{cm}$, bên trong khoét bỏ một hình vuông cạnh $9\,\text{cm}$ như hình bên. a) Kể tên $2$ cặp cạnh vuông góc của hình chữ nhật $ABCD$. b) Tính diện tích phần tô đậm.",
        'fig': r"\hinhCNKhoetHV{25\,\text{cm}}{16\,\text{cm}}{9\,\text{cm}}",
        'sol': r"a) Hai cặp cạnh vuông góc: $AB \perp BC$ và $AD \perp DC$. b) $S_{\text{HCN}} = 25 \times 16 = 400\,\text{cm}^2$; $S_{\text{HV}} = 9 \times 9 = 81\,\text{cm}^2$; $S_{\text{tô đậm}} = 400 - 81 = \mathbf{319\,\text{cm}^2}$.",
    },
}

assert 18*12 - 36 == 180 and 16*8 + 36 == 164 and 20*14 - 64 == 216
assert 15*9 + 49 == 184 and 22*15 - 49 == 281 and 18*10 + 64 == 244 and 25*16 - 81 == 319

TIKZ_MACROS = r'''
% Hình vẽ Bài 5 (Toán 4): Dạng 1 - Hình chữ nhật ABCD khoét hình vuông ở giữa
\newcommand{\hinhCNKhoetHV}[3]{%
  \begin{tikzpicture}[scale=0.92, font=\footnotesize]
    % HCN lớn ABCD tô xám nhạt
    \filldraw[fill=gray!26, draw=black, line width=0.75pt] (0,0) rectangle (3.6,2.4);
    % Hình vuông khoét trắng ở giữa
    \filldraw[fill=white, draw=black, line width=0.7pt] (1.2,0.6) rectangle (2.4,1.8);
    % Ký hiệu góc vuông tại A và C
    \draw[line width=0.5pt] (0,2.2) -- (0.2,2.2) -- (0.2,2.4);
    \draw[line width=0.5pt] (3.4,0) -- (3.4,0.2) -- (3.6,0.2);
    % Đỉnh A, B, C, D
    \node[above left=1pt] at (0,2.4) {$A$};
    \node[above right=1pt] at (3.6,2.4) {$B$};
    \node[below right=1pt] at (3.6,0) {$C$};
    \node[below left=1pt] at (0,0) {$D$};
    % Kích thước HCN và HV
    \node[above=1pt] at (1.8,2.4) {#1};
    \node[right=1.5pt] at (3.6,1.2) {#2};
    \node[font=\scriptsize] at (1.8,1.2) {#3};
  \end{tikzpicture}%
}

% Hình vẽ Bài 5 (Toán 4): Dạng 2 - Hình chữ L ghép từ HCN ABED và HV EGFC
\newcommand{\hinhGhepChuL}[3]{%
  \begin{tikzpicture}[scale=0.88, font=\footnotesize]
    % Tô xám nhạt toàn bộ hình ghép
    \fill[gray!26] (0,0) rectangle (2.6,1.7);
    \fill[gray!26] (2.6,0) rectangle (3.85,1.25);
    % Viền ngoài
    \draw[black, line width=0.75pt] (0,0) -- (3.85,0) -- (3.85,1.25) -- (2.6,1.25) -- (2.6,1.7) -- (0,1.7) -- cycle;
    % Đường chia nét đứt giữa HCN và HV
    \draw[dashed, black!75, line width=0.65pt] (2.6,0) -- (2.6,1.25);
    % Ký hiệu góc vuông
    \draw[line width=0.5pt] (0,1.5) -- (0.2,1.5) -- (0.2,1.7);
    \draw[line width=0.5pt] (3.65,0) -- (3.65,0.2) -- (3.85,0.2);
    % Nhãn đỉnh
    \node[above left=0.5pt] at (0,1.7) {$A$};
    \node[above=1pt] at (2.6,1.7) {$B$};
    \node[below left=0.5pt] at (0,0) {$D$};
    \node[below=1pt] at (2.6,0) {$E$};
    \node[above right=0.5pt] at (3.85,1.25) {$F$};
    \node[below right=0.5pt] at (3.85,0) {$C$};
    \node[above right=0.5pt, font=\scriptsize] at (2.6,1.22) {$G$};
    % Kích thước
    \node[above=1pt, font=\scriptsize] at (1.3,1.7) {#1};
    \node[left=1pt, font=\scriptsize] at (0,0.85) {#2};
    \node[below=1pt, font=\scriptsize] at (3.22,0) {#3};
  \end{tikzpicture}%
}
'''

def update_bai1(body, code, dk_dt=4):
    m = re.search(
        r'(\\noindent\\textbf\{Bài 1 \(2,0 điểm\)\. Đặt tính rồi tính:\}.*?\\begin\{tabularx\}\{\\linewidth\}\{\|X\|X\|X\|X\|\}\s*\\hline\s*)(.*?)(\\hline\s*\\end\{tabularx\})',
        body, re.S
    )
    assert m, f"Bai 1 not found in {code}"
    row1 = re.sub(r'\\oDatTinh\[\d+\]', f'\\\\oDatTinh[{dk_dt}]', m.group(2).strip())
    ex = EXTRA_DAT_TINH[code]
    row2 = (
        f"\\oDatTinh[{dk_dt}]{{e)}}{{{ex[0][0]}}} & \n"
        f"\\oDatTinh[{dk_dt}]{{f)}}{{{ex[1][0]}}} & \n"
        f"\\oDatTinh[{dk_dt}]{{g)}}{{{ex[2][0]}}} & \n"
        f"\\oDatTinh[{dk_dt}]{{h)}}{{{ex[3][0]}}} \\tabularnewline"
    )
    return body[:m.start()] + m.group(1) + row1 + "\n\\hline\n" + row2 + "\n" + m.group(3) + body[m.end():]

def update_bai2(body, code, dk_x=3):
    m = re.search(r'% BÀI 2:.*?(?=\s*\\vspace\{[^}]+\}\s*\n\s*% BÀI 3:)', body, re.S)
    assert m, f"Bai 2 not found in {code}"
    old_b2 = m.group(0)
    found = {}
    for letter in ['a', 'b', 'c', 'd']:
        mm = re.search(rf'\\textbf\{{{letter}\)\}}\s*([^\n]+?)\\par', old_b2)
        assert mm, f"Missing {letter}) in Bai 2 of {code}"
        found[letter] = mm.group(1).strip()
    ex = EXTRA_TIM_X[code]
    found['e'] = ex[0][0]
    found['f'] = ex[1][0]

    new_b2 = (
        "% BÀI 2: TÌM X (6 Ý - CHIA 3 CỘT)\n"
        "\\noindent\\textbf{Bài 2 (1,5 điểm). Tìm $x$:}\\par\\vspace{0.4mm}\n"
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

def update_bai3(body, code):
    m = re.search(r'% BÀI 3:.*?(?=\s*\\vspace\{[^}]+\}\s*\n\s*% BÀI 4:)', body, re.S)
    assert m, f"Bai 3 not found in {code}"
    old_b3 = m.group(0)
    # Extract existing 4 items (a, b, c, d)
    orig4 = re.findall(r'[a-d]\)\s*(\$[^$]+\$)', old_b3)
    assert len(orig4) == 4, f"Expected 4 old units in {code}, got {len(orig4)}"
    all12 = []
    for item_tex in orig4:
        all12.append(item_tex)
    for lhs, unit, _ in EXTRA_UNITS[code]:
        all12.append(f"{lhs} $= \\dotfill\\,${unit}")

    rows_tex = []
    for r in range(4):
        cells = []
        for c in range(3):
            idx = r * 3 + c
            cells.append(f"\\textbf{{{idx+1})}} {all12[idx]}")
        rows_tex.append(" & ".join(cells) + r" \\[1.5mm]")
    rows_tex[-1] = rows_tex[-1].replace(r" \\[1.5mm]", r" \\")
    table_body = "\n    ".join(rows_tex)

    new_b3 = (
        "% BÀI 3: ĐỔI ĐƠN VỊ ĐO (12 Ý - CHIA 3 CỘT)\n"
        "\\khungBaiTap{%\n"
        "  \\textbf{Bài 3 (1,0 điểm). Viết số thích hợp vào chỗ chấm (Đổi đơn vị đo):}\\par\\vspace{0.7mm}\n"
        "  \\noindent\n"
        "  \\begin{tabularx}{\\linewidth}{@{}X@{\\hspace{3.5mm}}X@{\\hspace{3.5mm}}X@{}}\n"
        f"    {table_body}\n"
        "  \\end{tabularx}\n"
        "}"
    )
    return body[:m.start()] + new_b3 + body[m.end():]

def update_bai4(body, code, dk4=11):
    m = re.search(r'% BÀI 4:.*?(?=\s*\\vspace\{[^}]+\}\s*\n\s*% BÀI 5:)', body, re.S)
    assert m, f"Bai 4 not found in {code}"
    d4 = BAI_4_DATA[code]
    new_b4 = (
        "% BÀI 4: 2 BÀI TOÁN GIẢI RIÊNG BIỆT CHIA 2 CỘT (CHUẨN TOÁN LỚP 4)\n"
        "\\noindent\n"
        "\\begin{tabularx}{\\linewidth}{|X|X|}\n"
        "\\hline\n"
        "\\vspace{0.4mm}\n"
        f"\\textbf{{Bài 4a (0,75 điểm).}} {d4['a_de']}\\par\\vspace{{0.3mm}}\n"
        "\\noindent\\textit{Bài giải:}\n"
        f"\\dongke{{{dk4}}} &\n"
        "\\vspace{0.4mm}\n"
        f"\\textbf{{Bài 4b (0,75 điểm).}} {d4['b_de']}\\par\\vspace{{0.3mm}}\n"
        "\\noindent\\textit{Bài giải:}\n"
        f"\\dongke{{{dk4}}} \\tabularnewline\n"
        "\\hline\n"
        "\\end{tabularx}"
    )
    return body[:m.start()] + new_b4 + body[m.end():]

def update_bai5(body, code, dk5=8):
    m = re.search(r'% BÀI 5:[^\n]*\n\\khungBaiTap\{.*?\n\}', body, re.S)
    assert m, f"Bai 5 not found in {code}"
    d5 = BAI_5_DATA[code]
    new_b5 = (
        "% BÀI 5: HÌNH HỌC TOÁN 4 CÓ HÌNH VẼ\n"
        "\\khungBaiTap{%\n"
        "  \\noindent\n"
        "  \\begin{minipage}[t]{0.68\\linewidth}\n"
        "    \\vspace{0pt}\n"
        f"    \\textbf{{Bài 5 (1,0 điểm).}} {d5['de']}\n"
        "    \\par\\vspace{0.4mm}%\n"
        "    \\noindent\\textit{Bài làm:}\n"
        f"    \\dongke{{{dk5}}}\n"
        "  \\end{minipage}\\hfill\n"
        "  \\begin{minipage}[t]{0.30\\linewidth}\n"
        "    \\vspace{3mm}\\centering\n"
        f"    {d5['fig']}\n"
        "  \\end{minipage}\n"
        "}"
    )
    return body[:m.start()] + new_b5 + body[m.end():]

def build_full_tex(orig_tex, dk_dt=4, dk_x=3, dk4=11, dk5=8):
    txt = orig_tex
    if r'\newcommand{\hinhCNKhoetHV}' not in txt:
        txt = txt.replace(r'\begin{document}', TIKZ_MACROS + '\n\\begin{document}', 1)
    parts = re.split(r'(% =+\s*\n% =+ MÃ ĐỀ: \d+ =+\s*\n% =+)', txt)
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        header = parts[i]
        code = re.search(r'MÃ ĐỀ:\s*(\d+)', header).group(1)
        new_code = f"1{code}"
        body = parts[i + 1]
        body = update_bai1(body, code, dk_dt=dk_dt)
        body = update_bai2(body, code, dk_x=dk_x)
        body = update_bai3(body, code)
        body = update_bai4(body, code, dk4=dk4)
        body = update_bai5(body, code, dk5=dk5)
        # Đổi mã đề 401-407 -> 1401-1407 (Tuần 14)
        header = header.replace(f"MÃ ĐỀ: {code}", f"MÃ ĐỀ: {new_code}")
        body = body.replace(f"MÃ ĐỀ: {code}", f"MÃ ĐỀ: {new_code}")
        out.append(header)
        out.append(body)
    return "".join(out)

def update_dap_an_md():
    if not os.path.exists(MD_BACKUP_PATH):
        shutil.copy2(MD_PATH, MD_BACKUP_PATH)
    with open(MD_BACKUP_PATH, "r", encoding="utf-8") as f:
        old_md = f.read()

    # Keep Part I (MCQ table) intact and rename codes 401-407 -> 1401-1407
    part1 = old_md[:old_md.find('## II. BAREM ĐIỂM TỰ LUẬN')]
    part1 = re.sub(r'\b40([1-7])\b', r'140\1', part1)

    # Extract each code's original Bài 1 (a-d), Bài 2 (a-d), Bài 3 (a-d)
    splits = re.split(r'### 📌 MÃ ĐỀ:\s*(\d+)', old_md)
    code_old = {}
    for i in range(1, len(splits), 2):
        c = splits[i]
        sec = splits[i + 1]
        b1_old = re.findall(r'^- [a-d]\).*$', sec[:sec.find('**Bài 2')], re.M)
        # Fix any double-dollar typo from old MD (`$$354\,628 ...$`)
        b1_old = [ln.replace('$$', '$').replace('$ = \\mathbf', ' = \\mathbf') for ln in b1_old]
        b2_old = re.findall(r'^- [a-d]\).*$', sec[sec.find('**Bài 2'):sec.find('**Bài 3')], re.M)
        b3_old = re.findall(r'^- [a-d]\).*$', sec[sec.find('**Bài 3'):sec.find('**Bài 4')], re.M)
        code_old[c] = (b1_old, b2_old, b3_old)

    lines = [part1.rstrip(), "", "## II. BAREM ĐIỂM TỰ LUẬN (7,0 ĐIỂM -- CHUẨN CHƯƠNG TRÌNH TOÁN LỚP 4)", ""]
    for c in ['401', '402', '403', '404', '405', '406', '407']:
        new_c = f"1{c}"
        b1_old, b2_old, b3_old = code_old[c]
        lines.append(f"### 📌 MÃ ĐỀ: {new_c}")
        lines.append("")
        lines.append("**Bài 1 (2,0 điểm -- 8 ý, mỗi ý 0,25 điểm): Đặt tính rồi tính**")
        for ln in b1_old:
            lines.append(ln.replace("*(0,5đ)*", "*(0,25đ)*"))
        for idx, letter in enumerate(['e', 'f', 'g', 'h']):
            expr, ans = EXTRA_DAT_TINH[c][idx]
            lines.append(f"- {letter}) ${expr.strip('$')} = \\mathbf{{{fmt_int(ans)}}}$ *(0,25đ)*")
        lines.append("")

        lines.append("**Bài 2 (1,5 điểm -- 6 ý chia 3 cột, mỗi ý 0,25 điểm): Tìm $x$**")
        for ln in b2_old:
            lines.append(re.sub(r'\*\(0,\d+đ\)\*', '*(0,25đ)*', ln))
        for idx, letter in enumerate(['e', 'f']):
            _, _, step = EXTRA_TIM_X[c][idx]
            lines.append(f"- {letter}) {step} *(0,25đ)*")
        lines.append("")

        lines.append("**Bài 3 (1,0 điểm -- 12 câu đổi đơn vị đo chia 3 cột): Viết số thích hợp vào chỗ chấm**")
        # Original 4 + extra 8
        all_u = []
        for idx, ln in enumerate(b3_old):
            clean = re.sub(r'^- [a-d]\)\s*', '', ln)
            clean = re.sub(r'\s*\*\(0,25đ\)\*', '', clean)
            all_u.append(f"**{idx+1})** {clean}")
        for idx, (lhs, unit, ans) in enumerate(EXTRA_UNITS[c], start=5):
            all_u.append(f"**{idx})** {lhs} $= \\mathbf{{{ans}}}\\,${unit}")
        for r in range(4):
            lines.append("- " + " \\; | \\; ".join(all_u[r*3:(r+1)*3]))
        lines.append("")

        d4 = BAI_4_DATA[c]
        lines.append("**Bài 4 (1,5 điểm -- 2 bài toán giải riêng biệt ở 2 cột, mỗi bài 0,75 điểm):**")
        lines.append(f"- **Bài 4a (Cột trái -- 0,75đ):** {d4['a_de']}")
        lines.append(f"  - *Đáp án:* {d4['a_sol']}")
        lines.append(f"- **Bài 4b (Cột phải -- 0,75đ):** {d4['b_de']}")
        lines.append(f"  - *Đáp án:* {d4['b_sol']}")
        lines.append("")

        d5 = BAI_5_DATA[c]
        lines.append("**Bài 5 (1,0 điểm -- Hình học Lớp 4 có hình vẽ):**")
        lines.append(f"- *Đề bài:* {d5['de']}")
        lines.append(f"- *Đáp án:* {d5['sol']}")
        lines.append("")
        lines.append("---")
        lines.append("")

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Updated {MD_PATH} successfully!")

def main():
    if not os.path.exists(BACKUP_PATH):
        shutil.copy2(TEX_PATH, BACKUP_PATH)
    with open(BACKUP_PATH, "r", encoding="utf-8") as f:
        orig_tex = f.read()

    cfg = {"dk_dt": 5, "dk_x": 4, "dk4": 12, "dk5": 9}
    tex_out = build_full_tex(orig_tex, **cfg)
    with open(TEX_PATH, "w", encoding="utf-8") as f:
        f.write(tex_out)

    # Compile to safe jobname first (in case original PDF is open in viewer)
    job = "Phieu_Bai_Tap_Tuan_14_Toan4_BanMoi"
    print("Compiling pdflatex (pass 1)...")
    res1 = subprocess.run(["pdflatex", "-interaction=nonstopmode", f"-jobname={job}", "Phieu_Bai_Tap_Tuan_14_Toan4.tex"], cwd=CUR_DIR, capture_output=True, text=True, errors="replace")
    print("Compiling pdflatex (pass 2)...")
    res2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", f"-jobname={job}", "Phieu_Bai_Tap_Tuan_14_Toan4.tex"], cwd=CUR_DIR, capture_output=True, text=True, errors="replace")

    pdf_new = os.path.join(CUR_DIR, f"{job}.pdf")
    pdf_orig = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_14_Toan4.pdf")
    if res2.returncode != 0:
        print("PDFLATEX WARNING/ERROR:", res2.stdout[-1200:])

    # Sync back to main filename if unlocked
    try:
        shutil.copy2(pdf_new, pdf_orig)
        print("Synced directly to Phieu_Bai_Tap_Tuan_14_Toan4.pdf!")
    except PermissionError:
        print(f"Original PDF open in viewer; updated PDF saved to {job}.pdf")

    doc = pymupdf.open(pdf_new)
    print(f"Config {cfg} -> Total pages: {len(doc)} (Target: 14)")
    for idx, pg in enumerate(doc):
        pix = pg.get_pixmap(dpi=150)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
        ys = np.where(np.mean(img, axis=2) < 250)[0]
        m = ((pix.h - ys[-1]) / 150.0) * 25.4 if len(ys) else 0
        print(f"  Page {idx+1:02d}: bottom margin = {m:.2f} mm")

    # Export previews: Page 1 (Mã 1401), Page 2 (Mã 1401 - Dạng 1 HCN khoét HV), Page 4 (Mã 1402 - Dạng 2 Hình chữ L)
    p1 = os.path.join(CUR_DIR, "page_1_ma1401.png")
    p2 = os.path.join(CUR_DIR, "page_2_ma1401.png")
    p4 = os.path.join(CUR_DIR, "page_2_ma1402.png")
    doc[0].get_pixmap(dpi=150).save(p1)
    doc[1].get_pixmap(dpi=150).save(p2)
    doc[3].get_pixmap(dpi=150).save(p4)
    if os.path.exists(BRAIN_DIR):
        shutil.copy2(p1, os.path.join(BRAIN_DIR, "lop4_tuan14_p1_ma1401.png"))
        shutil.copy2(p2, os.path.join(BRAIN_DIR, "lop4_tuan14_p2_ma1401.png"))
        shutil.copy2(p4, os.path.join(BRAIN_DIR, "lop4_tuan14_p2_ma1402.png"))
    doc.close()

    update_dap_an_md()

if __name__ == "__main__":
    main()
