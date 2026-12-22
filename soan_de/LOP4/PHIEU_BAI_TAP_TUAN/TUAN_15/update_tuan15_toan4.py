# -*- coding: utf-8 -*-
import os
import re
import shutil
import subprocess
import pypdf
import pymupdf
import numpy as np

CUR_DIR = os.path.dirname(os.path.abspath(__file__))
TEX_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4.tex")
BACKUP_PATH = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4_orig.tex.bak")
MD_PATH = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM.md")
MD_BACKUP_PATH = os.path.join(CUR_DIR, "DAP_AN_VA_THANG_DIEM_orig.md.bak")

def fmt_int(n):
    return f"{int(n):,}".replace(",", r"\,")

# Original verified answer keys for each of the 7 codes (401..407)
OLD_KEYS = {
    '401': ['C', 'B', 'B', 'B', 'B', 'B', 'A', 'B', 'A', 'B', 'B', 'B'],
    '402': ['A', 'B', 'C', 'A', 'B', 'B', 'A', 'B', 'A', 'B', 'B', 'A'],
    '403': ['A', 'A', 'B', 'B', 'B', 'B', 'A', 'C', 'A', 'B', 'B', 'A'],
    '404': ['B', 'B', 'A', 'B', 'B', 'B', 'A', 'B', 'A', 'A', 'B', 'A'],
    '405': ['B', 'C', 'B', 'B', 'A', 'B', 'A', 'C', 'A', 'A', 'B', 'A'],
    '406': ['B', 'B', 'A', 'A', 'B', 'B', 'A', 'B', 'A', 'B', 'B', 'A'],
    '407': ['B', 'B', 'C', 'B', 'A', 'B', 'A', 'C', 'A', 'C', 'B', 'A'],
}

# 7 completely distinct, balanced answer keys (each has exact 3A, 3B, 3C, 3D)
NEW_KEYS = {
    '401': ['B', 'D', 'C', 'A', 'D', 'B', 'A', 'C', 'B', 'D', 'C', 'A'],
    '402': ['C', 'A', 'D', 'B', 'A', 'C', 'D', 'B', 'A', 'C', 'B', 'D'],
    '403': ['D', 'C', 'A', 'B', 'C', 'D', 'B', 'A', 'D', 'B', 'A', 'C'],
    '404': ['A', 'B', 'D', 'C', 'B', 'A', 'C', 'D', 'C', 'A', 'D', 'B'],
    '405': ['C', 'D', 'B', 'A', 'D', 'C', 'A', 'B', 'B', 'A', 'D', 'C'],
    '406': ['B', 'A', 'C', 'D', 'A', 'D', 'C', 'B', 'D', 'C', 'A', 'B'],
    '407': ['D', 'B', 'A', 'C', 'C', 'B', 'D', 'A', 'A', 'D', 'B', 'C'],
}

for k, arr in NEW_KEYS.items():
    assert len(arr) == 12 and all(arr.count(ch) == 3 for ch in 'ABCD'), f"Unbalanced key {k}"

# Questions whose options are long and need 2 options/row (\cauTNhaiDong) to prevent overlap
# (2 questions per code keeps Page 1 height identical to Toan 5 Tuan 15!)
# For any code having 3+ long-option questions, we also polish verbose phrasing cleanly below.
LONG_Q_OVERRIDE = {
    ('401', 1): None,
    ('401', 5): None,
    ('402', 4): (
        r"Để vẽ đường thẳng đi qua điểm $M$ và song song với đường thẳng $a$, ta vẽ:",
        [
            r"Qua $M$ vuông góc với đường vuông góc với $a$",
            r"Một đường thẳng bất kì đi qua $M$",
            r"Một đường tròn có tâm tại điểm $M$",
            r"Đoạn thẳng nối điểm $M$ với đường thẳng $a$",
        ],
    ),
    ('404', 3): (
        r"Đặc điểm nào đúng với hình chữ nhật?",
        [
            r"Có $4$ góc vuông và $2$ cặp cạnh đối song song",
            r"Có $4$ góc nhọn và $4$ cạnh bằng nhau",
            r"Chỉ có $1$ cặp cạnh đối diện song song",
            r"Có $2$ góc tù và $2$ góc nhọn",
        ],
    ),
    ('406', 3): (
        r"Hình tứ giác có hai cặp cạnh đối diện song song và bằng nhau là:",
        [
            r"Hình chữ nhật hoặc hình bình hành",
            r"Hình tam giác đều",
            r"Hình thang vuông",
            r"Hình tròn tâm $O$",
        ],
    ),
    ('407', 1): (
        r"Đặc điểm nào sau đây KHÔNG đúng với hai đường thẳng song song?",
        [
            r"Không bao giờ cắt nhau",
            r"Cắt nhau tạo thành $4$ góc vuông",
            r"Khoảng cách giữa chúng không đổi",
            r"Cùng vuông góc với đường thẳng thứ ba",
        ],
    ),
}

