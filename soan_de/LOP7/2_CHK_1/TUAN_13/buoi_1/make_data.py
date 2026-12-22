import json
import os

CUR_DIR = os.path.dirname(os.path.abspath(__file__))

def create_data():
    data = {
        "base_filename": "Phieu_Kiem_Tra_Tuan_13_Buoi_01",
        "title_p1": "PHIẾU KIỂM TRA ĐỊNH KỲ TOÁN 7 - TUẦN 13 - BUỔI 01",
        "title_p2": "TOÁN 7 - TUẦN 13 - BUỔI 01",
        "codes": {
            "101": {
                "short": [
                    (r"Dữ liệu nào là định tính: Điểm thi, Chiều cao, Giới tính, Tuổi?", r"Giới tính"),
                    (r"Dữ liệu nào là định lượng: Màu mắt, Quê quán, Chiều cao, Tên hoa?", r"Chiều cao"),
                    (r"Dãy điểm thi Toán: $7; 8; 12; 9$. Điểm số không hợp lí là:", r"12"),
                    (r"Đại lượng là số liệu rời rạc: Số HS vắng, Dài bàn, Cân nặng, Thời gian?", r"Số HS vắng"),
                    (r"Trong dãy điểm: $8, 9, 8, 7, 8, 10, 8$, tần số của điểm $8$ là:", r"4"),
                    (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 70^\circ$. Số đo góc $B$ là:", r"55^\circ"),
                    (r"Tính giá trị của biểu thức căn bậc hai: $\sqrt{\dfrac{49}{81}} =$", r"\dfrac{7}{9}"),
                    (r"Tính giá trị của biểu thức: $|-3{,}5| + |1{,}5| =$", r"5"),
                    (r"Tính giá trị của biểu thức lũy thừa: $\left(-\dfrac{2}{3}\right)^3 =$", r"-\dfrac{8}{27}"),
                    (r"Tìm số hữu tỉ $x$ từ tỉ lệ thức $\dfrac{x}{6} = \dfrac{5}{3}$. Kết quả là:", r"10")
                ],
                "q11": {
                    "a": r"\dfrac{4}{9} - \left(-\dfrac{5}{7}\right) - \dfrac{13}{9} + \dfrac{2}{7}",
                    "b": r"\dfrac{8}{15} \cdot \left(-\dfrac{7}{12}\right) + \dfrac{8}{15} \cdot \left(-\dfrac{5}{12}\right)",
                    "c": r"\sqrt{\dfrac{121}{16}} - \left(-\dfrac{1}{2}\right)^2 : \dfrac{1}{8}",
                    "d": r"\dfrac{5}{6} - \left[\dfrac{1}{4} - \left(\dfrac{2}{3} - \dfrac{5}{12}\right)\right]",
                    "e": r"|-2{,}5| \cdot \dfrac{2}{5} - \sqrt{0{,}36} + 1{,}2",
                    "f": r"\dfrac{4^3 \cdot 9^2}{2^5 \cdot 3^3}"
                },
                "q12": {
                    "a": r"x - \dfrac{3}{4} = -\dfrac{1}{6}",
                    "b": r"\dfrac{2}{3}x + \dfrac{1}{2} = -\dfrac{5}{6}",
                    "c": r"\left|x - \dfrac{1}{3}\right| = \dfrac{2}{3}",
                    "d": r"\left(x + \dfrac{1}{2}\right)^2 = \dfrac{9}{16}"
                },
                "q13": {
                    "de": r"Cho tam giác $ABC$ cân tại $A$ ($\widehat{A} < 90^\circ$). Gọi $D$ là trung điểm của cạnh đáy $BC$.",
                    "a": r"Chứng minh $\triangle ABD = \triangle ACD$, từ đó suy ra $AD \perp BC$.",
                    "b": r"Từ $D$ kẻ $DE \perp AB$ ($E \in AB$) và $DF \perp AC$ ($F \in AC$). Chứng minh $DE = DF$ và $\triangle DEF$ cân."
                },
                "q14": {
                    "de": r"Tìm giá trị lớn nhất của biểu thức: $A = \dfrac{12}{|x - 3| + 4}$ với $x \in \mathbb{R}$."
                }
            },
            "102": {
                "short": [
                    (r"Dữ liệu nào là định tính: Cân nặng, Xếp loại hạnh kiểm, Số anh em?", r"Hạnh kiểm"),
                    (r"Dữ liệu nào là định lượng: Cỡ giày, Độ yêu thích, Nhóm máu, Quốc tịch?", r"Cỡ giày"),
                    (r"Dãy chiều cao (cm): $150; 155; 350; 160$. Số không hợp lí là:", r"350"),
                    (r"Đại lượng là số liệu rời rạc: Số bàn thắng, Chiều cao cây, Nhiệt độ?", r"Số bàn thắng"),
                    (r"Trong dãy cỡ áo: $M, S, L, M, M, XL$, tần số của cỡ $M$ là:", r"3"),
                    (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 50^\circ$. Số đo góc $B$ là:", r"65^\circ"),
                    (r"Tính giá trị của biểu thức căn bậc hai: $\sqrt{\dfrac{36}{121}} =$", r"\dfrac{6}{11}"),
                    (r"Tính giá trị của biểu thức: $|-4{,}2| - |1{,}2| =$", r"3"),
                    (r"Tính giá trị của biểu thức lũy thừa: $\left(-\dfrac{1}{2}\right)^4 =$", r"\dfrac{1}{16}"),
                    (r"Tìm số hữu tỉ $x$ từ tỉ lệ thức $\dfrac{x}{8} = \dfrac{3}{4}$. Kết quả là:", r"6")
                ],
                "q11": {
                    "a": r"\dfrac{5}{8} - \left(-\dfrac{3}{5}\right) - \dfrac{13}{8} + \dfrac{2}{5}",
                    "b": r"\dfrac{9}{17} \cdot \left(-\dfrac{11}{14}\right) + \dfrac{9}{17} \cdot \left(-\dfrac{3}{14}\right)",
                    "c": r"\sqrt{\dfrac{169}{25}} - \left(-\dfrac{1}{3}\right)^2 : \dfrac{1}{18}",
                    "d": r"\dfrac{7}{8} - \left[\dfrac{1}{3} - \left(\dfrac{3}{4} - \dfrac{5}{12}\right)\right]",
                    "e": r"|-1{,}5| \cdot \dfrac{4}{3} - \sqrt{0{,}49} + 1{,}5",
                    "f": r"\dfrac{8^2 \cdot 27^2}{2^5 \cdot 3^5}"
                },
                "q12": {
                    "a": r"x - \dfrac{2}{3} = -\dfrac{1}{4}",
                    "b": r"\dfrac{3}{4}x + \dfrac{1}{3} = -\dfrac{5}{12}",
                    "c": r"\left|x - \dfrac{1}{2}\right| = \dfrac{3}{4}",
                    "d": r"\left(x + \dfrac{1}{3}\right)^2 = \dfrac{4}{9}"
                },
                "q13": {
                    "de": r"Cho tam giác $MNP$ cân tại $M$ ($\widehat{M} < 90^\circ$). Gọi $I$ là trung điểm của cạnh đáy $NP$.",
                    "a": r"Chứng minh $\triangle MNI = \triangle MPI$, từ đó suy ra $MI \perp NP$.",
                    "b": r"Từ $I$ kẻ $IE \perp MN$ ($E \in MN$) và $IF \perp MP$ ($F \in MP$). Chứng minh $IE = IF$ và $\triangle IEF$ cân."
                },
                "q14": {
                    "de": r"Tìm giá trị lớn nhất của biểu thức: $B = \dfrac{15}{|x - 2| + 5}$ với $x \in \mathbb{R}$."
                }
            },
            "103": {
                "short": [
                    (r"Dữ liệu nào là định tính: Số áo thi đấu, Môn học thích, Quãng đường?", r"Môn học thích"),
                    (r"Dữ liệu nào là định lượng: Đánh giá tốt/xấu, Thời gian chạy, Tên trường?", r"Thời gian chạy"),
                    (r"Dãy số con trong gia đình: $1; 2; -3; 3$. Số không hợp lí là:", r"-3"),
                    (r"Đại lượng là số liệu rời rạc: Số quyển sách, Quãng đường, Vận tốc gió?", r"Số quyển sách"),
                    (r"Trong dãy số: $5, 6, 7, 5, 5, 8, 5$, tần số của số $5$ là:", r"4"),
                    (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 80^\circ$. Số đo góc $B$ là:", r"50^\circ"),
                    (r"Tính giá trị của biểu thức căn bậc hai: $\sqrt{\dfrac{64}{25}} =$", r"\dfrac{8}{5}"),
                    (r"Tính giá trị của biểu thức: $|-2{,}8| + |3{,}2| =$", r"6"),
                    (r"Tính giá trị của biểu thức lũy thừa: $\left(-\dfrac{3}{2}\right)^3 =$", r"-\dfrac{27}{8}"),
                    (r"Tìm số hữu tỉ $x$ từ tỉ lệ thức $\dfrac{x}{9} = \dfrac{2}{3}$. Kết quả là:", r"6")
                ],
                "q11": {
                    "a": r"\dfrac{7}{11} - \left(-\dfrac{4}{9}\right) - \dfrac{18}{11} + \dfrac{5}{9}",
                    "b": r"\dfrac{6}{13} \cdot \left(-\dfrac{9}{16}\right) + \dfrac{6}{13} \cdot \left(-\dfrac{7}{16}\right)",
                    "c": r"\sqrt{\dfrac{81}{4}} - \left(-\dfrac{1}{2}\right)^3 : \left(-\dfrac{1}{16}\right)",
                    "d": r"\dfrac{4}{5} - \left[\dfrac{1}{2} - \left(\dfrac{5}{6} - \dfrac{1}{3}\right)\right]",
                    "e": r"|-3{,}5| \cdot \dfrac{2}{7} - \sqrt{0{,}64} + 1{,}4",
                    "f": r"\dfrac{16^2 \cdot 3^5}{2^7 \cdot 9^2}"
                },
                "q12": {
                    "a": r"x - \dfrac{5}{6} = -\dfrac{1}{4}",
                    "b": r"\dfrac{3}{5}x + \dfrac{1}{4} = -\dfrac{7}{20}",
                    "c": r"\left|x - \dfrac{2}{5}\right| = \dfrac{3}{5}",
                    "d": r"\left(x + \dfrac{1}{4}\right)^2 = \dfrac{25}{16}"
                },
                "q13": {
                    "de": r"Cho tam giác $DEF$ cân tại $D$ ($\widehat{D} < 90^\circ$). Gọi $K$ là trung điểm của cạnh đáy $EF$.",
                    "a": r"Chứng minh $\triangle DEK = \triangle DFK$, từ đó suy ra $DK \perp EF$.",
                    "b": r"Từ $K$ kẻ $KP \perp DE$ ($P \in DE$) và $KQ \perp DF$ ($Q \in DF$). Chứng minh $KP = KQ$ và $\triangle KPQ$ cân."
                },
                "q14": {
                    "de": r"Tìm giá trị lớn nhất của biểu thức: $C = \dfrac{18}{|x - 5| + 6}$ với $x \in \mathbb{R}$."
                }
            },
            "104": {
                "short": [
                    (r"Dữ liệu nào là định tính: Số xe máy, Tên quận huyện, Điểm trung bình?", r"Tên quận huyện"),
                    (r"Dữ liệu nào là định lượng: Nơi sinh, Khối lượng hàng, Sở thích, Màu áo?", r"Khối lượng hàng"),
                    (r"Dãy tỉ lệ phần trăm: $30\%; 40\%; 50\%$. Tổng tỉ lệ không hợp lí vì:", r"120\%"),
                    (r"Đại lượng là số liệu rời rạc: Số điện thoại bán được, Khối lượng quả?", r"Số ĐT bán được"),
                    (r"Trong dãy xếp loại: $Đ, Đ, KĐ, Đ, Đ$, số học sinh Đạt ($Đ$) là:", r"4"),
                    (r"$\triangle ABC$ cân tại $A$ có $\widehat{A} = 40^\circ$. Số đo góc $B$ là:", r"70^\circ"),
                    (r"Tính giá trị của biểu thức căn bậc hai: $\sqrt{\dfrac{100}{49}} =$", r"\dfrac{10}{7}"),
                    (r"Tính giá trị của biểu thức: $|-5{,}6| - |2{,}6| =$", r"3"),
                    (r"Tính giá trị của biểu thức lũy thừa: $\left(-\dfrac{1}{3}\right)^4 =$", r"\dfrac{1}{81}"),
                    (r"Tìm số hữu tỉ $x$ từ tỉ lệ thức $\dfrac{x}{12} = \dfrac{5}{4}$. Kết quả là:", r"15")
                ],
                "q11": {
                    "a": r"\dfrac{3}{7} - \left(-\dfrac{5}{8}\right) - \dfrac{10}{7} + \dfrac{3}{8}",
                    "b": r"\dfrac{7}{19} \cdot \left(-\dfrac{13}{18}\right) + \dfrac{7}{19} \cdot \left(-\dfrac{5}{18}\right)",
                    "c": r"\sqrt{\dfrac{144}{49}} - \left(-\dfrac{1}{4}\right)^2 : \dfrac{1}{32}",
                    "d": r"\dfrac{5}{9} - \left[\dfrac{1}{6} - \left(\dfrac{2}{3} - \dfrac{1}{2}\right)\right]",
                    "e": r"|-2{,}4| \cdot \dfrac{5}{6} - \sqrt{0{,}81} + 1{,}1",
                    "f": r"\dfrac{6^3 \cdot 2^2}{3^2 \cdot 4^2}"
                },
                "q12": {
                    "a": r"x - \dfrac{3}{5} = -\dfrac{1}{2}",
                    "b": r"\dfrac{4}{5}x + \dfrac{1}{2} = -\dfrac{3}{10}",
                    "c": r"\left|x - \dfrac{1}{4}\right| = \dfrac{3}{4}",
                    "d": r"\left(x + \dfrac{1}{2}\right)^2 = \dfrac{1}{4}"
                },
                "q13": {
                    "de": r"Cho tam giác $HIK$ cân tại $H$ ($\widehat{H} < 90^\circ$). Gọi $M$ là trung điểm của cạnh đáy $IK$.",
                    "a": r"Chứng minh $\triangle HIM = \triangle HKM$, từ đó suy ra $HM \perp IK$.",
                    "b": r"Từ $M$ kẻ $ME \perp HI$ ($E \in HI$) và $MF \perp HK$ ($F \in HK$). Chứng minh $ME = MF$ và $\triangle MEF$ cân."
                },
                "q14": {
                    "de": r"Tìm giá trị lớn nhất của biểu thức: $D = \dfrac{20}{|x - 4| + 5}$ với $x \in \mathbb{R}$."
                }
            }
        }
    }
    
    json_path = os.path.join(CUR_DIR, "data_de.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("Created data_de.json successfully!")

if __name__ == "__main__":
    create_data()
