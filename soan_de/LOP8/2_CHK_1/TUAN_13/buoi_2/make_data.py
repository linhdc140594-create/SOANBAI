import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

data = {
    "base_filename": "Phieu_Kiem_Tra_Tuan_13_Buoi_02",
    "title_p1": "PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 8 - TUẦN 13 - BUỔI 02",
    "title_p2": "TOÁN 8 - TUẦN 13 - BUỔI 02",
    "codes": {
        "101": {
            "short": [
                [r"Tính: $\dfrac{3x}{2y} \cdot \dfrac{4y^2}{9x^2} =$", r"\dfrac{2y}{3x}"],
                [r"Tính: $\dfrac{6x^3}{5y} : \dfrac{3x^2}{10y} =$", r"4x"],
                [r"Phân thức nghịch đảo của $\dfrac{x - 2}{x + 3}$ là:", r"\dfrac{x + 3}{x - 2}"],
                [r"Cho $\triangle ABC, AM=2, MB=4, AN=3, NC=6$. Quan hệ $MN, BC$:", r"MN \parallel BC"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=6, AC=8, BD=3\text{ cm}$. Khi đó $CD =$", r"4\text{ cm}"],
                [r"Tính: $\dfrac{x + 2}{x - 3} \cdot \dfrac{x^2 - 9}{x + 2} =$", r"x + 3"],
                [r"Tính: $\dfrac{x^2 - 4}{x + 1} : (x - 2) =$", r"\dfrac{x + 2}{x + 1}"],
                [r"Điều kiện xác định của phân thức $\dfrac{x + 2}{x^2 - 9}$ là:", r"x \ne \pm 3"],
                [r"Cọc $2\text{ m}$ bóng $1{,}5\text{ m}$. Cùng lúc tòa nhà bóng $18\text{ m}$. Chiều cao nhà:", r"24\text{ m}"],
                [r"Giá trị của $P = \dfrac{x - 1}{x + 2} \cdot \dfrac{x + 2}{x - 1}$ tại $x = 10$ là:", r"1"]
            ],
            "q11": {
                "a": r"\dfrac{2x + 4}{x - 3} \cdot \dfrac{3x - 9}{x + 2}",
                "b": r"\dfrac{x^2 - 16}{x + 3} \cdot \dfrac{2x + 6}{x + 4}",
                "c": r"\dfrac{4x - 8}{x + 5} : \dfrac{2x - 4}{3x + 15}",
                "d": r"\dfrac{x^2 - 4x + 4}{x + 1} : \dfrac{x - 2}{x^2 - 1}",
                "e": r"\dfrac{x + 2}{x - 1} \cdot \dfrac{x^2 - 1}{x^2 - 4} : \dfrac{x + 1}{x - 2}",
                "f": r"\left(\dfrac{1}{x - 2} - \dfrac{1}{x + 2}\right) \cdot \dfrac{x^2 - 4}{4}"
            },
            "q12": {
                "a": r"(2x - 6)(3x + 12) = 0",
                "b": r"\dfrac{3x - 1}{4} = \dfrac{2x + 3}{3}",
                "c": r"\dfrac{x^2 - 16}{x - 4} = 7",
                "d": r"x(x - 5) + 2(x - 5) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$, $M$ là trung điểm của $AB$. Qua $M$ kẻ đường thẳng song song với $BC$ cắt cạnh $AC$ tại điểm $N$.",
                "a": r"Chứng minh $N$ là trung điểm của cạnh $AC$ và tính độ dài $MN$, biết $BC = 12\text{ cm}$.",
                "b": r"Trên tia đối của tia $NM$ lấy điểm $P$ sao cho $NP = NM$. Chứng minh tứ giác $AMCP$ là hình bình hành và $CP \parallel AB$."
            },
            "q14": {
                "de": r"Tìm giá trị lớn nhất của biểu thức: $A = \dfrac{6}{x^2 - 4x + 7}$ với $x \in \mathbb{R}$."
            }
        },
        "102": {
            "short": [
                [r"Tính: $\dfrac{4x}{3y} \cdot \dfrac{9y^2}{8x^2} =$", r"\dfrac{3y}{2x}"],
                [r"Tính: $\dfrac{8x^3}{3y} : \dfrac{4x^2}{9y} =$", r"6x"],
                [r"Phân thức nghịch đảo của $\dfrac{x - 3}{x + 4}$ là:", r"\dfrac{x + 4}{x - 3}"],
                [r"Cho $\triangle ABC, AM=3, MB=6, AN=4, NC=8$. Quan hệ $MN, BC$:", r"MN \parallel BC"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=5, AC=10, BD=3\text{ cm}$. Khi đó $CD =$", r"6\text{ cm}"],
                [r"Tính: $\dfrac{x + 3}{x - 4} \cdot \dfrac{x^2 - 16}{x + 3} =$", r"x + 4"],
                [r"Tính: $\dfrac{x^2 - 9}{x + 2} : (x - 3) =$", r"\dfrac{x + 3}{x + 2}"],
                [r"Điều kiện xác định của phân thức $\dfrac{x + 3}{x^2 - 16}$ là:", r"x \ne \pm 4"],
                [r"Cọc $2\text{ m}$ bóng $1{,}6\text{ m}$. Cùng lúc tòa nhà bóng $20\text{ m}$. Chiều cao nhà:", r"25\text{ m}"],
                [r"Giá trị của $P = \dfrac{x - 2}{x + 3} \cdot \dfrac{x + 3}{x - 2}$ tại $x = 15$ là:", r"1"]
            ],
            "q11": {
                "a": r"\dfrac{3x + 6}{x - 4} \cdot \dfrac{2x - 8}{x + 2}",
                "b": r"\dfrac{x^2 - 25}{x + 2} \cdot \dfrac{3x + 6}{x + 5}",
                "c": r"\dfrac{6x - 18}{x + 4} : \dfrac{3x - 9}{2x + 8}",
                "d": r"\dfrac{x^2 - 6x + 9}{x + 2} : \dfrac{x - 3}{x^2 - 4}",
                "e": r"\dfrac{x + 3}{x - 2} \cdot \dfrac{x^2 - 4}{x^2 - 9} : \dfrac{x + 2}{x - 3}",
                "f": r"\left(\dfrac{1}{x - 3} - \dfrac{1}{x + 3}\right) \cdot \dfrac{x^2 - 9}{6}"
            },
            "q12": {
                "a": r"(3x - 9)(2x + 10) = 0",
                "b": r"\dfrac{2x - 1}{3} = \dfrac{3x + 2}{5}",
                "c": r"\dfrac{x^2 - 25}{x - 5} = 8",
                "d": r"x(x - 4) + 3(x - 4) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$, $M$ là trung điểm của $AB$. Qua $M$ kẻ đường thẳng song song với $BC$ cắt cạnh $AC$ tại điểm $N$.",
                "a": r"Chứng minh $N$ là trung điểm của cạnh $AC$ và tính độ dài $MN$, biết $BC = 16\text{ cm}$.",
                "b": r"Trên tia đối của tia $NM$ lấy điểm $P$ sao cho $NP = NM$. Chứng minh tứ giác $AMCP$ là hình bình hành và $CP \parallel AB$."
            },
            "q14": {
                "de": r"Tìm giá trị lớn nhất của biểu thức: $B = \dfrac{8}{x^2 - 6x + 13}$ với $x \in \mathbb{R}$."
            }
        },
        "103": {
            "short": [
                [r"Tính: $\dfrac{5x}{2y} \cdot \dfrac{4y^2}{15x^2} =$", r"\dfrac{2y}{3x}"],
                [r"Tính: $\dfrac{9x^3}{4y} : \dfrac{3x^2}{8y} =$", r"6x"],
                [r"Phân thức nghịch đảo của $\dfrac{x - 4}{x + 5}$ là:", r"\dfrac{x + 5}{x - 4}"],
                [r"Cho $\triangle ABC, AM=2, MB=6, AN=3, NC=9$. Quan hệ $MN, BC$:", r"MN \parallel BC"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=8, AC=12, BD=4\text{ cm}$. Khi đó $CD =$", r"6\text{ cm}"],
                [r"Tính: $\dfrac{x + 4}{x - 5} \cdot \dfrac{x^2 - 25}{x + 4} =$", r"x + 5"],
                [r"Tính: $\dfrac{x^2 - 16}{x + 3} : (x - 4) =$", r"\dfrac{x + 4}{x + 3}"],
                [r"Điều kiện xác định của phân thức $\dfrac{x + 1}{x^2 - 25}$ là:", r"x \ne \pm 5"],
                [r"Cọc $1{,}5\text{ m}$ bóng $1\text{ m}$. Cùng lúc cột điện bóng $8\text{ m}$. Chiều cao cột:", r"12\text{ m}"],
                [r"Giá trị của $P = \dfrac{x - 4}{x + 1} \cdot \dfrac{x + 1}{x - 4}$ tại $x = 20$ là:", r"1"]
            ],
            "q11": {
                "a": r"\dfrac{4x + 8}{x - 2} \cdot \dfrac{2x - 4}{x + 2}",
                "b": r"\dfrac{x^2 - 9}{x + 4} \cdot \dfrac{2x + 8}{x + 3}",
                "c": r"\dfrac{5x - 10}{x + 3} : \dfrac{x - 2}{2x + 6}",
                "d": r"\dfrac{x^2 - 2x + 1}{x + 3} : \dfrac{x - 1}{x^2 - 9}",
                "e": r"\dfrac{x + 4}{x - 1} \cdot \dfrac{x^2 - 1}{x^2 - 16} : \dfrac{x + 1}{x - 4}",
                "f": r"\left(\dfrac{1}{x - 1} - \dfrac{1}{x + 1}\right) \cdot \dfrac{x^2 - 1}{2}"
            },
            "q12": {
                "a": r"(2x - 8)(4x + 12) = 0",
                "b": r"\dfrac{4x - 3}{5} = \dfrac{3x + 1}{4}",
                "c": r"\dfrac{x^2 - 9}{x - 3} = 8",
                "d": r"x(x - 6) + 2(x - 6) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$, $M$ là trung điểm của $AB$. Qua $M$ kẻ đường thẳng song song với $BC$ cắt cạnh $AC$ tại điểm $N$.",
                "a": r"Chứng minh $N$ là trung điểm của cạnh $AC$ và tính độ dài $MN$, biết $BC = 14\text{ cm}$.",
                "b": r"Trên tia đối của tia $NM$ lấy điểm $P$ sao cho $NP = NM$. Chứng minh tứ giác $AMCP$ là hình bình hành và $CP \parallel AB$."
            },
            "q14": {
                "de": r"Tìm giá trị lớn nhất của biểu thức: $C = \dfrac{10}{x^2 - 2x + 6}$ với $x \in \mathbb{R}$."
            }
        },
        "104": {
            "short": [
                [r"Tính: $\dfrac{2x}{5y} \cdot \dfrac{15y^2}{4x^2} =$", r"\dfrac{3y}{2x}"],
                [r"Tính: $\dfrac{10x^3}{3y} : \dfrac{5x^2}{6y} =$", r"4x"],
                [r"Phân thức nghịch đảo của $\dfrac{x - 5}{x + 2}$ là:", r"\dfrac{x + 2}{x - 5}"],
                [r"Cho $\triangle ABC, AM=4, MB=8, AN=5, NC=10$. Quan hệ $MN, BC$:", r"MN \parallel BC"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=9, AC=12, BD=6\text{ cm}$. Khi đó $CD =$", r"8\text{ cm}"],
                [r"Tính: $\dfrac{x + 1}{x - 6} \cdot \dfrac{x^2 - 36}{x + 1} =$", r"x + 6"],
                [r"Tính: $\dfrac{x^2 - 25}{x + 1} : (x - 5) =$", r"\dfrac{x + 5}{x + 1}"],
                [r"Điều kiện xác định của phân thức $\dfrac{x - 2}{x^2 - 36}$ là:", r"x \ne \pm 6"],
                [r"Cọc $2\text{ m}$ bóng $2{,}5\text{ m}$. Cùng lúc cây cổ thụ bóng $15\text{ m}$. Chiều cao cây:", r"12\text{ m}"],
                [r"Giá trị của $P = \dfrac{x - 5}{x + 4} \cdot \dfrac{x + 4}{x - 5}$ tại $x = 25$ là:", r"1"]
            ],
            "q11": {
                "a": r"\dfrac{5x + 15}{x - 1} \cdot \dfrac{2x - 2}{x + 3}",
                "b": r"\dfrac{x^2 - 36}{x + 1} \cdot \dfrac{3x + 3}{x + 6}",
                "c": r"\dfrac{8x - 16}{x + 2} : \dfrac{2x - 4}{3x + 6}",
                "d": r"\dfrac{x^2 - 8x + 16}{x + 1} : \dfrac{x - 4}{x^2 - 1}",
                "e": r"\dfrac{x + 5}{x - 3} \cdot \dfrac{x^2 - 9}{x^2 - 25} : \dfrac{x + 3}{x - 5}",
                "f": r"\left(\dfrac{1}{x - 4} - \dfrac{1}{x + 4}\right) \cdot \dfrac{x^2 - 16}{8}"
            },
            "q12": {
                "a": r"(4x - 8)(3x + 15) = 0",
                "b": r"\dfrac{3x - 2}{5} = \dfrac{x + 2}{2}",
                "c": r"\dfrac{x^2 - 36}{x - 6} = 10",
                "d": r"x(x - 7) + 3(x - 7) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$, $M$ là trung điểm của $AB$. Qua $M$ kẻ đường thẳng song song với $BC$ cắt cạnh $AC$ tại điểm $N$.",
                "a": r"Chứng minh $N$ là trung điểm của cạnh $AC$ và tính độ dài $MN$, biết $BC = 18\text{ cm}$.",
                "b": r"Trên tia đối của tia $NM$ lấy điểm $P$ sao cho $NP = NM$. Chứng minh tứ giác $AMCP$ là hình bình hành và $CP \parallel AB$."
            },
            "q14": {
                "de": r"Tìm giá trị lớn nhất của biểu thức: $D = \dfrac{12}{x^2 - 8x + 20}$ với $x \in \mathbb{R}$."
            }
        }
    }
}

out_path = os.path.join(CUR_DIR, "data_de.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Generated {out_path}")