# 4 new Đặt tính items (e, f, g, h) per code (100% số tự nhiên, phép chia hết cho số có 1 chữ số)
EXTRA_DAT_TINH = {
    '401': [
        (r"$364\,825 + 278\,496$", 364825 + 278496),
        (r"$915\,420 - 368\,754$", 915420 - 368754),
        (r"$24\,615 \times 6$", 24615 * 6),
        (r"$59\,136 : 7$", 59136 // 7),
    ],
    '402': [
        (r"$429\,568 + 385\,746$", 429568 + 385746),
        (r"$874\,310 - 429\,685$", 874310 - 429685),
        (r"$19\,428 \times 7$", 19428 * 7),
        (r"$75\,480 : 8$", 75480 // 8),
    ],
    '403': [
        (r"$518\,742 + 296\,589$", 518742 + 296589),
        (r"$906\,430 - 458\,765$", 906430 - 458765),
        (r"$27\,346 \times 4$", 27346 * 4),
        (r"$56\,844 : 6$", 56844 // 6),
    ],
    '404': [
        (r"$487\,635 + 349\,876$", 487635 + 349876),
        (r"$932\,510 - 486\,745$", 932510 - 486745),
        (r"$21\,538 \times 8$", 21538 * 8),
        (r"$84\,276 : 9$", 84276 // 9),
    ],
    '405': [
        (r"$395\,847 + 468\,576$", 395847 + 468576),
        (r"$864\,230 - 379\,684$", 864230 - 379684),
        (r"$28\,415 \times 5$", 28415 * 5),
        (r"$52\,416 : 6$", 52416 // 6),
    ],
    '406': [
        (r"$547\,892 + 286\,459$", 547892 + 286459),
        (r"$941\,620 - 475\,836$", 941620 - 475836),
        (r"$23\,645 \times 6$", 23645 * 6),
        (r"$68\,915 : 7$", 68915 // 7),
    ],
    '407': [
        (r"$463\,785 + 389\,647$", 463785 + 389647),
        (r"$953\,410 - 487\,625$", 953410 - 487625),
        (r"$19\,846 \times 8$", 19846 * 8),
        (r"$76\,464 : 8$", 76464 // 8),
    ],
}

# Verify exact divisibility of all h) items!
assert 59136 % 7 == 0 and 75480 % 8 == 0 and 56844 % 6 == 0 and 84276 % 9 == 0
assert 52416 % 6 == 0 and 68915 % 7 == 0 and 76464 % 8 == 0

# 2 new Tìm x items (e, f) per code -> 6 items in 3 columns x 2 rows
EXTRA_TIM_X = {
    '401': [
        (r"$x \times 6 = 49\,320$", 8220, r"$x = 49\,320 : 6 \implies \mathbf{x = 8\,220}$"),
        (r"$x \times 4 + 1\,600 = 10\,800$", 2300, r"$x \times 4 = 9\,200 \implies \mathbf{x = 2\,300}$"),
    ],
    '402': [
        (r"$x \times 7 = 64\,120$", 9160, r"$x = 64\,120 : 7 \implies \mathbf{x = 9\,160}$"),
        (r"$x \times 5 + 2\,500 = 16\,000$", 2700, r"$x \times 5 = 13\,500 \implies \mathbf{x = 2\,700}$"),
    ],
    '403': [
        (r"$x \times 8 = 69\,200$", 8650, r"$x = 69\,200 : 8 \implies \mathbf{x = 8\,650}$"),
        (r"$x \times 6 - 2\,400 = 12\,000$", 2400, r"$x \times 6 = 14\,400 \implies \mathbf{x = 2\,400}$"),
    ],
    '404': [
        (r"$x \times 9 = 75\,240$", 8360, r"$x = 75\,240 : 9 \implies \mathbf{x = 8\,360}$"),
        (r"$x \times 5 - 1\,800 = 14\,200$", 3200, r"$x \times 5 = 16\,000 \implies \mathbf{x = 3\,200}$"),
    ],
    '405': [
        (r"$x \times 5 = 47\,350$", 9470, r"$x = 47\,350 : 5 \implies \mathbf{x = 9\,470}$"),
        (r"$x \times 4 + 3\,200 = 12\,800$", 2400, r"$x \times 4 = 9\,600 \implies \mathbf{x = 2\,400}$"),
    ],
    '406': [
        (r"$x \times 6 = 57\,480$", 9580, r"$x = 57\,480 : 6 \implies \mathbf{x = 9\,580}$"),
        (r"$x \times 7 - 2\,100 = 18\,900$", 3000, r"$x \times 7 = 21\,000 \implies \mathbf{x = 3\,000}$"),
    ],
    '407': [
        (r"$x \times 8 = 74\,800$", 9350, r"$x = 74\,800 : 8 \implies \mathbf{x = 9\,350}$"),
        (r"$x \times 6 + 2\,800 = 16\,600$", 2300, r"$x \times 6 = 13\,800 \implies \mathbf{x = 2\,300}$"),
    ],
}

assert 49320 // 6 == 8220 and (10800 - 1600) // 4 == 2300
assert 64120 // 7 == 9160 and (16000 - 2500) // 5 == 2700
assert 69200 // 8 == 8650 and (12000 + 2400) // 6 == 2400
assert 75240 // 9 == 8360 and (14200 + 1800) // 5 == 3200
assert 47350 // 5 == 9470 and (12800 - 3200) // 4 == 2400
assert 57480 // 6 == 9580 and (18900 + 2100) // 7 == 3000
assert 74800 // 8 == 9350 and (16600 - 2800) // 6 == 2300

# 8 new Unit Conversion items (5..12) + 4 original (1..4) = 12 items in 3 cols x 4 rows
# 100% Toán lớp 4 (tấn, tạ, yến, kg; m², dm², cm²; thế kỉ, năm, ngày, giờ, phút, giây)
EXTRA_UNITS = {
    '401': [
        (r"$5\,\text{tạ}\,48\,\text{kg}$", r"$\text{kg}$", "548"),
        (r"$9\,\text{yến}\,6\,\text{kg}$", r"$\text{kg}$", "96"),
        (r"$4\,200\,\text{kg}$", r"$\text{tạ}$", "42"),
        (r"$6\,\text{dm}^2\,15\,\text{cm}^2$", r"$\text{cm}^2$", "615"),
        (r"$7\,\text{m}^2\,9\,\text{dm}^2$", r"$\text{dm}^2$", "709"),
        (r"$6\,000\,\text{cm}^2$", r"$\text{dm}^2$", "60"),
        (r"$3\,\text{giờ}\,25\,\text{phút}$", r"$\text{phút}$", "205"),
        (r"$2\,\text{ngày}\,8\,\text{giờ}$", r"$\text{giờ}$", "56"),
    ],
    '402': [
        (r"$7\,\text{tạ}\,36\,\text{kg}$", r"$\text{kg}$", "736"),
        (r"$8\,\text{yến}\,4\,\text{kg}$", r"$\text{kg}$", "84"),
        (r"$5\,600\,\text{kg}$", r"$\text{tạ}$", "56"),
        (r"$5\,\text{dm}^2\,28\,\text{cm}^2$", r"$\text{cm}^2$", "528"),
        (r"$4\,\text{m}^2\,7\,\text{dm}^2$", r"$\text{dm}^2$", "407"),
        (r"$8\,000\,\text{cm}^2$", r"$\text{dm}^2$", "80"),
        (r"$4\,\text{giờ}\,10\,\text{phút}$", r"$\text{phút}$", "250"),
        (r"$3\,\text{ngày}\,5\,\text{giờ}$", r"$\text{giờ}$", "77"),
    ],
    '403': [
        (r"$6\,\text{tạ}\,54\,\text{kg}$", r"$\text{kg}$", "654"),
        (r"$7\,\text{yến}\,8\,\text{kg}$", r"$\text{kg}$", "78"),
        (r"$7\,400\,\text{kg}$", r"$\text{tạ}$", "74"),
        (r"$8\,\text{dm}^2\,42\,\text{cm}^2$", r"$\text{cm}^2$", "842"),
        (r"$9\,\text{m}^2\,4\,\text{dm}^2$", r"$\text{dm}^2$", "904"),
        (r"$5\,000\,\text{cm}^2$", r"$\text{dm}^2$", "50"),
        (r"$2\,\text{giờ}\,50\,\text{phút}$", r"$\text{phút}$", "170"),
        (r"$2\,\text{ngày}\,14\,\text{giờ}$", r"$\text{giờ}$", "62"),
    ],
    '404': [
        (r"$8\,\text{tạ}\,19\,\text{kg}$", r"$\text{kg}$", "819"),
        (r"$5\,\text{yến}\,9\,\text{kg}$", r"$\text{kg}$", "59"),
        (r"$6\,800\,\text{kg}$", r"$\text{tạ}$", "68"),
        (r"$4\,\text{dm}^2\,75\,\text{cm}^2$", r"$\text{cm}^2$", "475"),
        (r"$6\,\text{m}^2\,8\,\text{dm}^2$", r"$\text{dm}^2$", "608"),
        (r"$9\,000\,\text{cm}^2$", r"$\text{dm}^2$", "90"),
        (r"$5\,\text{giờ}\,15\,\text{phút}$", r"$\text{phút}$", "315"),
        (r"$3\,\text{ngày}\,10\,\text{giờ}$", r"$\text{giờ}$", "82"),
    ],
    '405': [
        (r"$9\,\text{tạ}\,45\,\text{kg}$", r"$\text{kg}$", "945"),
        (r"$6\,\text{yến}\,7\,\text{kg}$", r"$\text{kg}$", "67"),
        (r"$8\,200\,\text{kg}$", r"$\text{tạ}$", "82"),
        (r"$7\,\text{dm}^2\,36\,\text{cm}^2$", r"$\text{cm}^2$", "736"),
        (r"$5\,\text{m}^2\,6\,\text{dm}^2$", r"$\text{dm}^2$", "506"),
        (r"$4\,000\,\text{cm}^2$", r"$\text{dm}^2$", "40"),
        (r"$3\,\text{giờ}\,40\,\text{phút}$", r"$\text{phút}$", "220"),
        (r"$2\,\text{ngày}\,16\,\text{giờ}$", r"$\text{giờ}$", "64"),
    ],
    '406': [
        (r"$4\,\text{tạ}\,68\,\text{kg}$", r"$\text{kg}$", "468"),
        (r"$9\,\text{yến}\,3\,\text{kg}$", r"$\text{kg}$", "93"),
        (r"$9\,500\,\text{kg}$", r"$\text{tạ}$", "95"),
        (r"$9\,\text{dm}^2\,24\,\text{cm}^2$", r"$\text{cm}^2$", "924"),
        (r"$8\,\text{m}^2\,5\,\text{dm}^2$", r"$\text{dm}^2$", "805"),
        (r"$7\,000\,\text{cm}^2$", r"$\text{dm}^2$", "70"),
        (r"$4\,\text{giờ}\,35\,\text{phút}$", r"$\text{phút}$", "275"),
        (r"$3\,\text{ngày}\,9\,\text{giờ}$", r"$\text{giờ}$", "81"),
    ],
    '407': [
        (r"$6\,\text{tạ}\,82\,\text{kg}$", r"$\text{kg}$", "682"),
        (r"$7\,\text{yến}\,5\,\text{kg}$", r"$\text{kg}$", "75"),
        (r"$3\,900\,\text{kg}$", r"$\text{tạ}$", "39"),
        (r"$3\,\text{dm}^2\,84\,\text{cm}^2$", r"$\text{cm}^2$", "384"),
        (r"$7\,\text{m}^2\,3\,\text{dm}^2$", r"$\text{dm}^2$", "703"),
        (r"$3\,000\,\text{cm}^2$", r"$\text{dm}^2$", "30"),
        (r"$5\,\text{giờ}\,25\,\text{phút}$", r"$\text{phút}$", "325"),
        (r"$2\,\text{ngày}\,18\,\text{giờ}$", r"$\text{giờ}$", "66"),
    ],
}

# Bài 4 (1,5 điểm) -- 1 bài toán giải có lời văn trong \khungBaiTap (giống cấu trúc Toán 5 Tuần 15)
# Chuẩn 100% chương trình Toán lớp 4 (Tổng-Hiệu + Chu vi/Diện tích HCN + Thực tế số tự nhiên)
BAI_4_DATA = {
    '401': {
        'de': (
            r"Một mảnh vườn hình chữ nhật có chu vi $100\,\text{m}$, chiều dài hơn chiều rộng $10\,\text{m}$. "
            r"Trên mảnh vườn đó người ta trồng rau, trung bình cứ $1\,\text{m}^2$ thu hoạch được $5\,\text{kg}$ rau. "
            r"Hỏi cả mảnh vườn thu hoạch được bao nhiêu tạ rau?"
        ),
        'steps': [
            r"Nửa chu vi mảnh vườn là: $100 : 2 = 50$ (m).",
            r"Chiều dài mảnh vườn là: $(50 + 10) : 2 = 30$ (m).",
            r"Chiều rộng mảnh vườn là: $30 - 10 = 20$ (m).",
            r"Diện tích mảnh vườn là: $30 \times 20 = 600$ (m$^2$).",
            r"Số ki-lô-gam rau thu hoạch được là: $600 \times 5 = 3\,000$ (kg). Đổi $3\,000\,\text{kg} = \mathbf{30\,\text{tạ}}$. Đáp số: $30$ tạ rau.",
        ],
    },
    '402': {
        'de': (
            r"Một thửa ruộng hình chữ nhật có chu vi $140\,\text{m}$, chiều dài hơn chiều rộng $10\,\text{m}$. "
            r"Người ta cấy lúa trên thửa ruộng đó, biết cứ $10\,\text{m}^2$ thu hoạch được $6\,\text{kg}$ thóc. "
            r"Tính số ki-lô-gam thóc thu hoạch được trên cả thửa ruộng."
        ),
        'steps': [
            r"Nửa chu vi thửa ruộng là: $140 : 2 = 70$ (m).",
            r"Chiều dài thửa ruộng là: $(70 + 10) : 2 = 40$ (m).",
            r"Chiều rộng thửa ruộng là: $40 - 10 = 30$ (m).",
            r"Diện tích thửa ruộng là: $40 \times 30 = 1\,200$ (m$^2$).",
            r"Số ki-lô-gam thóc thu hoạch được là: $(1\,200 : 10) \times 6 = \mathbf{720}$ (kg). Đáp số: $720$ kg thóc.",
        ],
    },
    '403': {
        'de': (
            r"Một khu vườn hình chữ nhật có chu vi $120\,\text{m}$, chiều dài hơn chiều rộng $20\,\text{m}$. "
            r"Người ta dành $\frac{1}{4}$ diện tích khu vườn để làm lối đi, phần đất còn lại trồng hoa, mỗi mét vuông trồng $4$ cây hoa. "
            r"Hỏi người ta trồng được tất cả bao nhiêu cây hoa?"
        ),
        'steps': [
            r"Nửa chu vi khu vườn là: $120 : 2 = 60$ (m).",
            r"Chiều dài khu vườn là: $(60 + 20) : 2 = 40$ (m); Chiều rộng là: $40 - 20 = 20$ (m).",
            r"Diện tích khu vườn là: $40 \times 20 = 800$ (m$^2$).",
            r"Diện tích làm lối đi là: $800 : 4 = 200$ (m$^2$); Diện tích trồng hoa là: $800 - 200 = 600$ (m$^2$).",
            r"Tổng số cây hoa trồng được là: $600 \times 4 = \mathbf{2\,400}$ (cây). Đáp số: $2\,400$ cây hoa.",
        ],
    },
    '404': {
        'de': (
            r"Một mảnh đất hình chữ nhật có chu vi $160\,\text{m}$, chiều dài hơn chiều rộng $20\,\text{m}$. "
            r"Người ta dành $\frac{1}{5}$ diện tích mảnh đất để đào ao, phần đất còn lại trồng rau, biết mỗi mét vuông thu hoạch được $3\,\text{kg}$ rau. "
            r"Hỏi mảnh đất đó thu hoạch được bao nhiêu tạ rau?"
        ),
        'steps': [
            r"Nửa chu vi mảnh đất là: $160 : 2 = 80$ (m).",
            r"Chiều dài mảnh đất là: $(80 + 20) : 2 = 50$ (m); Chiều rộng là: $50 - 20 = 30$ (m).",
            r"Diện tích mảnh đất là: $50 \times 30 = 1\,500$ (m$^2$).",
            r"Diện tích đào ao là: $1\,500 : 5 = 300$ (m$^2$); Diện tích trồng rau là: $1\,500 - 300 = 1\,200$ (m$^2$).",
            r"Số rau thu hoạch được là: $1\,200 \times 3 = 3\,600$ (kg). Đổi $3\,600\,\text{kg} = \mathbf{36\,\text{tạ}}$. Đáp số: $36$ tạ rau.",
        ],
    },
    '405': {
        'de': (
            r"Một cánh đồng hình chữ nhật có chu vi $180\,\text{m}$, chiều dài hơn chiều rộng $10\,\text{m}$. "
            r"Người ta trồng ngô trên cánh đồng đó, biết cứ $5\,\text{m}^2$ thu hoạch được $4\,\text{kg}$ ngô. "
            r"Hỏi cả cánh đồng thu hoạch được bao nhiêu tạ ngô?"
        ),
        'steps': [
            r"Nửa chu vi cánh đồng là: $180 : 2 = 90$ (m).",
            r"Chiều dài cánh đồng là: $(90 + 10) : 2 = 50$ (m).",
            r"Chiều rộng cánh đồng là: $50 - 10 = 40$ (m).",
            r"Diện tích cánh đồng là: $50 \times 40 = 2\,000$ (m$^2$).",
            r"Số ki-lô-gam ngô thu hoạch được là: $(2\,000 : 5) \times 4 = 1\,600$ (kg). Đổi $1\,600\,\text{kg} = \mathbf{16\,\text{tạ}}$. Đáp số: $16$ tạ ngô.",
        ],
    },
    '406': {
        'de': (
            r"Một khu đất hình chữ nhật có chu vi $140\,\text{m}$, chiều dài hơn chiều rộng $30\,\text{m}$. "
            r"Người ta dành $\frac{1}{4}$ diện tích để xây nhà kho, phần còn lại trồng cỏ với tiền giống là $8\,000$ đồng mỗi mét vuông. "
            r"Tính tổng số tiền mua cỏ giống."
        ),
        'steps': [
            r"Nửa chu vi khu đất là: $140 : 2 = 70$ (m).",
            r"Chiều dài khu đất là: $(70 + 30) : 2 = 50$ (m); Chiều rộng là: $50 - 30 = 20$ (m).",
            r"Diện tích khu đất là: $50 \times 20 = 1\,000$ (m$^2$).",
            r"Diện tích xây nhà kho là: $1\,000 : 4 = 250$ (m$^2$); Diện tích trồng cỏ là: $1\,000 - 250 = 750$ (m$^2$).",
            r"Số tiền mua cỏ giống là: $750 \times 8\,000 = \mathbf{6\,000\,000}$ (đồng). Đáp số: $6\,000\,000$ đồng.",
        ],
    },
    '407': {
        'de': (
            r"Một trang trại hình chữ nhật có chu vi $200\,\text{m}$, chiều dài hơn chiều rộng $20\,\text{m}$. "
            r"Người ta dành $\frac{1}{6}$ diện tích để làm sân, phần còn lại trồng cây ăn quả, biết cứ $4\,\text{m}^2$ trồng $1$ cây. "
            r"Hỏi trang trại đó trồng được bao nhiêu cây ăn quả?"
        ),
        'steps': [
            r"Nửa chu vi trang trại là: $200 : 2 = 100$ (m).",
            r"Chiều dài trang trại là: $(100 + 20) : 2 = 60$ (m); Chiều rộng là: $60 - 20 = 40$ (m).",
            r"Diện tích trang trại là: $60 \times 40 = 2\,400$ (m$^2$).",
            r"Diện tích làm sân là: $2\,400 : 6 = 400$ (m$^2$); Diện tích trồng cây là: $2\,400 - 400 = 2\,000$ (m$^2$).",
            r"Số cây ăn quả trồng được là: $2\,000 : 4 = \mathbf{500}$ (cây). Đáp số: $500$ cây ăn quả.",
        ],
    },
}

assert (30*20*5)//100 == 30
assert (40*30//10)*6 == 720
assert (40*20 - 800//4)*4 == 2400
assert ((50*30 - 1500//5)*3)//100 == 36
assert ((50*40//5)*4)//100 == 16
assert (50*20 - 1000//4)*8000 == 6000000
assert (60*40 - 2400//6)//4 == 500

# Bài 5 (1,0 điểm) -- Tính bằng cách thuận tiện nhất trong \khungBaiTap (giống Toán 5 Tuần 15, chuẩn số tự nhiên Lớp 4!)
BAI_5_DATA = {
    '401': {
        'expr': r"$A = 10 + 20 + 30 + 40 + 50 + 60 + 70 + 80 + 90$",
        'steps': [
            r"Bước 1: $A = (10 + 90) + (20 + 80) + (30 + 70) + (40 + 60) + 50$",
            r"Bước 2: $= 100 + 100 + 100 + 100 + 50$",
            r"Đáp số / Kết luận: $= 450$. Vậy $\mathbf{A = 450}$.",
        ],
    },
    '402': {
        'expr': r"$B = 125 \times 37 + 125 \times 63$",
        'steps': [
            r"Bước 1: $B = 125 \times (37 + 63)$",
            r"Bước 2: $= 125 \times 100$",
            r"Đáp số / Kết luận: $= 12\,500$. Vậy $\mathbf{B = 12\,500}$.",
        ],
    },
    '403': {
        'expr': r"$C = 25 \times 4 \times 8 \times 125$",
        'steps': [
            r"Bước 1: $C = (25 \times 4) \times (8 \times 125)$",
            r"Bước 2: $= 100 \times 1\,000$",
            r"Đáp số / Kết luận: $= 100\,000$. Vậy $\mathbf{C = 100\,000}$.",
        ],
    },
    '404': {
        'expr': r"$D = 250 \times 48 + 250 \times 52$",
        'steps': [
            r"Bước 1: $D = 250 \times (48 + 52)$",
            r"Bước 2: $= 250 \times 100$",
            r"Đáp số / Kết luận: $= 25\,000$. Vậy $\mathbf{D = 25\,000}$.",
        ],
    },
    '405': {
        'expr': r"$E = 1\,245 + 3\,680 + 755 + 1\,320$",
        'steps': [
            r"Bước 1: $E = (1\,245 + 755) + (3\,680 + 1\,320)$",
            r"Bước 2: $= 2\,000 + 5\,000$",
            r"Đáp số / Kết luận: $= 7\,000$. Vậy $\mathbf{E = 7\,000}$.",
        ],
    },
    '406': {
        'expr': r"$F = 120 \times 5 + 120 \times 95$",
        'steps': [
            r"Bước 1: $F = 120 \times (5 + 95)$",
            r"Bước 2: $= 120 \times 100$",
            r"Đáp số / Kết luận: $= 12\,000$. Vậy $\mathbf{F = 12\,000}$.",
        ],
    },
    '407': {
        'expr': r"$G = 25 \times 12 + 25 \times 88$",
        'steps': [
            r"Bước 1: $G = 25 \times (12 + 88)$",
            r"Bước 2: $= 25 \times 100$",
            r"Đáp số / Kết luận: $= 2\,500$. Vậy $\mathbf{G = 2\,500}$.",
        ],
    },
}

assert sum(range(10, 100, 10)) == 450
assert 125*37 + 125*63 == 12500
assert 25*4*8*125 == 100000
assert 250*48 + 250*52 == 25000
assert 1245 + 3680 + 755 + 1320 == 7000
assert 120*5 + 120*95 == 12000
assert 25*12 + 25*88 == 2500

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

def visible_len(tex_str):
    """Estimate visible character length of a LaTeX option string."""
    s = re.sub(r'\\text\{([^}]*)\}', r'\1', tex_str)
    s = re.sub(r'\\,|\\parallel|\\perp|\$|\^2|\^3', '', s)
    return len(s.strip())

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
    old_key = OLD_KEYS[code]
    new_key = NEW_KEYS[code]
    out = []
    last = 0
    q_idx = 0
    for m in re.finditer(r'\\cauTN(?:haiDong)?', body):
        args, end_pos = parse_cmd_args(body, m.end(), 6)
        q_num, q_text = args[0], args[1]
        opts = args[2:6]
        override = LONG_Q_OVERRIDE.get((code, q_idx + 1))
        if override is not None:
            q_text, opts = override
        old_ans_idx = ord(old_key[q_idx]) - ord('A')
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
        # Use \cauTNhaiDong whenever any option is wider than 1/4 page width (~21 visible chars)
        max_len = max(visible_len(o) for o in new_opts)
        cmd = r'\cauTNhaiDong' if max_len > 21 else r'\cauTN'
        rebuilt = f"{cmd}{{{q_num}}}{{{q_text}}}{{{new_opts[0]}}}{{{new_opts[1]}}}{{{new_opts[2]}}}{{{new_opts[3]}}}"
        out.append(body[last:m.start()])
        out.append(rebuilt)
        last = end_pos
        q_idx += 1
    assert q_idx == 12, f"Code {code}: expected 12 TN, got {q_idx}"
    out.append(body[last:])
    return "".join(out)

def update_bai1_in_body(body, code, dk_dt=4):
    # Fix non-exact division bug in original 404 Bài 1d: 59 643 : 7 -> 59 640 : 7 (= 8 520 exact!)
    if code == '404':
        body = body.replace(r"$59\,643 : 7$", r"$59\,640 : 7$")
    m = re.search(
        r'(\\noindent\\textbf\{Bài 1 \(2,0 điểm\)\. Đặt tính rồi tính:\}.*?\\begin\{tabularx\}\{\\linewidth\}\{\|X\|X\|X\|X\|\}\s*\\hline\s*)(.*?)(\\hline\s*\\end\{tabularx\})',
        body, re.S
    )
    assert m, f"Bai 1 not found in code {code}"
    row1 = re.sub(r'\\oDatTinh\[\d+\]', f'\\\\oDatTinh[{dk_dt}]', m.group(2).strip())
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
    old_b3 = m.group(0)
    orig4 = re.findall(r'[a-d]\)\s*(\$[^$]+\$)', old_b3)
    assert len(orig4) == 4, f"Expected 4 old units in {code}, got {len(orig4)}"
    all12 = list(orig4)
    for lhs, unit, _ in EXTRA_UNITS[code]:
        all12.append(f"{lhs} $= \\dotfill\\,${unit}")

    rows_tex = []
    for r in range(4):
        cells = []
        for c in range(3):
            idx = r * 3 + c
            cells.append(f"\\textbf{{{idx+1})}} {all12[idx]}")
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
    d4 = BAI_4_DATA[code]
    new_b4 = (
        f"% BÀI 4: BÀI TOÁN GIẢI ({dk4} DÒNG KẺ)\n"
        "\\khungBaiTap{%\n"
        f"  \\textbf{{Bài 4 (1,5 điểm).}} {d4['de']}\n"
        "  \\par\\vspace{0.3mm}%\n"
        "  \\noindent\\textit{Bài giải:}\n"
        f"  \\dongke{{{dk4}}}\n"
        "}"
    )
    body = re.sub(r'% BÀI 4:.*?\n\\khungBaiTap\{.*?\n\}', lambda _: new_b4, body, flags=re.S)

    d5 = BAI_5_DATA[code]
    new_b5 = (
        f"% BÀI 5: TOÁN NÂNG CAO ({dk5} DÒNG KẺ)\n"
        "\\khungBaiTap{%\n"
        f"  \\textbf{{Bài 5 (1,0 điểm).}} Tính bằng cách thuận tiện nhất:\\par\\vspace{{0.5mm}}\\centerline{{{d5['expr']}}}\n"
        "  \\par\\vspace{0.3mm}%\n"
        "  \\noindent\\textit{Bài làm:}\n"
        f"  \\dongke{{{dk5}}}\n"
        "}"
    )
    body = re.sub(r'% BÀI 5:.*?\n\\khungBaiTap\{.*?\n\}', lambda _: new_b5, body, flags=re.S)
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
        code_dk_dt = 5 if code in ('403', '405', '406') else dk_dt
        body = update_bai1_in_body(body, code, dk_dt=code_dk_dt)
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
    if not os.path.exists(MD_BACKUP_PATH):
        shutil.copy2(MD_PATH, MD_BACKUP_PATH)
    with open(MD_BACKUP_PATH, "r", encoding="utf-8") as f:
        old_md = f.read()

    splits = re.split(r'### 📌 MÃ ĐỀ:\s*(\d+)', old_md)
    code_old = {}
    for i in range(1, len(splits), 2):
        c = splits[i]
        sec = splits[i + 1]
        b1_old = re.findall(r'^- [a-d]\).*$', sec[:sec.find('**Bài 2')], re.M)
        b1_old = [ln.replace('$$', '$').replace('$ = \\mathbf', ' = \\mathbf') for ln in b1_old]
        if c == '404':
            b1_old = [ln.replace(r'59\,643 : 7', r'59\,640 : 7') for ln in b1_old]
        b2_old = re.findall(r'^- [a-d]\).*$', sec[sec.find('**Bài 2'):sec.find('**Bài 3')], re.M)
        b3_old = re.findall(r'^- [a-d]\).*$', sec[sec.find('**Bài 3'):sec.find('**Bài 4')], re.M)
        code_old[c] = (b1_old, b2_old, b3_old)

    topics = [
        "Đặc điểm của hai đường thẳng song song (không bao giờ cắt nhau)",
        "Nhận biết các cặp cạnh song song trong hình chữ nhật, hình vuông, hình bình hành",
        "Tính chất các cặp cạnh đối diện song song trong các hình phẳng",
        "Cách vẽ hai đường thẳng song song và tính chất đường thẳng song song",
        "Đếm số cặp cạnh song song và nhận dạng song song trong thực tế",
        "Đổi đơn vị đo khối lượng (tấn, tạ, yến ↔ kg)",
        "Đổi đơn vị đo diện tích (m², dm² ↔ dm²)",
        "Đổi đơn vị đo thời gian (phút, giây)",
        "Tìm thành phần chưa biết trong phép cộng, phép trừ số có nhiều chữ số",
        "Làm tròn số đến hàng trăm nghìn",
        "Bài toán tìm hai số khi biết tổng và hiệu",
        "Bài toán thực tế hình chữ nhật kết hợp tìm hai số khi biết tổng và hiệu",
    ]

    codes = ['401', '402', '403', '404', '405', '406', '407']
    lines = [
        "# BẢNG ĐÁP ÁN & BAREM THANG ĐIỂM CHI TIẾT",
        "## PHIẾU BÀI TẬP CUỐI TUẦN -- TOÁN LỚP 4 (TUẦN 15)",
        "### Chủ đề: Hai đường thẳng song song -- Đặt tính, Tìm $x$, Đổi đơn vị đo & Bài toán Tổng - Hiệu",
        "### Bộ 7 Mã Đề: 401 -- 402 -- 403 -- 404 -- 405 -- 406 -- 407 (Lớp Toán Thầy Lĩnh)",
        "",
        "---",
        "",
        "## I. BẢNG ĐÁP ÁN TRẮC NGHIỆM (3,0 ĐIỂM -- 0,25 ĐIỂM/CÂU -- ĐÃ ĐA DẠNG HÓA 3A/3B/3C/3D)",
        "",
        "| Câu | Mã 401 | Mã 402 | Mã 403 | Mã 404 | Mã 405 | Mã 406 | Mã 407 | Nội dung kiến thức |",
        "| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |",
    ]
    for q in range(12):
        row_keys = " | ".join(f"**{NEW_KEYS[c][q]}**" for c in codes)
        lines.append(f"| **{q+1}** | {row_keys} | {topics[q]} |")

    lines += ["", "---", "", "## II. BAREM ĐIỂM TỰ LUẬN (7,0 ĐIỂM -- CHUẨN CHƯƠNG TRÌNH TOÁN LỚP 4)", ""]

    for c in codes:
        b1_old, b2_old, b3_old = code_old[c]
        lines.append(f"### 📌 MÃ ĐỀ: {c}")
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
        lines.append("**Bài 4 (1,5 điểm): Bài toán giải có lời văn (Chương trình Lớp 4)**")
        lines.append(f"- *Đề bài:* {d4['de']}")
        lines.append("- *Lời giải chi tiết:*")
        for st in d4['steps']:
            lines.append(f"  - {st}")
        lines.append("")

        d5 = BAI_5_DATA[c]
        lines.append("**Bài 5 (1,0 điểm): Bài toán nâng cao (Tính bằng cách thuận tiện nhất)**")
        lines.append(f"- *Đề bài:* {d5['expr']}")
        for st in d5['steps']:
            lines.append(f"  - {st}")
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

    cfg = {"dk_dt": 4, "dk_x": 3, "dk4": 13, "dk5": 10}
    tex_out = build_full_tex(orig_tex, **cfg)
    with open(TEX_PATH, "w", encoding="utf-8") as f:
        f.write(tex_out)

    for pass_no in (1, 2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "Phieu_Bai_Tap_Tuan_15_Toan4.tex"],
            cwd=CUR_DIR, capture_output=True, text=True, errors="replace"
        )
        if pass_no == 2 and res.returncode != 0:
            print("pdflatex error:", res.stdout[-1200:])

    pdf_path = os.path.join(CUR_DIR, "Phieu_Bai_Tap_Tuan_15_Toan4.pdf")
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
        p = os.path.join(CUR_DIR, f"Phieu_Bai_Tap_Tuan_15_Toan4{ext}")
        if os.path.exists(p):
            os.remove(p)

    update_dap_an_md()

if __name__ == "__main__":
    main()
