# -*- coding: utf-8 -*-
import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

data = {
    "base_filename": "Phieu_Kiem_Tra_Tuan_12_Buoi_02",
    "title_p1": "PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 8 - TUẦN 12 - BUỔI 02",
    "title_p2": "TOÁN 8 - TUẦN 12 - BUỔI 02",
    "codes": {
        "101": {
            "short": [
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 4\\text{ cm}, DB = 6\\text{ cm}, AE = 6\\text{ cm}$. Tính $EC =$", "9\\text{ cm}"),
                ("Cho $AB = 6\\text{ dm}$ và $CD = 30\\text{ cm}$. Tỉ số $\\dfrac{AB}{CD} =$", "2"),
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 3\\text{ cm}, AB = 9\\text{ cm}, DE = 4\\text{ cm}$. Tính $BC =$", "12\\text{ cm}"),
                ("Kết quả của phép tính $\\dfrac{3x - 1}{x + 2} + \\dfrac{5 - x}{x + 2} =$", "2"),
                ("Kết quả của phép tính $\\dfrac{x^2 + 1}{x - 1} - \\dfrac{2x}{x - 1} =$", "x - 1"),
                ("Mẫu thức chung của hai phân thức $\\dfrac{1}{x^2 - 4}$ và $\\dfrac{1}{x + 2}$ là:", "x^2 - 4"),
                ("Phân thức đối của phân thức $\\dfrac{x - 3}{2 - x}$ là:", "\\dfrac{x - 3}{x - 2}"),
                ("Rút gọn biểu thức $\\dfrac{1}{x - 1} - \\dfrac{1}{x + 1} =$", "\\dfrac{2}{x^2 - 1}"),
                ("Cùng thời điểm, cọc cao $1{,}5\\text{ m}$ bóng $2\\text{ m}$; cây bóng dài $8\\text{ m}$. Chiều cao cây là:", "6\\text{ m}"),
                ("Cho $P = \\dfrac{x}{x - 2} + \\dfrac{2}{2 - x}$. Giá trị của $P$ khi $x = 2026$ là:", "1")
            ],
            "q11": {
                "a": "\\dfrac{3x - 1}{x + 2} + \\dfrac{5 - x}{x + 2}",
                "b": "\\dfrac{x^2 + 1}{x - 1} - \\dfrac{2x}{x - 1}",
                "c": "\\dfrac{3x + 1}{x - 2} + \\dfrac{x + 5}{2 - x}",
                "d": "\\dfrac{x^2}{x - 3} + \\dfrac{9}{3 - x}",
                "e": "\\dfrac{2x - 7}{x - 4} - \\dfrac{x - 3}{4 - x}",
                "f": "\\dfrac{x^2 + 3}{x - 3} + \\dfrac{6x - 6}{3 - x}"
            },
            "q12": {
                "a": "(x - 3)(2x - 8) = 0",
                "b": "(2x - 1)^2 - 25 = 0",
                "c": "\\dfrac{3x + 1}{x - 2} = 4",
                "d": "x(x - 5) + 2(x - 5) = 0"
            },
            "q13": {
                "de": "Cho tam giác $ABC$ vuông tại $A$, có $AB = 9\\text{ cm}, AC = 12\\text{ cm}$. Điểm $M$ thuộc cạnh $AB$ sao cho $AM = 3\\text{ cm}$. Qua $M$ kẻ đường thẳng song song với $BC$, cắt $AC$ tại $N$.",
                "a": "(1,0 điểm) Tính độ dài các đoạn thẳng $BC, AN, MN$.",
                "b": "(1,0 điểm) Lấy điểm $D$ thuộc cạnh $BC$ sao cho $BD = 5\\text{ cm}$. Kẻ $DE \\perp AB$ tại $E$, $DF \\perp AC$ tại $F$. Chứng minh tứ giác $AEDF$ là hình chữ nhật và tính chu vi của nó."
            },
            "q14": {
                "de": "Tìm giá trị nhỏ nhất của biểu thức hai biến: $A = x^2 + y^2 - 4x + 6y + 25$."
            }
        },
        "102": {
            "short": [
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 6\\text{ cm}, DB = 9\\text{ cm}, AE = 8\\text{ cm}$. Tính $EC =$", "12\\text{ cm}"),
                ("Cho $MN = 12\\text{ cm}$ và $PQ = 30\\text{ cm}$. Tỉ số $\\dfrac{MN}{PQ} =$", "\\dfrac{2}{5}"),
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 4\\text{ cm}, AB = 12\\text{ cm}, DE = 5\\text{ cm}$. Tính $BC =$", "15\\text{ cm}"),
                ("Kết quả của phép tính $\\dfrac{4x - 3}{x + 1} + \\dfrac{6 - x}{x + 1} =$", "3"),
                ("Kết quả của phép tính $\\dfrac{x^2 + 4}{x - 2} - \\dfrac{4x}{x - 2} =$", "x - 2"),
                ("Mẫu thức chung của hai phân thức $\\dfrac{1}{x^2 - 9}$ và $\\dfrac{1}{x - 3}$ là:", "x^2 - 9"),
                ("Phân thức đối của phân thức $\\dfrac{x - 5}{3 - x}$ là:", "\\dfrac{x - 5}{x - 3}"),
                ("Rút gọn biểu thức $\\dfrac{1}{x - 2} - \\dfrac{1}{x + 2} =$", "\\dfrac{4}{x^2 - 4}"),
                ("Cùng thời điểm, cọc cao $1{,}6\\text{ m}$ bóng $2\\text{ m}$; cột điện bóng dài $10\\text{ m}$. Chiều cao cột điện là:", "8\\text{ m}"),
                ("Cho $P = \\dfrac{x}{x - 3} + \\dfrac{3}{3 - x}$. Giá trị của $P$ khi $x = 100$ là:", "1")
            ],
            "q11": {
                "a": "\\dfrac{4x - 3}{x + 1} + \\dfrac{6 - x}{x + 1}",
                "b": "\\dfrac{x^2 + 4}{x - 2} - \\dfrac{4x}{x - 2}",
                "c": "\\dfrac{4x + 2}{x - 3} + \\dfrac{x + 11}{3 - x}",
                "d": "\\dfrac{x^2}{x - 4} + \\dfrac{16}{4 - x}",
                "e": "\\dfrac{3x - 8}{x - 5} - \\dfrac{x - 2}{5 - x}",
                "f": "\\dfrac{x^2 + 5}{x - 2} + \\dfrac{4x + 1}{2 - x}"
            },
            "q12": {
                "a": "(x - 4)(2x - 6) = 0",
                "b": "(2x - 3)^2 - 49 = 0",
                "c": "\\dfrac{2x + 5}{x - 1} = 3",
                "d": "x(x - 4) + 3(x - 4) = 0"
            },
            "q13": {
                "de": "Cho tam giác $ABC$ vuông tại $A$, có $AB = 12\\text{ cm}, AC = 16\\text{ cm}$. Điểm $M$ thuộc cạnh $AB$ sao cho $AM = 3\\text{ cm}$. Qua $M$ kẻ đường thẳng song song với $BC$, cắt $AC$ tại $N$.",
                "a": "(1,0 điểm) Tính độ dài các đoạn thẳng $BC, AN, MN$.",
                "b": "(1,0 điểm) Lấy điểm $D$ thuộc cạnh $BC$ sao cho $BD = 5\\text{ cm}$. Kẻ $DE \\perp AB$ tại $E$, $DF \\perp AC$ tại $F$. Chứng minh tứ giác $AEDF$ là hình chữ nhật và tính chu vi của nó."
            },
            "q14": {
                "de": "Tìm giá trị nhỏ nhất của biểu thức hai biến: $A = x^2 + y^2 - 6x + 4y + 20$."
            }
        },
        "103": {
            "short": [
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 3\\text{ cm}, DB = 6\\text{ cm}, AE = 5\\text{ cm}$. Tính $EC =$", "10\\text{ cm}"),
                ("Cho $AB = 25\\text{ dm}$ và $CD = 50\\text{ cm}$. Tỉ số $\\dfrac{AB}{CD} =$", "5"),
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 5\\text{ cm}, AB = 15\\text{ cm}, DE = 6\\text{ cm}$. Tính $BC =$", "18\\text{ cm}"),
                ("Kết quả của phép tính $\\dfrac{5x - 2}{x + 3} + \\dfrac{14 - x}{x + 3} =$", "4"),
                ("Kết quả của phép tính $\\dfrac{x^2 + 9}{x - 3} - \\dfrac{6x}{x - 3} =$", "x - 3"),
                ("Mẫu thức chung của hai phân thức $\\dfrac{1}{x^2 - 16}$ và $\\dfrac{1}{x + 4}$ là:", "x^2 - 16"),
                ("Phân thức đối của phân thức $\\dfrac{x - 2}{1 - x}$ là:", "\\dfrac{x - 2}{x - 1}"),
                ("Rút gọn biểu thức $\\dfrac{1}{x - 3} - \\dfrac{1}{x + 3} =$", "\\dfrac{6}{x^2 - 9}"),
                ("Cùng thời điểm, cọc cao $1{,}2\\text{ m}$ bóng $1{,}8\\text{ m}$; tháp có bóng dài $15\\text{ m}$. Chiều cao tháp là:", "10\\text{ m}"),
                ("Cho $P = \\dfrac{x}{x - 5} + \\dfrac{5}{5 - x}$. Giá trị của $P$ khi $x = 2025$ là:", "1")
            ],
            "q11": {
                "a": "\\dfrac{5x - 2}{x + 3} + \\dfrac{14 - x}{x + 3}",
                "b": "\\dfrac{x^2 + 9}{x - 3} - \\dfrac{6x}{x - 3}",
                "c": "\\dfrac{5x + 3}{x - 2} + \\dfrac{x + 11}{2 - x}",
                "d": "\\dfrac{x^2}{x - 5} + \\dfrac{25}{5 - x}",
                "e": "\\dfrac{3x - 5}{x - 2} - \\dfrac{x - 1}{2 - x}",
                "f": "\\dfrac{x^2 + 8}{x - 4} + \\dfrac{8x - 8}{4 - x}"
            },
            "q12": {
                "a": "(x - 5)(3x - 9) = 0",
                "b": "(2x - 1)^2 - 9 = 0",
                "c": "\\dfrac{4x + 1}{x - 3} = 5",
                "d": "x(x - 6) + 2(x - 6) = 0"
            },
            "q13": {
                "de": "Cho tam giác $ABC$ vuông tại $A$, có $AB = 6\\text{ cm}, AC = 8\\text{ cm}$. Điểm $M$ thuộc cạnh $AB$ sao cho $AM = 3\\text{ cm}$. Qua $M$ kẻ đường thẳng song song với $BC$, cắt $AC$ tại $N$.",
                "a": "(1,0 điểm) Tính độ dài các đoạn thẳng $BC, AN, MN$.",
                "b": "(1,0 điểm) Lấy điểm $D$ thuộc cạnh $BC$ sao cho $BD = 5\\text{ cm}$. Kẻ $DE \\perp AB$ tại $E$, $DF \\perp AC$ tại $F$. Chứng minh tứ giác $AEDF$ là hình chữ nhật và tính chu vi của nó."
            },
            "q14": {
                "de": "Tìm giá trị nhỏ nhất của biểu thức hai biến: $A = x^2 + y^2 + 4x - 8y + 30$."
            }
        },
        "104": {
            "short": [
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 4\\text{ cm}, DB = 8\\text{ cm}, AE = 5\\text{ cm}$. Tính $EC =$", "10\\text{ cm}"),
                ("Cho $EF = 15\\text{ cm}$ và $GH = 45\\text{ cm}$. Tỉ số $\\dfrac{EF}{GH} =$", "\\dfrac{1}{3}"),
                ("Cho $\\Delta ABC, DE \\parallel BC$ ($D \\in AB, E \\in AC$). Biết $AD = 2\\text{ cm}, AB = 8\\text{ cm}, DE = 3\\text{ cm}$. Tính $BC =$", "12\\text{ cm}"),
                ("Kết quả của phép tính $\\dfrac{5x - 4}{x + 1} + \\dfrac{x + 10}{x + 1} =$", "6"),
                ("Kết quả của phép tính $\\dfrac{x^2 + 16}{x - 4} - \\dfrac{8x}{x - 4} =$", "x - 4"),
                ("Mẫu thức chung của hai phân thức $\\dfrac{1}{x^2 - 25}$ và $\\dfrac{1}{x - 5}$ là:", "x^2 - 25"),
                ("Phân thức đối của phân thức $\\dfrac{x - 4}{5 - x}$ là:", "\\dfrac{x - 4}{x - 5}"),
                ("Rút gọn biểu thức $\\dfrac{1}{x - 4} - \\dfrac{1}{x + 4} =$", "\\dfrac{8}{x^2 - 16}"),
                ("Cùng thời điểm, cọc cao $2\\text{ m}$ bóng $2{,}5\\text{ m}$; cây có bóng dài $15\\text{ m}$. Chiều cao cây là:", "12\\text{ m}"),
                ("Cho $P = \\dfrac{x}{x - 4} + \\dfrac{4}{4 - x}$. Giá trị của $P$ khi $x = 500$ là:", "1")
            ],
            "q11": {
                "a": "\\dfrac{6x - 5}{x + 2} + \\dfrac{15 - x}{x + 2}",
                "b": "\\dfrac{x^2 + 16}{x - 4} - \\dfrac{8x}{x - 4}",
                "c": "\\dfrac{6x + 4}{x - 3} + \\dfrac{x + 19}{3 - x}",
                "d": "\\dfrac{x^2}{x - 2} + \\dfrac{4}{2 - x}",
                "e": "\\dfrac{4x - 9}{x - 3} - \\dfrac{x - 3}{3 - x}",
                "f": "\\dfrac{x^2 + 10}{x - 5} + \\dfrac{10x - 15}{5 - x}"
            },
            "q12": {
                "a": "(x - 2)(3x - 12) = 0",
                "b": "(2x - 5)^2 - 9 = 0",
                "c": "\\dfrac{3x + 4}{x - 2} = 5",
                "d": "x(x - 3) + 4(x - 3) = 0"
            },
            "q13": {
                "de": "Cho tam giác $ABC$ vuông tại $A$, có $AB = 15\\text{ cm}, AC = 20\\text{ cm}$. Điểm $M$ thuộc cạnh $AB$ sao cho $AM = 6\\text{ cm}$. Qua $M$ kẻ đường thẳng song song với $BC$, cắt $AC$ tại $N$.",
                "a": "(1,0 điểm) Tính độ dài các đoạn thẳng $BC, AN, MN$.",
                "b": "(1,0 điểm) Lấy điểm $D$ thuộc cạnh $BC$ sao cho $BD = 10\\text{ cm}$. Kẻ $DE \\perp AB$ tại $E$, $DF \\perp AC$ tại $F$. Chứng minh tứ giác $AEDF$ là hình chữ nhật và tính chu vi của nó."
            },
            "q14": {
                "de": "Tìm giá trị nhỏ nhất của biểu thức hai biến: $A = x^2 + y^2 + 6x - 2y + 15$."
            }
        }
    }
}

if __name__ == '__main__':
    out_path = os.path.join(CUR_DIR, 'data_de.json')
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print('Successfully generated data_de.json')
