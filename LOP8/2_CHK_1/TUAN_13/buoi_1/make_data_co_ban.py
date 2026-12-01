import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

data = {
    "title_p1": "PHIẾU RÈN LUYỆN TOÁN 8 - TUẦN 13 - BUỔI 01",
    "title_p2": "TOÁN 8 - TUẦN 13 - BUỔI 01 (RÈN LUYỆN PHÉP TÍNH PHÂN THỨC)",
    "base_filename": "Phieu_Ren_Luyen_Co_Ban_Tuan_13_Buoi_01",
    "codes": {
        "101": {
            "q1": {
                "a": r"$\dfrac{3x - 1}{x + 2} + \dfrac{5 - x}{x + 2}$",
                "b": r"$\dfrac{2x + 5}{x - 3} + \dfrac{x - 14}{x - 3}$",
                "c": r"$\dfrac{x^2 + 4}{x - 2} - \dfrac{4x}{x - 2}$",
                "d": r"$\dfrac{x^2 + 6x}{x + 3} - \dfrac{-9}{x + 3}$",
                "e": r"$\dfrac{2x + 1}{x - 3} + \dfrac{x + 4}{3 - x}$",
                "f": r"$\dfrac{4x - 1}{x - 2} + \dfrac{x + 5}{2 - x}$",
                "g": r"$\dfrac{x^2}{x - 5} + \dfrac{25}{5 - x}$",
                "h": r"$\dfrac{x^2}{x - 2} + \dfrac{4}{2 - x}$",
                "i": r"$\dfrac{x^2 + 5}{x - 2} + \dfrac{4x + 1}{2 - x}$",
                "j": r"$\dfrac{3x^2 - 4}{x - 2} - \dfrac{2x^2}{x - 2}$"
            },
            "q2": {
                "a": r"$\dfrac{1}{x - 1} - \dfrac{1}{x + 1}$",
                "b": r"$\dfrac{1}{x - 2} + \dfrac{1}{x + 2}$",
                "c": r"$\dfrac{x}{x - 3} - \dfrac{x}{x + 3}$",
                "d": r"$\dfrac{1}{x} - \dfrac{1}{x + 2}$",
                "e": r"$\dfrac{x + 6}{x^2 - 4} - \dfrac{2}{x - 2}$",
                "f": r"$\dfrac{2x - 4}{x^2 - 4} + \dfrac{1}{x + 2}$",
                "g": r"$\dfrac{x + 1}{x^2 - 9} + \dfrac{1}{3 - x}$",
                "h": r"$\dfrac{2x + 2}{x^2 - 1} - \dfrac{1}{x - 1}$",
                "i": r"$\dfrac{x^2}{x^2 - 1} - \dfrac{x}{x + 1}$",
                "j": r"$\dfrac{x}{x - 2} - \dfrac{2}{x + 2}$"
            }
        },
        "102": {
            "q1": {
                "a": r"$\dfrac{4x - 1}{x + 3} + \dfrac{7 - x}{x + 3}$",
                "b": r"$\dfrac{3x + 7}{x - 2} + \dfrac{x - 15}{x - 2}$",
                "c": r"$\dfrac{x^2 + 9}{x - 3} - \dfrac{6x}{x - 3}$",
                "d": r"$\dfrac{x^2 + 8x}{x + 4} - \dfrac{-16}{x + 4}$",
                "e": r"$\dfrac{3x + 1}{x - 2} + \dfrac{2x + 3}{2 - x}$",
                "f": r"$\dfrac{5x - 2}{x - 3} + \dfrac{x + 10}{3 - x}$",
                "g": r"$\dfrac{x^2}{x - 4} + \dfrac{16}{4 - x}$",
                "h": r"$\dfrac{x^2}{x - 7} + \dfrac{49}{7 - x}$",
                "i": r"$\dfrac{x^2 + 3}{x - 3} + \dfrac{6x - 6}{3 - x}$",
                "j": r"$\dfrac{4x^2 - 9}{x - 3} - \dfrac{3x^2}{x - 3}$"
            },
            "q2": {
                "a": r"$\dfrac{1}{x - 2} - \dfrac{1}{x + 2}$",
                "b": r"$\dfrac{1}{x - 3} + \dfrac{1}{x + 3}$",
                "c": r"$\dfrac{x}{x - 2} - \dfrac{x}{x + 2}$",
                "d": r"$\dfrac{1}{x} - \dfrac{1}{x + 3}$",
                "e": r"$\dfrac{x + 9}{x^2 - 9} - \dfrac{2}{x - 3}$",
                "f": r"$\dfrac{2x - 6}{x^2 - 9} + \dfrac{1}{x + 3}$",
                "g": r"$\dfrac{x + 1}{x^2 - 16} + \dfrac{1}{4 - x}$",
                "h": r"$\dfrac{2x + 4}{x^2 - 4} - \dfrac{1}{x - 2}$",
                "i": r"$\dfrac{x^2}{x^2 - 4} - \dfrac{x}{x + 2}$",
                "j": r"$\dfrac{x}{x - 3} - \dfrac{3}{x + 3}$"
            }
        },
        "103": {
            "q1": {
                "a": r"$\dfrac{5x - 2}{x + 2} + \dfrac{10 - x}{x + 2}$",
                "b": r"$\dfrac{4x + 6}{x - 3} + \dfrac{x - 21}{x - 3}$",
                "c": r"$\dfrac{x^2 + 1}{x - 1} - \dfrac{2x}{x - 1}$",
                "d": r"$\dfrac{x^2 + 4x}{x + 2} - \dfrac{-4}{x + 2}$",
                "e": r"$\dfrac{4x + 1}{x - 4} + \dfrac{3x + 5}{4 - x}$",
                "f": r"$\dfrac{3x + 2}{x - 4} + \dfrac{x - 6}{4 - x}$",
                "g": r"$\dfrac{x^2}{x - 6} + \dfrac{36}{6 - x}$",
                "h": r"$\dfrac{x^2}{x - 8} + \dfrac{64}{8 - x}$",
                "i": r"$\dfrac{x^2 + 8}{x - 4} + \dfrac{8x - 8}{4 - x}$",
                "j": r"$\dfrac{2x^2 - 16}{x - 4} - \dfrac{x^2}{x - 4}$"
            },
            "q2": {
                "a": r"$\dfrac{1}{x - 3} - \dfrac{1}{x + 3}$",
                "b": r"$\dfrac{1}{x - 1} + \dfrac{1}{x + 1}$",
                "c": r"$\dfrac{x}{x - 4} - \dfrac{x}{x + 4}$",
                "d": r"$\dfrac{1}{x} - \dfrac{1}{x + 4}$",
                "e": r"$\dfrac{x + 12}{x^2 - 16} - \dfrac{2}{x - 4}$",
                "f": r"$\dfrac{2x - 8}{x^2 - 16} + \dfrac{1}{x + 4}$",
                "g": r"$\dfrac{x + 1}{x^2 - 25} + \dfrac{1}{5 - x}$",
                "h": r"$\dfrac{2x + 6}{x^2 - 9} - \dfrac{1}{x - 3}$",
                "i": r"$\dfrac{x^2}{x^2 - 9} - \dfrac{x}{x + 3}$",
                "j": r"$\dfrac{x}{x - 4} - \dfrac{4}{x + 4}$"
            }
        },
        "104": {
            "q1": {
                "a": r"$\dfrac{3x - 2}{x + 1} + \dfrac{4 - x}{x + 1}$",
                "b": r"$\dfrac{2x + 8}{x - 4} + \dfrac{x - 20}{x - 4}$",
                "c": r"$\dfrac{x^2 + 16}{x - 4} - \dfrac{8x}{x - 4}$",
                "d": r"$\dfrac{x^2 + 10x}{x + 5} - \dfrac{-25}{x + 5}$",
                "e": r"$\dfrac{2x + 3}{x - 5} + \dfrac{x + 8}{5 - x}$",
                "f": r"$\dfrac{6x - 1}{x - 2} + \dfrac{x + 9}{2 - x}$",
                "g": r"$\dfrac{x^2}{x - 3} + \dfrac{9}{3 - x}$",
                "h": r"$\dfrac{x^2}{x - 9} + \dfrac{81}{9 - x}$",
                "i": r"$\dfrac{x^2 + 10}{x - 5} + \dfrac{10x - 15}{5 - x}$",
                "j": r"$\dfrac{5x^2 - 25}{x - 5} - \dfrac{4x^2}{x - 5}$"
            },
            "q2": {
                "a": r"$\dfrac{1}{x - 4} - \dfrac{1}{x + 4}$",
                "b": r"$\dfrac{1}{x - 5} + \dfrac{1}{x + 5}$",
                "c": r"$\dfrac{x}{x - 1} - \dfrac{x}{x + 1}$",
                "d": r"$\dfrac{1}{x} - \dfrac{1}{x + 5}$",
                "e": r"$\dfrac{x + 15}{x^2 - 25} - \dfrac{2}{x - 5}$",
                "f": r"$\dfrac{2x - 10}{x^2 - 25} + \dfrac{1}{x + 5}$",
                "g": r"$\dfrac{x + 1}{x^2 - 36} + \dfrac{1}{6 - x}$",
                "h": r"$\dfrac{2x + 8}{x^2 - 16} - \dfrac{1}{x - 4}$",
                "i": r"$\dfrac{x^2}{x^2 - 16} - \dfrac{x}{x + 4}$",
                "j": r"$\dfrac{x}{x - 5} - \dfrac{5}{x + 5}$"
            }
        }
    }
}

output_path = os.path.join(CUR_DIR, "data_de_co_ban.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Created {output_path} successfully!")
