import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

data = {
    "title_p1": "PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 9 - TUẦN 13 - BUỔI 02",
    "title_p2": "TOÁN 9 - TUẦN 13 - BUỔI 02",
    "base_filename": "Phieu_Kiem_Tra_Tuan_13_Buoi_02",
    "codes": {
        "101": {
            "short": [
                ["Cho $(O; 5\\text{ cm})$, khoảng cách từ $O$ đến đường thẳng $d$ là $3\\text{ cm}$. Số điểm chung là:", "2"],
                ["Từ $A$ kẻ tiếp tuyến $AB, AC$ với $(O; 6\\text{ cm}), OA = 10\\text{ cm}$. Độ dài dây $BC = $", "9{,}6\\text{ cm}"],
                ["Cho $(O; 12\\text{ cm})$, cung tròn có số đo $45^\\circ$. Độ dài cung tròn là:", "3\\pi\\text{ cm}"],
                ["Cho $(O; 6\\text{ cm})$, hình quạt tròn ứng với cung $120^\\circ$ có diện tích là:", "12\\pi\\text{ cm}^2"],
                ["Cho $(O; 17\\text{ cm})$, dây $AB = 30\\text{ cm}$. Khoảng cách từ $O$ đến dây $AB$ là:", "8\\text{ cm}"],
                ["Điều kiện xác định của biểu thức $\\sqrt{2x - 6}$ là:", "x \\ge 3"],
                ["Rút gọn biểu thức $\\dfrac{2}{\\sqrt{3} - 1} = $", "\\sqrt{3} + 1"],
                ["Giá trị của biểu thức $\\sqrt{(5 - 2\\sqrt{6})^2} = $", "5 - 2\\sqrt{6}"],
                ["Tính giá trị biểu thức: $\\sqrt{18} - \\sqrt{8} + \\sqrt{50} = $", "6\\sqrt{2}"],
                ["Hệ phương trình $\\begin{cases} 3x - 2y = 4 \\\\ 2x + y = 5 \\end{cases}$ có nghiệm $(x; y)$ là:", "(2; 1)"]
            ],
            "c11": [
                [
                    "a) (1,25 điểm)",
                    "Giải hệ phương trình:\\par $\\begin{cases} 3x + 2y = 7 \\\\ 2x - 3y = -4 \\end{cases}$"
                ],
                [
                    "b) (1,25 điểm)",
                    "Cho biểu thức $P = \\left(\\dfrac{1}{\\sqrt{x} - 2} - \\dfrac{1}{\\sqrt{x} + 2}\\right) : \\dfrac{4}{x - 4}$ với $x \\ge 0, x \\ne 4$.\\par Rút gọn biểu thức $P$."
                ]
            ],
            "c12": "Hai người đi xe máy khởi hành cùng một lúc từ hai địa điểm $A$ và $B$ cách nhau $90\\text{ km}$, đi ngược chiều nhau và gặp nhau sau $1{,}5$ giờ ($1$ giờ $30$ phút). Tìm vận tốc của mỗi người, biết rằng vận tốc người đi từ $A$ lớn hơn vận tốc người đi từ $B$ là $10\\text{ km/h}$.",
            "c13": {
                "gt": "Cho đường tròn $(O; R)$ và điểm $A$ nằm bên ngoài đường tròn. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ với đường tròn $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$.",
                "a": "\\textbf{a) (1,25 điểm)} Chứng minh bốn điểm $A, B, O, C$ cùng thuộc một đường tròn.",
                "b": "\\textbf{b) (1,25 điểm)} Chứng minh $OA \\perp BC$ tại $H$. Kẻ đường kính $BD$ của đường tròn $(O)$, chứng minh $CD \\parallel OA$."
            }
        },
        "102": {
            "short": [
                ["Cho $(O; 4\\text{ cm})$, khoảng cách từ $O$ đến đường thẳng $d$ là $5\\text{ cm}$. Số điểm chung là:", "0"],
                ["Từ $A$ kẻ tiếp tuyến $AB, AC$ với $(O; 3\\text{ cm}), OA = 5\\text{ cm}$. Độ dài dây $BC = $", "4{,}8\\text{ cm}"],
                ["Cho $(O; 15\\text{ cm})$, cung tròn có số đo $36^\\circ$. Độ dài cung tròn là:", "3\\pi\\text{ cm}"],
                ["Cho $(O; 8\\text{ cm})$, hình quạt tròn ứng với cung $90^\\circ$ có diện tích là:", "16\\pi\\text{ cm}^2"],
                ["Cho $(O; 10\\text{ cm})$, khoảng cách từ $O$ đến dây $AB$ là $8\\text{ cm}$. Độ dài $AB = $", "12\\text{ cm}"],
                ["Điều kiện xác định của biểu thức $\\sqrt{3x - 12}$ là:", "x \\ge 4"],
                ["Rút gọn biểu thức $\\dfrac{2}{\\sqrt{5} - \\sqrt{3}} = $", "\\sqrt{5} + \\sqrt{3}"],
                ["Giá trị của biểu thức $\\sqrt{(4 - 3\\sqrt{2})^2} = $", "3\\sqrt{2} - 4"],
                ["Tính giá trị biểu thức: $\\sqrt{27} - \\sqrt{12} + \\sqrt{75} = $", "6\\sqrt{3}"],
                ["Hệ phương trình $\\begin{cases} 2x - 3y = 1 \\\\ x + 2y = 4 \\end{cases}$ có nghiệm $(x; y)$ là:", "(2; 1)"]
            ],
            "c11": [
                [
                    "a) (1,25 điểm)",
                    "Giải hệ phương trình:\\par $\\begin{cases} 2x + 3y = 8 \\\\ 3x - 2y = -1 \\end{cases}$"
                ],
                [
                    "b) (1,25 điểm)",
                    "Cho biểu thức $P = \\left(\\dfrac{1}{\\sqrt{x} - 3} - \\dfrac{1}{\\sqrt{x} + 3}\\right) : \\dfrac{6}{x - 9}$ với $x \\ge 0, x \\ne 9$.\\par Rút gọn biểu thức $P$."
                ]
            ],
            "c12": "Hai người đi xe máy khởi hành cùng một lúc từ hai địa điểm $A$ và $B$ cách nhau $120\\text{ km}$, đi ngược chiều nhau và gặp nhau sau $1{,}5$ giờ ($1$ giờ $30$ phút). Tìm vận tốc của mỗi người, biết rằng vận tốc người đi từ $A$ lớn hơn vận tốc người đi từ $B$ là $12\\text{ km/h}$.",
            "c13": {
                "gt": "Cho đường tròn $(O; R)$ và điểm $A$ nằm bên ngoài đường tròn. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ với đường tròn $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$.",
                "a": "\\textbf{a) (1,25 điểm)} Chứng minh bốn điểm $A, B, O, C$ cùng thuộc một đường tròn.",
                "b": "\\textbf{b) (1,25 điểm)} Chứng minh $OA \\perp BC$ tại $H$. Kẻ đường kính $BD$ của đường tròn $(O)$, chứng minh $CD \\parallel OA$."
            }
        },
        "103": {
            "short": [
                ["Cho $(O; 6\\text{ cm})$, khoảng cách từ $O$ đến đường thẳng $d$ là $6\\text{ cm}$. Số điểm chung là:", "1"],
                ["Từ $A$ kẻ tiếp tuyến $AB, AC$ với $(O; 12\\text{ cm}), OA = 15\\text{ cm}$. Độ dài dây $BC = $", "14{,}4\\text{ cm}"],
                ["Cho $(O; 9\\text{ cm})$, cung tròn có số đo $60^\\circ$. Độ dài cung tròn là:", "3\\pi\\text{ cm}"],
                ["Cho $(O; 9\\text{ cm})$, hình quạt tròn ứng với cung $80^\\circ$ có diện tích là:", "18\\pi\\text{ cm}^2"],
                ["Cho $(O; 13\\text{ cm})$, khoảng cách từ $O$ đến dây $AB$ là $5\\text{ cm}$. Độ dài $AB = $", "24\\text{ cm}"],
                ["Điều kiện xác định của biểu thức $\\sqrt{4x - 10}$ là:", "x \\ge 2{,}5"],
                ["Rút gọn biểu thức $\\dfrac{3}{\\sqrt{7} - 2} = $", "\\sqrt{7} + 2"],
                ["Giá trị của biểu thức $\\sqrt{(6 - 2\\sqrt{10})^2} = $", "2\\sqrt{10} - 6"],
                ["Tính giá trị biểu thức: $\\sqrt{20} - \\sqrt{45} + \\sqrt{80} = $", "3\\sqrt{5}"],
                ["Hệ phương trình $\\begin{cases} 4x - y = 7 \\\\ 2x + 3y = 7 \\end{cases}$ có nghiệm $(x; y)$ là:", "(2; 1)"]
            ],
            "c11": [
                [
                    "a) (1,25 điểm)",
                    "Giải hệ phương trình:\\par $\\begin{cases} 4x + 3y = 10 \\\\ 3x - y = 1 \\end{cases}$"
                ],
                [
                    "b) (1,25 điểm)",
                    "Cho biểu thức $P = \\left(\\dfrac{1}{\\sqrt{x} - 1} - \\dfrac{1}{\\sqrt{x} + 1}\\right) : \\dfrac{2}{x - 1}$ với $x \\ge 0, x \\ne 1$.\\par Rút gọn biểu thức $P$."
                ]
            ],
            "c12": "Hai người đi xe máy khởi hành cùng một lúc từ hai địa điểm $A$ và $B$ cách nhau $100\\text{ km}$, đi ngược chiều nhau và gặp nhau sau $1$ giờ $15$ phút ($1{,}25$ giờ). Tìm vận tốc của mỗi người, biết rằng vận tốc người đi từ $A$ lớn hơn vận tốc người đi từ $B$ là $10\\text{ km/h}$.",
            "c13": {
                "gt": "Cho đường tròn $(O; R)$ và điểm $A$ nằm bên ngoài đường tròn. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ với đường tròn $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$.",
                "a": "\\textbf{a) (1,25 điểm)} Chứng minh bốn điểm $A, B, O, C$ cùng thuộc một đường tròn.",
                "b": "\\textbf{b) (1,25 điểm)} Chứng minh $OA \\perp BC$ tại $H$. Kẻ đường kính $BD$ của đường tròn $(O)$, chứng minh $CD \\parallel OA$."
            }
        },
        "104": {
            "short": [
                ["Cho $(O; 7\\text{ cm})$, khoảng cách từ $O$ đến đường thẳng $d$ là $4\\text{ cm}$. Số điểm chung là:", "2"],
                ["Từ $A$ kẻ tiếp tuyến $AB, AC$ với $(O; 15\\text{ cm}), OA = 25\\text{ cm}$. Độ dài dây $BC = $", "24\\text{ cm}"],
                ["Cho $(O; 18\\text{ cm})$, cung tròn có số đo $30^\\circ$. Độ dài cung tròn là:", "3\\pi\\text{ cm}"],
                ["Cho $(O; 10\\text{ cm})$, hình quạt tròn ứng với cung $72^\\circ$ có diện tích là:", "20\\pi\\text{ cm}^2"],
                ["Cho $(O; 25\\text{ cm})$, dây $AB = 48\\text{ cm}$. Khoảng cách từ $O$ đến dây $AB$ là:", "7\\text{ cm}"],
                ["Điều kiện xác định của biểu thức $\\sqrt{5x - 15}$ là:", "x \\ge 3"],
                ["Rút gọn biểu thức $\\dfrac{4}{\\sqrt{5} - 1} = $", "\\sqrt{5} + 1"],
                ["Giá trị của biểu thức $\\sqrt{(7 - 4\\sqrt{3})^2} = $", "7 - 4\\sqrt{3}"],
                ["Tính giá trị biểu thức: $\\sqrt{28} - \\sqrt{63} + \\sqrt{112} = $", "3\\sqrt{7}"],
                ["Hệ phương trình $\\begin{cases} 3x + 2y = 8 \\\\ x - 2y = 0 \\end{cases}$ có nghiệm $(x; y)$ là:", "(2; 1)"]
            ],
            "c11": [
                [
                    "a) (1,25 điểm)",
                    "Giải hệ phương trình:\\par $\\begin{cases} 2x + 5y = 12 \\\\ 3x - y = 1 \\end{cases}$"
                ],
                [
                    "b) (1,25 điểm)",
                    "Cho biểu thức $P = \\left(\\dfrac{1}{\\sqrt{x} - 4} - \\dfrac{1}{\\sqrt{x} + 4}\\right) : \\dfrac{8}{x - 16}$ với $x \\ge 0, x \\ne 16$.\\par Rút gọn biểu thức $P$."
                ]
            ],
            "c12": "Hai người đi xe máy khởi hành cùng một lúc từ hai địa điểm $A$ và $B$ cách nhau $150\\text{ km}$, đi ngược chiều nhau và gặp nhau sau $2$ giờ. Tìm vận tốc của mỗi người, biết rằng vận tốc người đi từ $A$ lớn hơn vận tốc người đi từ $B$ là $15\\text{ km/h}$.",
            "c13": {
                "gt": "Cho đường tròn $(O; R)$ và điểm $A$ nằm bên ngoài đường tròn. Từ $A$ kẻ hai tiếp tuyến $AB, AC$ với đường tròn $(O)$ ($B, C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$.",
                "a": "\\textbf{a) (1,25 điểm)} Chứng minh bốn điểm $A, B, O, C$ cùng thuộc một đường tròn.",
                "b": "\\textbf{b) (1,25 điểm)} Chứng minh $OA \\perp BC$ tại $H$. Kẻ đường kính $BD$ của đường tròn $(O)$, chứng minh $CD \\parallel OA$."
            }
        }
    }
}

output_path = os.path.join(CUR_DIR, "data_de.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Created {output_path} successfully!")
