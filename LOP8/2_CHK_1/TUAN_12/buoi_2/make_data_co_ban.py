# -*- coding: utf-8 -*-
import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

data = {
    "base_filename": "Phieu_Ren_Luyen_Co_Ban_Tuan_12_Buoi_02",
    "title_p1": "PHIẾU RÈN LUYỆN TOÁN 8 - TUẦN 12 - BUỔI 02",
    "subtitle_p1": "CHUYÊN ĐỀ: CỘNG TRỪ PHÂN THỨC CÙNG MẪU / MẪU ĐỐI NHAU & TÌM X",
    "title_p2": "TOÁN 8 - TUẦN 12 - BUỔI 02 (RÈN LUYỆN KỸ NĂNG TÌM X)",
    "codes": {
        "101": {
            "q1": {
                "a": "$\\dfrac{2x - 3}{x + 1} + \\dfrac{x + 4}{x + 1}$",
                "b": "$\\dfrac{3x + 5}{x + 2} + \\dfrac{x - 1}{x + 2}$",
                "c": "$\\dfrac{x^2 + 1}{x - 1} - \\dfrac{2x}{x - 1}$",
                "d": "$\\dfrac{x^2 + 9}{x - 3} - \\dfrac{6x}{x - 3}$",
                "e": "$\\dfrac{3x + 1}{x - 2} + \\dfrac{x + 5}{2 - x}$",
                "f": "$\\dfrac{4x - 1}{x - 3} + \\dfrac{x + 8}{3 - x}$",
                "g": "$\\dfrac{x^2}{x - 3} + \\dfrac{9}{3 - x}$",
                "h": "$\\dfrac{x^2}{x - 4} + \\dfrac{16}{4 - x}$",
                "i": "$\\dfrac{2x - 7}{x - 4} - \\dfrac{x - 3}{4 - x}$",
                "j": "$\\dfrac{x^2 + 3}{x - 3} + \\dfrac{6x - 6}{3 - x}$"
            },
            "q2": {
                "a": "$(x - 3)(2x - 8) = 0$",
                "b": "$(x + 2)(3x - 9) = 0$",
                "c": "$(2x - 1)^2 - 25 = 0$",
                "d": "$(2x + 3)^2 - 49 = 0$",
                "e": "$x^2 - 4x = 0$",
                "f": "$x(x - 5) + 2(x - 5) = 0$",
                "g": "$\\dfrac{3x + 1}{x - 2} = 4$",
                "h": "$\\dfrac{2x - 5}{x + 1} = 1$",
                "i": "$\\dfrac{x + 3}{x - 2} = 2$",
                "j": "x^2 - 6x + 9 = 0"
            }
        },
        "102": {
            "q1": {
                "a": "$\\dfrac{3x - 2}{x + 1} + \\dfrac{x + 6}{x + 1}$",
                "b": "$\\dfrac{4x + 3}{x + 2} + \\dfrac{x - 1}{x + 2}$",
                "c": "$\\dfrac{x^2 + 4}{x - 2} - \\dfrac{4x}{x - 2}$",
                "d": "$\\dfrac{x^2 + 16}{x - 4} - \\dfrac{8x}{x - 4}$",
                "e": "$\\dfrac{4x + 2}{x - 3} + \\dfrac{x + 11}{3 - x}$",
                "f": "$\\dfrac{5x - 2}{x - 2} + \\dfrac{x + 6}{2 - x}$",
                "g": "$\\dfrac{x^2}{x - 4} + \\dfrac{16}{4 - x}$",
                "h": "$\\dfrac{x^2}{x - 5} + \\dfrac{25}{5 - x}$",
                "i": "$\\dfrac{3x - 8}{x - 5} - \\dfrac{x - 2}{5 - x}$",
                "j": "$\\dfrac{x^2 + 5}{x - 2} + \\dfrac{4x + 1}{2 - x}$"
            },
            "q2": {
                "a": "$(x - 4)(2x - 6) = 0$",
                "b": "$(x + 3)(3x - 12) = 0$",
                "c": "$(2x - 3)^2 - 49 = 0$",
                "d": "$(2x + 1)^2 - 25 = 0$",
                "e": "$x^2 - 5x = 0$",
                "f": "$x(x - 4) + 3(x - 4) = 0$",
                "g": "$\\dfrac{2x + 5}{x - 1} = 3$",
                "h": "$\\dfrac{3x - 7}{x + 2} = 2$",
                "i": "$\\dfrac{x + 5}{x - 1} = 3$",
                "j": "x^2 - 8x + 16 = 0"
            }
        },
        "103": {
            "q1": {
                "a": "$\\dfrac{4x - 1}{x + 2} + \\dfrac{x + 11}{x + 2}$",
                "b": "$\\dfrac{2x + 7}{x + 3} + \\dfrac{x - 1}{x + 3}$",
                "c": "$\\dfrac{x^2 + 9}{x - 3} - \\dfrac{6x}{x - 3}$",
                "d": "$\\dfrac{x^2 + 25}{x - 5} - \\dfrac{10x}{x - 5}$",
                "e": "$\\dfrac{5x + 3}{x - 2} + \\dfrac{x + 11}{2 - x}$",
                "f": "$\\dfrac{4x - 3}{x - 4} + \\dfrac{x + 9}{4 - x}$",
                "g": "$\\dfrac{x^2}{x - 5} + \\dfrac{25}{5 - x}$",
                "h": "$\\dfrac{x^2}{x - 2} + \\dfrac{4}{2 - x}$",
                "i": "$\\dfrac{3x - 5}{x - 2} - \\dfrac{x - 1}{2 - x}$",
                "j": "$\\dfrac{x^2 + 8}{x - 4} + \\dfrac{8x - 8}{4 - x}$"
            },
            "q2": {
                "a": "$(x - 5)(3x - 9) = 0$",
                "b": "$(x + 4)(2x - 8) = 0$",
                "c": "$(2x - 1)^2 - 9 = 0$",
                "d": "$(2x + 5)^2 - 81 = 0$",
                "e": "$x^2 - 6x = 0$",
                "f": "$x(x - 6) + 2(x - 6) = 0$",
                "g": "$\\dfrac{4x + 1}{x - 3} = 5$",
                "h": "$\\dfrac{2x - 3}{x + 2} = 1$",
                "i": "$\\dfrac{x + 4}{x - 3} = 2$",
                "j": "x^2 - 10x + 25 = 0"
            }
        },
        "104": {
            "q1": {
                "a": "$\\dfrac{5x - 3}{x + 1} + \\dfrac{x + 9}{x + 1}$",
                "b": "$\\dfrac{3x + 8}{x + 3} + \\dfrac{x + 1}{x + 3}$",
                "c": "$\\dfrac{x^2 + 16}{x - 4} - \\dfrac{8x}{x - 4}$",
                "d": "$\\dfrac{x^2 + 36}{x - 6} - \\dfrac{12x}{x - 6}$",
                "e": "$\\dfrac{6x + 4}{x - 3} + \\dfrac{x + 19}{3 - x}$",
                "f": "$\\dfrac{5x - 4}{x - 3} + \\dfrac{x + 8}{3 - x}$",
                "g": "$\\dfrac{x^2}{x - 2} + \\dfrac{4}{2 - x}$",
                "h": "$\\dfrac{x^2}{x - 3} + \\dfrac{9}{3 - x}$",
                "i": "$\\dfrac{4x - 9}{x - 3} - \\dfrac{x - 3}{3 - x}$",
                "j": "$\\dfrac{x^2 + 10}{x - 5} + \\dfrac{10x - 15}{5 - x}$"
            },
            "q2": {
                "a": "$(x - 2)(3x - 12) = 0$",
                "b": "$(x + 5)(2x - 10) = 0$",
                "c": "$(2x - 5)^2 - 9 = 0$",
                "d": "$(2x + 7)^2 - 25 = 0$",
                "e": "$x^2 - 7x = 0$",
                "f": "$x(x - 3) + 4(x - 3) = 0$",
                "g": "$\\dfrac{3x + 4}{x - 2} = 5$",
                "h": "$\\dfrac{4x - 5}{x + 3} = 3$",
                "i": "$\\dfrac{x + 7}{x - 2} = 4$",
                "j": "x^2 - 4x + 4 = 0"
            }
        }
    }
}

if __name__ == '__main__':
    out_path = os.path.join(CUR_DIR, 'data_de_co_ban.json')
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print('Successfully generated data_de_co_ban.json')
