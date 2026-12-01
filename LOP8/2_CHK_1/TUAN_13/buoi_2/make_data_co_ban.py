import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

data = {
    "title_p1": "PHIẾU RÈN LUYỆN TOÁN 8 - TUẦN 13 - BUỔI 02",
    "title_p2": "TOÁN 8 - TUẦN 13 - BUỔI 02 (RÈN LUYỆN PHÉP TÍNH PHÂN THỨC)",
    "base_filename": "Phieu_Ren_Luyen_Co_Ban_Tuan_13_Buoi_02",
    "codes": {
        "101": {
            "q1": {
                "a": r"$\dfrac{2x + 4}{x - 3} \cdot \dfrac{3x - 9}{x + 2}$",
                "b": r"$\dfrac{x^2 - 16}{x + 3} \cdot \dfrac{2x + 6}{x + 4}$",
                "c": r"$\dfrac{4x - 8}{x + 5} : \dfrac{2x - 4}{3x + 15}$",
                "d": r"$\dfrac{x^2 - 9}{x + 2} : \dfrac{x - 3}{2x + 4}$",
                "e": r"$\dfrac{x^2 - 4x + 4}{x + 3} \cdot \dfrac{2x + 6}{x - 2}$",
                "f": r"$\dfrac{x^2 - 4x + 4}{x + 1} : \dfrac{x - 2}{x^2 - 1}$",
                "g": r"$\dfrac{3x^2}{x - 2} \cdot \dfrac{x^2 - 4}{6x}$",
                "h": r"$\dfrac{x^2 - 25}{2x} : \dfrac{x + 5}{4x^2}$",
                "i": r"$\dfrac{x - 3}{x + 2} \cdot \dfrac{x^2 - 4}{3 - x}$",
                "j": r"$\dfrac{x^2 - 9}{2x + 4} : \dfrac{3 - x}{x + 2}$"
            },
            "q2": {
                "a": r"$\dfrac{x + 2}{x - 1} \cdot \dfrac{x^2 - 1}{x^2 - 4} : \dfrac{x + 1}{x - 2}$",
                "b": r"$\left(\dfrac{1}{x - 2} - \dfrac{1}{x + 2}\right) \cdot \dfrac{x^2 - 4}{4}$",
                "c": r"$\left(\dfrac{1}{x - 1} + \dfrac{1}{x + 1}\right) : \dfrac{2x}{x^2 - 1}$",
                "d": r"$\dfrac{x - 3}{x + 1} \cdot \dfrac{x + 2}{x - 3} \cdot \dfrac{x + 1}{x + 2}$",
                "e": r"$\left(\dfrac{x + 1}{x - 2} - \dfrac{3}{x - 2}\right) : \dfrac{x - 2}{x + 3}$",
                "f": r"$\left(\dfrac{x^2}{x - 3} - \dfrac{9}{x - 3}\right) \cdot \dfrac{1}{x + 3}$",
                "g": r"$\left(1 - \dfrac{2}{x}\right) \cdot \dfrac{x^2}{x - 2}$",
                "h": r"$\left(1 + \dfrac{3}{x}\right) : \dfrac{x + 3}{x^2}$",
                "i": r"$\left(\dfrac{1}{x} - \dfrac{1}{x + 2}\right) : \dfrac{2}{x(x + 2)}$",
                "j": r"$\left(\dfrac{x - 1}{x + 1} + 1\right) \cdot \dfrac{x + 1}{2x}$"
            }
        },
        "102": {
            "q1": {
                "a": r"$\dfrac{3x + 6}{x - 4} \cdot \dfrac{2x - 8}{x + 2}$",
                "b": r"$\dfrac{x^2 - 25}{x + 2} \cdot \dfrac{3x + 6}{x + 5}$",
                "c": r"$\dfrac{6x - 18}{x + 4} : \dfrac{3x - 9}{2x + 8}$",
                "d": r"$\dfrac{x^2 - 16}{x + 1} : \dfrac{x - 4}{3x + 3}$",
                "e": r"$\dfrac{x^2 - 6x + 9}{x + 4} \cdot \dfrac{3x + 12}{x - 3}$",
                "f": r"$\dfrac{x^2 - 6x + 9}{x + 2} : \dfrac{x - 3}{x^2 - 4}$",
                "g": r"$\dfrac{4x^2}{x - 3} \cdot \dfrac{x^2 - 9}{8x}$",
                "h": r"$\dfrac{x^2 - 16}{3x} : \dfrac{x + 4}{6x^2}$",
                "i": r"$\dfrac{x - 4}{x + 3} \cdot \dfrac{x^2 - 9}{4 - x}$",
                "j": r"$\dfrac{x^2 - 16}{3x + 6} : \dfrac{4 - x}{x + 2}$"
            },
            "q2": {
                "a": r"$\dfrac{x + 3}{x - 2} \cdot \dfrac{x^2 - 4}{x^2 - 9} : \dfrac{x + 2}{x - 3}$",
                "b": r"$\left(\dfrac{1}{x - 3} - \dfrac{1}{x + 3}\right) \cdot \dfrac{x^2 - 9}{6}$",
                "c": r"$\left(\dfrac{1}{x - 2} + \dfrac{1}{x + 2}\right) : \dfrac{2x}{x^2 - 4}$",
                "d": r"$\dfrac{x - 4}{x + 2} \cdot \dfrac{x + 3}{x - 4} \cdot \dfrac{x + 2}{x + 3}$",
                "e": r"$\left(\dfrac{x + 2}{x - 3} - \dfrac{5}{x - 3}\right) : \dfrac{x - 3}{x + 4}$",
                "f": r"$\left(\dfrac{x^2}{x - 4} - \dfrac{16}{x - 4}\right) \cdot \dfrac{1}{x + 4}$",
                "g": r"$\left(1 - \dfrac{3}{x}\right) \cdot \dfrac{x^2}{x - 3}$",
                "h": r"$\left(1 + \dfrac{4}{x}\right) : \dfrac{x + 4}{x^2}$",
                "i": r"$\left(\dfrac{1}{x} - \dfrac{1}{x + 3}\right) : \dfrac{3}{x(x + 3)}$",
                "j": r"$\left(\dfrac{x - 2}{x + 2} + 1\right) \cdot \dfrac{x + 2}{2x}$"
            }
        },
        "103": {
            "q1": {
                "a": r"$\dfrac{4x + 8}{x - 2} \cdot \dfrac{2x - 4}{x + 2}$",
                "b": r"$\dfrac{x^2 - 9}{x + 4} \cdot \dfrac{2x + 8}{x + 3}$",
                "c": r"$\dfrac{5x - 10}{x + 3} : \dfrac{x - 2}{2x + 6}$",
                "d": r"$\dfrac{x^2 - 25}{x + 3} : \dfrac{x - 5}{2x + 6}$",
                "e": r"$\dfrac{x^2 - 2x + 1}{x + 2} \cdot \dfrac{4x + 8}{x - 1}$",
                "f": r"$\dfrac{x^2 - 2x + 1}{x + 3} : \dfrac{x - 1}{x^2 - 9}$",
                "g": r"$\dfrac{5x^2}{x - 4} \cdot \dfrac{x^2 - 16}{10x}$",
                "h": r"$\dfrac{x^2 - 9}{4x} : \dfrac{x + 3}{8x^2}$",
                "i": r"$\dfrac{x - 5}{x + 1} \cdot \dfrac{x^2 - 1}{5 - x}$",
                "j": r"$\dfrac{x^2 - 25}{4x + 8} : \dfrac{5 - x}{x + 2}$"
            },
            "q2": {
                "a": r"$\dfrac{x + 4}{x - 1} \cdot \dfrac{x^2 - 1}{x^2 - 16} : \dfrac{x + 1}{x - 4}$",
                "b": r"$\left(\dfrac{1}{x - 1} - \dfrac{1}{x + 1}\right) \cdot \dfrac{x^2 - 1}{2}$",
                "c": r"$\left(\dfrac{1}{x - 3} + \dfrac{1}{x + 3}\right) : \dfrac{2x}{x^2 - 9}$",
                "d": r"$\dfrac{x - 5}{x + 1} \cdot \dfrac{x + 4}{x - 5} \cdot \dfrac{x + 1}{x + 4}$",
                "e": r"$\left(\dfrac{x + 3}{x - 1} - \dfrac{4}{x - 1}\right) : \dfrac{x - 1}{x + 2}$",
                "f": r"$\left(\dfrac{x^2}{x - 5} - \dfrac{25}{x - 5}\right) \cdot \dfrac{1}{x + 5}$",
                "g": r"$\left(1 - \dfrac{4}{x}\right) \cdot \dfrac{x^2}{x - 4}$",
                "h": r"$\left(1 + \dfrac{2}{x}\right) : \dfrac{x + 2}{x^2}$",
                "i": r"$\left(\dfrac{1}{x} - \dfrac{1}{x + 4}\right) : \dfrac{4}{x(x + 4)}$",
                "j": r"$\left(\dfrac{x - 3}{x + 3} + 1\right) \cdot \dfrac{x + 3}{2x}$"
            }
        },
        "104": {
            "q1": {
                "a": r"$\dfrac{5x + 15}{x - 1} \cdot \dfrac{2x - 2}{x + 3}$",
                "b": r"$\dfrac{x^2 - 36}{x + 1} \cdot \dfrac{3x + 3}{x + 6}$",
                "c": r"$\dfrac{8x - 16}{x + 2} : \dfrac{2x - 4}{3x + 6}$",
                "d": r"$\dfrac{x^2 - 4}{x + 5} : \dfrac{x - 2}{4x + 20}$",
                "e": r"$\dfrac{x^2 - 8x + 16}{x + 5} \cdot \dfrac{2x + 10}{x - 4}$",
                "f": r"$\dfrac{x^2 - 8x + 16}{x + 1} : \dfrac{x - 4}{x^2 - 1}$",
                "g": r"$\dfrac{2x^2}{x - 5} \cdot \dfrac{x^2 - 25}{4x}$",
                "h": r"$\dfrac{x^2 - 36}{5x} : \dfrac{x + 6}{10x^2}$",
                "i": r"$\dfrac{x - 2}{x + 4} \cdot \dfrac{x^2 - 16}{2 - x}$",
                "j": r"$\dfrac{x^2 - 4}{5x + 15} : \dfrac{2 - x}{x + 3}$"
            },
            "q2": {
                "a": r"$\dfrac{x + 5}{x - 3} \cdot \dfrac{x^2 - 9}{x^2 - 25} : \dfrac{x + 3}{x - 5}$",
                "b": r"$\left(\dfrac{1}{x - 4} - \dfrac{1}{x + 4}\right) \cdot \dfrac{x^2 - 16}{8}$",
                "c": r"$\left(\dfrac{1}{x - 5} + \dfrac{1}{x + 5}\right) : \dfrac{2x}{x^2 - 25}$",
                "d": r"$\dfrac{x - 2}{x + 3} \cdot \dfrac{x + 5}{x - 2} \cdot \dfrac{x + 3}{x + 5}$",
                "e": r"$\left(\dfrac{x + 1}{x - 4} - \dfrac{5}{x - 4}\right) : \dfrac{x - 4}{x + 5}$",
                "f": r"$\left(\dfrac{x^2}{x - 2} - \dfrac{4}{x - 2}\right) \cdot \dfrac{1}{x + 2}$",
                "g": r"$\left(1 - \dfrac{5}{x}\right) \cdot \dfrac{x^2}{x - 5}$",
                "h": r"$\left(1 + \dfrac{5}{x}\right) : \dfrac{x + 5}{x^2}$",
                "i": r"$\left(\dfrac{1}{x} - \dfrac{1}{x + 5}\right) : \dfrac{5}{x(x + 5)}$",
                "j": r"$\left(\dfrac{x - 4}{x + 4} + 1\right) \cdot \dfrac{x + 4}{2x}$"
            }
        }
    }
}

output_path = os.path.join(CUR_DIR, "data_de_co_ban.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Created {output_path} successfully!")
