import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

data = {
    "base_filename": "Phieu_Kiem_Tra_Tuan_13_Buoi_01",
    "title_p1": "PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 8 - TUẦN 13 - BUỔI 01",
    "title_p2": "TOÁN 8 - TUẦN 13 - BUỔI 01",
    "codes": {
        "101": {
            "short": [
                [r"Cho $\triangle ABC$, phân giác $AD$ ($D \in BC$). Khi đó tỉ số $\dfrac{DB}{DC} =$", r"\dfrac{AB}{AC}"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=4, AC=6, BC=5\text{ cm}$. $DB =$", r"2\text{ cm}"],
                [r"$\triangle ABC, MN \parallel BC$. Biết $AM=3, MB=6, AN=4$. $NC =$", r"8"],
                [r"$\triangle ABC$, đường trung bình $MN$, $BC = 12\text{ cm}$. $MN =$", r"6\text{ cm}"],
                [r"Thực hiện phép tính: $\dfrac{3x}{x + 1} + \dfrac{3}{x + 1} =$", r"3"],
                [r"Thực hiện phép tính: $\dfrac{x^2}{x - 2} - \dfrac{4}{x - 2} =$", r"x + 2"],
                [r"Điền kết quả: $\dfrac{x}{x - 3} + \dfrac{3}{3 - x} =$", r"1"],
                [r"ĐKXĐ của phân thức $\dfrac{2x + 1}{(x - 2)(x + 3)}$ là:", r"x \ne 2; x \ne -3"],
                [r"Cho $AB \parallel CD$, biết $OA=3, AC=6, OB=4$. Tính $BD =$", r"8"],
                [r"Tính giá trị của phân thức $P = \dfrac{x^2 - 1}{x - 1}$ tại $x = 5$:", r"6"]
            ],
            "q11": {
                "a": r"\dfrac{3x - 1}{x + 2} + \dfrac{5 - x}{x + 2}",
                "b": r"\dfrac{x^2 + 4}{x - 2} - \dfrac{4x}{x - 2}",
                "c": r"\dfrac{x^2}{x - 5} + \dfrac{25}{5 - x}",
                "d": r"\dfrac{1}{x - 1} - \dfrac{1}{x + 1}",
                "e": r"\dfrac{x + 6}{x^2 - 4} - \dfrac{2}{x - 2}",
                "f": r"\dfrac{x}{x - 1} - \dfrac{1}{x + 1} - \dfrac{2}{x^2 - 1}"
            },
            "q12": {
                "a": r"\dfrac{2x - 3}{3} - \dfrac{x + 1}{2} = 1",
                "b": r"(2x - 4)(3x + 9) = 0",
                "c": r"\dfrac{x^2 - 9}{x + 3} = 0",
                "d": r"(x - 3)^2 - (x - 3)(x + 2) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$ có $AB = 6\text{ cm}, AC = 9\text{ cm}$ và $BC = 10\text{ cm}$. Tia phân giác của góc $A$ cắt cạnh $BC$ tại điểm $D$.",
                "a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
                "b": r"Qua $D$ kẻ đường thẳng song song với $AC$ cắt cạnh $AB$ tại điểm $E$. Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$."
            },
            "q14": {
                "de": r"Tìm tất cả các số nguyên $x$ để phân thức $P = \dfrac{2x + 5}{x + 1}$ ($x \ne -1$) nhận giá trị nguyên."
            }
        },
        "102": {
            "short": [
                [r"Cho $\triangle MNP$, phân giác $MI$ ($I \in NP$). Khi đó tỉ số $\dfrac{IN}{IP} =$", r"\dfrac{MN}{MP}"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=6, AC=9, BC=10\text{ cm}$. $DC =$", r"6\text{ cm}"],
                [r"$\triangle ABC, MN \parallel BC$. Biết $AM=2, MB=4, AN=3$. $NC =$", r"6"],
                [r"$\triangle ABC$, đường trung bình $MN$, $BC = 16\text{ cm}$. $MN =$", r"8\text{ cm}"],
                [r"Thực hiện phép tính: $\dfrac{4x}{x + 1} + \dfrac{4}{x + 1} =$", r"4"],
                [r"Thực hiện phép tính: $\dfrac{x^2}{x - 3} - \dfrac{9}{x - 3} =$", r"x + 3"],
                [r"Điền kết quả: $\dfrac{x}{x - 4} + \dfrac{4}{4 - x} =$", r"1"],
                [r"ĐKXĐ của phân thức $\dfrac{3x - 1}{(x - 3)(x + 4)}$ là:", r"x \ne 3; x \ne -4"],
                [r"Cho $AB \parallel CD$, biết $OA=2, AC=4, OB=3$. Tính $BD =$", r"6"],
                [r"Tính giá trị của phân thức $P = \dfrac{x^2 - 4}{x - 2}$ tại $x = 6$:", r"8"]
            ],
            "q11": {
                "a": r"\dfrac{4x - 1}{x + 3} + \dfrac{7 - x}{x + 3}",
                "b": r"\dfrac{x^2 + 9}{x - 3} - \dfrac{6x}{x - 3}",
                "c": r"\dfrac{x^2}{x - 4} + \dfrac{16}{4 - x}",
                "d": r"\dfrac{1}{x - 2} - \dfrac{1}{x + 2}",
                "e": r"\dfrac{x + 9}{x^2 - 9} - \dfrac{2}{x - 3}",
                "f": r"\dfrac{x}{x - 2} - \dfrac{2}{x + 2} - \dfrac{8}{x^2 - 4}"
            },
            "q12": {
                "a": r"\dfrac{3x - 1}{2} - \dfrac{x + 3}{3} = 2",
                "b": r"(2x - 6)(3x + 6) = 0",
                "c": r"\dfrac{x^2 - 16}{x + 4} = 0",
                "d": r"(x - 4)^2 - (x - 4)(x + 1) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$ có $AB = 8\text{ cm}, AC = 12\text{ cm}$ và $BC = 15\text{ cm}$. Tia phân giác của góc $A$ cắt cạnh $BC$ tại điểm $D$.",
                "a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
                "b": r"Qua $D$ kẻ đường thẳng song song với $AC$ cắt cạnh $AB$ tại điểm $E$. Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$."
            },
            "q14": {
                "de": r"Tìm tất cả các số nguyên $x$ để phân thức $Q = \dfrac{2x + 7}{x + 2}$ ($x \ne -2$) nhận giá trị nguyên."
            }
        },
        "103": {
            "short": [
                [r"Cho $\triangle DEF$, phân giác $DK$ ($K \in EF$). Khi đó tỉ số $\dfrac{KE}{KF} =$", r"\dfrac{DE}{DF}"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=4, AC=8, BC=9\text{ cm}$. $DB =$", r"3\text{ cm}"],
                [r"$\triangle ABC, MN \parallel BC$. Biết $AM=4, MB=8, AN=3$. $NC =$", r"6"],
                [r"$\triangle ABC$, đường trung bình $MN$, $BC = 18\text{ cm}$. $MN =$", r"9\text{ cm}"],
                [r"Thực hiện phép tính: $\dfrac{5x}{x + 1} + \dfrac{5}{x + 1} =$", r"5"],
                [r"Thực hiện phép tính: $\dfrac{x^2}{x - 4} - \dfrac{16}{x - 4} =$", r"x + 4"],
                [r"Điền kết quả: $\dfrac{x}{x - 5} + \dfrac{5}{5 - x} =$", r"1"],
                [r"ĐKXĐ của phân thức $\dfrac{x + 5}{(x - 1)(x + 5)}$ là:", r"x \ne 1; x \ne -5"],
                [r"Cho $AB \parallel CD$, biết $OA=4, AC=6, OB=6$. Tính $BD =$", r"9"],
                [r"Tính giá trị của phân thức $P = \dfrac{x^2 - 9}{x - 3}$ tại $x = 7$:", r"10"]
            ],
            "q11": {
                "a": r"\dfrac{5x - 2}{x + 2} + \dfrac{10 - x}{x + 2}",
                "b": r"\dfrac{x^2 + 1}{x - 1} - \dfrac{2x}{x - 1}",
                "c": r"\dfrac{x^2}{x - 6} + \dfrac{36}{6 - x}",
                "d": r"\dfrac{1}{x - 3} - \dfrac{1}{x + 3}",
                "e": r"\dfrac{x + 12}{x^2 - 16} - \dfrac{2}{x - 4}",
                "f": r"\dfrac{x}{x - 3} - \dfrac{3}{x + 3} - \dfrac{18}{x^2 - 9}"
            },
            "q12": {
                "a": r"\dfrac{2x + 5}{3} - \dfrac{x - 1}{2} = 3",
                "b": r"(3x - 6)(2x + 8) = 0",
                "c": r"\dfrac{x^2 - 25}{x + 5} = 0",
                "d": r"(x - 2)^2 - (x - 2)(x + 3) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$ có $AB = 4\text{ cm}, AC = 6\text{ cm}$ và $BC = 5\text{ cm}$. Tia phân giác của góc $A$ cắt cạnh $BC$ tại điểm $D$.",
                "a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
                "b": r"Qua $D$ kẻ đường thẳng song song với $AC$ cắt cạnh $AB$ tại điểm $E$. Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$."
            },
            "q14": {
                "de": r"Tìm tất cả các số nguyên $x$ để phân thức $R = \dfrac{3x + 8}{x + 2}$ ($x \ne -2$) nhận giá trị nguyên."
            }
        },
        "104": {
            "short": [
                [r"Cho $\triangle HIK$, phân giác $HM$ ($M \in IK$). Khi đó tỉ số $\dfrac{MI}{MK} =$", r"\dfrac{HI}{HK}"],
                [r"$\triangle ABC$, phân giác $AD$, $AB=6, AC=4, BC=5\text{ cm}$. $DC =$", r"2\text{ cm}"],
                [r"$\triangle ABC, MN \parallel BC$. Biết $AM=3, MB=6, AN=2$. $NC =$", r"4"],
                [r"$\triangle ABC$, đường trung bình $MN$, $BC = 20\text{ cm}$. $MN =$", r"10\text{ cm}"],
                [r"Thực hiện phép tính: $\dfrac{6x}{x + 1} + \dfrac{6}{x + 1} =$", r"6"],
                [r"Thực hiện phép tính: $\dfrac{x^2}{x - 5} - \dfrac{25}{x - 5} =$", r"x + 5"],
                [r"Điền kết quả: $\dfrac{x}{x - 6} + \dfrac{6}{6 - x} =$", r"1"],
                [r"ĐKXĐ của phân thức $\dfrac{2x + 3}{(x - 4)(x + 6)}$ là:", r"x \ne 4; x \ne -6"],
                [r"Cho $AB \parallel CD$, biết $OA=3, AC=6, OB=5$. Tính $BD =$", r"10"],
                [r"Tính giá trị của phân thức $P = \dfrac{x^2 - 16}{x - 4}$ tại $x = 8$:", r"12"]
            ],
            "q11": {
                "a": r"\dfrac{6x - 1}{x + 4} + \dfrac{21 - x}{x + 4}",
                "b": r"\dfrac{x^2 + 16}{x - 4} - \dfrac{8x}{x - 4}",
                "c": r"\dfrac{x^2}{x - 7} + \dfrac{49}{7 - x}",
                "d": r"\dfrac{1}{x - 4} - \dfrac{1}{x + 4}",
                "e": r"\dfrac{x + 15}{x^2 - 25} - \dfrac{2}{x - 5}",
                "f": r"\dfrac{x}{x - 4} - \dfrac{4}{x + 4} - \dfrac{32}{x^2 - 16}"
            },
            "q12": {
                "a": r"\dfrac{3x + 1}{4} - \dfrac{x - 3}{2} = 2",
                "b": r"(2x - 8)(3x + 3) = 0",
                "c": r"\dfrac{x^2 - 36}{x + 6} = 0",
                "d": r"(x - 5)^2 - (x - 5)(x + 1) = 0"
            },
            "q13": {
                "de": r"Cho tam giác $ABC$ có $AB = 9\text{ cm}, AC = 6\text{ cm}$ và $BC = 10\text{ cm}$. Tia phân giác của góc $A$ cắt cạnh $BC$ tại điểm $D$.",
                "a": r"Tính độ dài các đoạn thẳng $DB$ và $DC$.",
                "b": r"Qua $D$ kẻ đường thẳng song song với $AB$ cắt cạnh $AC$ tại điểm $E$. Tính độ dài đoạn thẳng $DE$ và chứng minh tam giác $ADE$ cân tại $E$."
            },
            "q14": {
                "de": r"Tìm tất cả các số nguyên $x$ để phân thức $S = \dfrac{3x + 7}{x + 1}$ ($x \ne -1$) nhận giá trị nguyên."
            }
        }
    }
}

json_path = os.path.join(CUR_DIR, 'data_de.json')
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Exported data_de.json with {len(data['codes'])} codes.")
