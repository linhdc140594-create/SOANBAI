# -*- coding: utf-8 -*-
"""
Script sinh Phiếu bài tập cuối tuần Toán 4 - TUAN_13 với 7 Mã đề (401 -> 407).
Chủ đề: Tìm hai số khi biết tổng và hiệu của hai số đó -- Luyện tập chung
Bài 4 và Bài 5: Chuẩn hóa theo chương trình Học kì 1 Lớp 4 (GDPT 2018), 100% số tự nhiên, không số thập phân.
Đã cập nhật theo yêu cầu:
- Đa dạng hóa đáp án trắc nghiệm (phân bố đều 3A, 3B, 3C, 3D cho mỗi mã đề).
- Bài 1 (Đặt tính rồi tính): 8 ý (2 cộng, 2 trừ, 2 nhân, 2 chia).
- Bài 2 (Tìm x): 6 ý chia làm 3 cột.
- Bài 3 (Đổi đơn vị đo): 12 ý chia làm 3 cột (khối lượng, diện tích, thời gian).
Mỗi mã đề đúng 2 trang A4 in 2 mặt (Tổng 14 trang/file PDF).
"""

import os
import sys
from shared_template import render_tex, render_markdown_answers, compile_and_verify

WEEK_NUM = 13
WEEK_TITLE = 'Tìm hai số khi biết tổng và hiệu của hai số đó -- Luyện tập chung'

TOPICS = [
    'Công thức tìm số lớn khi biết tổng và hiệu',
    'Công thức tìm số bé khi biết tổng và hiệu',
    'Tính nhẩm tìm hai số khi biết tổng và hiệu cơ bản',
    'Đổi đơn vị đo khối lượng ($tấn, tạ, yến \\leftrightarrow kg$)',
    'Đổi đơn vị đo diện tích ($m^2, dm^2 \\leftrightarrow dm^2$)',
    'Đổi đơn vị đo thời gian ($thế kỉ, năm, phút, giây$)',
    'Tìm hai số chẵn/lẻ liên tiếp khi biết tổng (hiệu ẩn là 2)',
    'Dạng toán tổng - hiệu về tuổi tác (bố và con, mẹ và con)',
    'Dạng toán tổng - hiệu hình học (nửa chu vi và độ lệch dài - rộng)',
    'Làm tròn số và ước lượng tổng, hiệu',
    'Tính giá trị biểu thức và so sánh số',
    'Bài toán tổng - hiệu vận dụng thực tế (hai lớp, hai tổ)'
]

RAW_MA_DE_LIST = [
    {
        'ma_de': '401',
        'raw_tn': [
            ('Công thức tìm số lớn khi biết tổng và hiệu của hai số là:',
             '$(\\text{Tổng} - \\text{Hiệu}) : 2$',
             '$(\\text{Tổng} + \\text{Hiệu}) : 2$',
             '$(\\text{Tổng} + \\text{Hiệu}) \\times 2$',
             '$\\text{Tổng} : 2 + \\text{Hiệu}$',
             'B'),
            ('Công thức tìm số bé khi biết tổng và hiệu của hai số là:',
             '$(\\text{Tổng} - \\text{Hiệu}) : 2$',
             '$(\\text{Tổng} + \\text{Hiệu}) : 2$',
             '$\\text{Tổng} - \\text{Hiệu}$',
             '$(\\text{Tổng} - \\text{Hiệu}) \\times 2$',
             'A'),
            ('Tổng của hai số là $100$, hiệu của hai số là $20$. Số lớn là:',
             '$50$', '$60$', '$40$', '$70$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $5\\,\\text{tấn}\\,80\\,\\text{kg} = \\dots\\,\\text{kg}$ là:',
             '$580$', '$5\\,080$', '$5\\,800$', '$58\\,000$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $7\\,\\text{m}^2\\,15\\,\\text{dm}^2 = \\dots\\,\\text{dm}^2$ là:',
             '$715$', '$7\\,015$', '$7\\,150$', '$76$', 'A'),
            ('Khoảng thời gian $\\dfrac{1}{4}$ giờ bằng bao nhiêu phút?',
             '$10$ phút', '$15$ phút', '$20$ phút', '$25$ phút', 'B'),
            ('Hai số chẵn liên tiếp có tổng bằng $54$. Hai số đó là:',
             '$26$ và $28$', '$25$ và $29$', '$24$ và $30$', '$27$ và $27$', 'A'),
            ('Mẹ hơn con $26$ tuổi, tổng số tuổi của hai mẹ con là $42$ tuổi. Tuổi của con là:',
             '$6$ tuổi', '$8$ tuổi', '$10$ tuổi', '$16$ tuổi', 'B'),
            ('Một mảnh đất hình chữ nhật có nửa chu vi là $60\\,\\text{m}$, chiều dài hơn chiều rộng $12\\,\\text{m}$. Chiều dài mảnh đất là:',
             '$24\\,\\text{m}$', '$36\\,\\text{m}$', '$48\\,\\text{m}$', '$30\\,\\text{m}$', 'B'),
            ('Làm tròn số $458\\,620$ đến hàng trăm nghìn ta được số:',
             '$400\\,000$', '$460\\,000$', '$500\\,000$', '$450\\,000$', 'C'),
            ('Hiệu giữa số lớn nhất có 5 chữ số và số bé nhất có 5 chữ số giống nhau là:',
             '$88\\,888$', '$89\\,999$', '$90\\,000$', '$88\\,889$', 'A'),
            ('Hai lớp 4A và 4B quyên góp được $150$ quyển vở, trong đó lớp 4A quyên góp nhiều hơn lớp 4B là $20$ quyển. Lớp 4A quyên góp được:',
             '$65$ quyển', '$85$ quyển', '$75$ quyển', '$90$ quyển', 'B')
        ],
        'bai1': (
            '$456\\,728 + 278\\,546$', '$384\\,519 + 247\\,683$',
            '$852\\,410 - 367\\,855$', '$720\\,345 - 285\\,467$',
            '$14\\,256 \\times 6$', '$23\\,518 \\times 4$',
            '$58\\,485 : 7$', '$43\\,864 : 8$'
        ),
        'bai1_ans': (
            '735\\,274', '632\\,202',
            '484\\,555', '434\\,878',
            '85\\,536', '94\\,072',
            '8\\,355', '5\\,483'
        ),
        'bai2': [
            ('x + 25\\,480 = 71\\,260', 'x = 71\\,260 - 25\\,480', 'x = 45\\,780'),
            ('x - 38\\,520 = 56\\,790', 'x = 56\\,790 + 38\\,520', 'x = 95\\,310'),
            ('84\\,200 - x = 37\\,450', 'x = 84\\,200 - 37\\,450', 'x = 46\\,750'),
            ('x \\times 6 = 85\\,536', 'x = 85\\,536 : 6', 'x = 14\\,256'),
            ('x : 8 = 12\\,450', 'x = 12\\,450 \\times 8', 'x = 99\\,600'),
            ('68\\,425 : x = 5', 'x = 68\\,425 : 5', 'x = 13\\,685')
        ],
        'bai3': [
            ('6\\,\\text{tấn}\\,450\\,\\text{kg}', '\\text{kg}', '6\\,450'),
            ('8\\,\\text{tạ}\\,35\\,\\text{kg}', '\\text{kg}', '835'),
            ('5\\,\\text{yến}\\,8\\,\\text{kg}', '\\text{kg}', '58'),
            ('7\\,000\\,\\text{kg}', '\\text{tấn}', '7'),
            ('9\\,\\text{m}^2\\,36\\,\\text{dm}^2', '\\text{dm}^2', '936'),
            ('15\\,\\text{dm}^2\\,40\\,\\text{cm}^2', '\\text{cm}^2', '1\\,540'),
            ('8\\,\\text{m}^2', '\\text{dm}^2', '800'),
            ('4\\,500\\,\\text{cm}^2', '\\text{dm}^2', '45'),
            ('5\\,\\text{thế kỉ}\\,24\\,\\text{năm}', '\\text{năm}', '524'),
            ('4\\,\\text{thế kỉ}', '\\text{năm}', '400'),
            ('3\\,\\text{phút}\\,45\\,\\text{giây}', '\\text{giây}', '225'),
            ('300\\,\\text{giây}', '\\text{phút}', '5')
        ],
        'bai4': {
            'de': 'Một mảnh đất hình chữ nhật có chu vi $160\,\\text{m}$, chiều dài hơn chiều rộng $20\,\\text{m}$. Người ta trồng rau trên mảnh đất đó, trung bình cứ $1\,\\text{m}^2$ thu hoạch được $3\,\\text{kg}$ rau. Hỏi trên cả mảnh đất đó, người ta thu hoạch được bao nhiêu ki-lô-gam rau?',
            'b1': 'Nửa chu vi mảnh đất là: $160 : 2 = 80\ (\\text{m})$',
            'b2': 'Chiều dài mảnh đất là: $(80 + 20) : 2 = 50\ (\\text{m})$',
            'b3': 'Chiều rộng mảnh đất là: $50 - 20 = 30\ (\\text{m})$',
            'b4': 'Diện tích mảnh đất là: $50 \\times 30 = 1500\ (\\text{m}^2)$',
            'b5': 'Số ki-lô-gam rau thu hoạch được là: $1500 \\times 3 = 4500\ (\\text{kg})$. Đáp số: $4500\ \\text{kg}$ rau.'
        },
        'bai5': {
            'bieuthuc': '$24 \\times 135 + 24 \\times 864 + 24$',
            'buoc1': '$= 24 \\times (135 + 864 + 1)$',
            'buoc2': '$= 24 \\times 1000$',
            'ans': '$= 24000$'
        }
    },
    {
        'ma_de': '402',
        'raw_tn': [
            ('Muốn tìm số lớn trong bài toán tổng - hiệu ta thực hiện:',
             'Lấy tổng cộng hiệu rồi chia cho 2',
             'Lấy tổng trừ hiệu rồi chia cho 2',
             'Lấy tổng cộng hiệu',
             'Lấy tổng nhân hiệu',
             'A'),
            ('Muốn tìm số bé trong bài toán tổng - hiệu ta thực hiện:',
             'Lấy số lớn cộng hiệu',
             'Lấy tổng trừ hiệu rồi chia cho 2',
             'Lấy tổng cộng hiệu rồi chia cho 2',
             'Lấy tổng chia cho hiệu',
             'B'),
            ('Tổng của hai số là $80$, hiệu của hai số là $16$. Số bé là:',
             '$32$', '$48$', '$36$', '$40$', 'A'),
            ('Số thích hợp điền vào chỗ chấm $7\\,\\text{tấn}\\,90\\,\\text{kg} = \\dots\\,\\text{kg}$ là:',
             '$790$', '$7\\,090$', '$7\\,900$', '$79\\,000$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $8\\,\\text{m}^2\\,25\\,\\text{dm}^2 = \\dots\\,\\text{dm}^2$ là:',
             '$825$', '$8\\,025$', '$8\\,250$', '$87$', 'A'),
            ('Khoảng thời gian $\\dfrac{1}{3}$ giờ bằng bao nhiêu phút?',
             '$15$ phút', '$20$ phút', '$25$ phút', '$30$ phút', 'B'),
            ('Hai số lẻ liên tiếp có tổng bằng $64$. Hai số đó là:',
             '$31$ và $33$', '$30$ và $34$', '$29$ và $35$', '$32$ và $32$', 'A'),
            ('Bố hơn con $28$ tuổi. Tổng số tuổi của hai bố con hiện nay là $46$ tuổi. Tuổi con là:',
             '$7$ tuổi', '$9$ tuổi', '$10$ tuổi', '$12$ tuổi', 'B'),
            ('Một mảnh vườn hình chữ nhật có nửa chu vi là $80\\,\\text{m}$, chiều dài hơn chiều rộng $20\\,\\text{m}$. Chiều rộng là:',
             '$30\\,\\text{m}$', '$50\\,\\text{m}$', '$25\\,\\text{m}$', '$40\\,\\text{m}$', 'A'),
            ('Làm tròn số $647\\,350$ đến hàng trăm nghìn ta được số:',
             '$600\\,000$', '$700\\,000$', '$650\\,000$', '$640\\,000$', 'A'),
            ('Giá trị của biểu thức $a + b$ với $a = 34\\,500$ và $b = 45\\,500$ là:',
             '$79\\,000$', '$80\\,000$', '$81\\,000$', '$70\\,000$', 'B'),
            ('Hai thùng chứa tất cả $120\\,\\text{lít}$ dầu, thùng thứ nhất có nhiều hơn thùng thứ hai $24\\,\\text{lít}$. Thùng thứ hai chứa:',
             '$48\\,\\text{lít}$', '$72\\,\\text{lít}$', '$50\\,\\text{lít}$', '$46\\,\\text{lít}$', 'A')
        ],
        'bai1': (
            '$528\\,640 + 194\\,785$', '$416\\,832 + 375\\,469$',
            '$745\\,320 - 289\\,674$', '$813\\,504 - 367\\,829$',
            '$16\\,348 \\times 5$', '$28\\,417 \\times 3$',
            '$63\\,855 : 9$', '$51\\,636 : 6$'
        ),
        'bai1_ans': (
            '723\\,425', '792\\,301',
            '455\\,646', '445\\,675',
            '81\\,740', '85\\,251',
            '7\\,095', '8\\,606'
        ),
        'bai2': [
            ('x + 36\\,520 = 84\\,160', 'x = 84\\,160 - 36\\,520', 'x = 47\\,640'),
            ('x - 45\\,380 = 67\\,910', 'x = 67\\,910 + 45\\,380', 'x = 113\\,290'),
            ('91\\,300 - x = 46\\,250', 'x = 91\\,300 - 46\\,250', 'x = 45\\,050'),
            ('x \\times 4 = 96\\,480', 'x = 96\\,480 : 4', 'x = 24\\,120'),
            ('x : 7 = 14\\,236', 'x = 14\\,236 \\times 7', 'x = 99\\,652'),
            ('84\\,720 : x = 6', 'x = 84\\,720 : 6', 'x = 14\\,120')
        ],
        'bai3': [
            ('8\\,\\text{tấn}\\,360\\,\\text{kg}', '\\text{kg}', '8\\,360'),
            ('6\\,\\text{tạ}\\,45\\,\\text{kg}', '\\text{kg}', '645'),
            ('7\\,\\text{yến}\\,6\\,\\text{kg}', '\\text{kg}', '76'),
            ('9\\,000\\,\\text{kg}', '\\text{tấn}', '9'),
            ('7\\,\\text{m}^2\\,48\\,\\text{dm}^2', '\\text{dm}^2', '748'),
            ('18\\,\\text{dm}^2\\,25\\,\\text{cm}^2', '\\text{cm}^2', '1\\,825'),
            ('6\\,\\text{m}^2', '\\text{dm}^2', '600'),
            ('3\\,600\\,\\text{cm}^2', '\\text{dm}^2', '36'),
            ('6\\,\\text{thế kỉ}\\,15\\,\\text{năm}', '\\text{năm}', '615'),
            ('3\\,\\text{thế kỉ}', '\\text{năm}', '300'),
            ('4\\,\\text{phút}\\,20\\,\\text{giây}', '\\text{giây}', '260'),
            ('240\\,\\text{giây}', '\\text{phút}', '4')
        ],
        'bai4': {
            'de': 'Một thửa ruộng hình chữ nhật có chu vi $180\,\\text{m}$, chiều rộng kém chiều dài $18\,\\text{m}$. Người ta trồng ngô trên thửa ruộng đó, trung bình cứ $1\,\\text{m}^2$ thu hoạch được $2\,\\text{kg}$ bắp ngô. Hỏi trên cả thửa ruộng đó, người ta thu hoạch được bao nhiêu ki-lô-gam bắp ngô?',
            'b1': 'Nửa chu vi thửa ruộng là: $180 : 2 = 90\ (\\text{m})$',
            'b2': 'Chiều dài thửa ruộng là: $(90 + 18) : 2 = 54\ (\\text{m})$',
            'b3': 'Chiều rộng thửa ruộng là: $54 - 18 = 36\ (\\text{m})$',
            'b4': 'Diện tích thửa ruộng là: $54 \\times 36 = 1944\ (\\text{m}^2)$',
            'b5': 'Số ki-lô-gam bắp ngô thu hoạch được là: $1944 \\times 2 = 3888\ (\\text{kg})$. Đáp số: $3888\ \\text{kg}$ bắp ngô.'
        },
        'bai5': {
            'bieuthuc': '$36 \\times 245 + 36 \\times 754 + 36$',
            'buoc1': '$= 36 \\times (245 + 754 + 1)$',
            'buoc2': '$= 36 \\times 1000$',
            'ans': '$= 36000$'
        }
    },
    {
        'ma_de': '403',
        'raw_tn': [
            ('Biết tổng hai số là $S$ và hiệu hai số là $H$. Biểu thức tìm số bé là:',
             '$(S - H) : 2$',
             '$(S + H) : 2$',
             '$S - H$',
             '$S + H$',
             'A'),
            ('Biết tổng hai số là $S$ và hiệu hai số là $H$. Biểu thức tìm số lớn là:',
             '$(S + H) : 2$',
             '$(S - H) : 2$',
             '$S : 2 + H$',
             '$S + H$',
             'A'),
            ('Hai số có tổng là $120$, hiệu là $30$. Số lớn là:',
             '$70$', '$75$', '$80$', '$85$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $4\\,\\text{tấn}\\,65\\,\\text{kg} = \\dots\\,\\text{kg}$ là:',
             '$465$', '$4\\,065$', '$4\\,650$', '$46\\,500$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $6\\,\\text{m}^2\\,42\\,\\text{dm}^2 = \\dots\\,\\text{dm}^2$ là:',
             '$642$', '$6\\,042$', '$6\\,420$', '$66$', 'A'),
            ('Khoảng thời gian $\\dfrac{1}{5}$ giờ bằng bao nhiêu phút?',
             '$10$ phút', '$12$ phút', '$15$ phút', '$20$ phút', 'B'),
            ('Hai số chẵn liên tiếp có tổng bằng $74$. Hai số đó là:',
             '$36$ và $38$', '$35$ và $39$', '$34$ và $40$', '$37$ và $37$', 'A'),
            ('Hai anh em có tổng số tuổi là $24$ tuổi. Anh hơn em $6$ tuổi. Tuổi của anh là:',
             '$13$ tuổi', '$14$ tuổi', '$15$ tuổi', '$16$ tuổi', 'C'),
            ('Một mảnh đất hình chữ nhật có chu vi $100\\,\\text{m}$, chiều dài hơn chiều rộng $10\\,\\text{m}$. Chiều dài là:',
             '$25\\,\\text{m}$', '$30\\,\\text{m}$', '$35\\,\\text{m}$', '$40\\,\\text{m}$', 'B'),
            ('Làm tròn số $784\\,290$ đến hàng trăm nghìn ta được số:',
             '$700\\,000$', '$800\\,000$', '$780\\,000$', '$790\\,000$', 'B'),
            ('Số lớn nhất có 6 chữ số khác nhau kết thúc bằng chữ số 0 là:',
             '$987\\,650$', '$987\\,640$', '$999\\,990$', '$986\\,750$', 'A'),
            ('Hai bao đường cân nặng tất cả $90\\,\\text{kg}$, bao thứ nhất nặng hơn bao thứ hai $16\\,\\text{kg}$. Bao thứ hai nặng:',
             '$37\\,\\text{kg}$', '$53\\,\\text{kg}$', '$35\\,\\text{kg}$', '$40\\,\\text{kg}$', 'A')
        ],
        'bai1': (
            '$634\\,528 + 278\\,694$', '$357\\,840 + 468\\,395$',
            '$924\\,310 - 458\\,765$', '$735\\,240 - 386\\,572$',
            '$15\\,428 \\times 6$', '$19\\,375 \\times 4$',
            '$74\\,632 : 8$', '$48\\,762 : 7$'
        ),
        'bai1_ans': (
            '913\\,222', '826\\,235',
            '465\\,545', '348\\,668',
            '92\\,568', '77\\,500',
            '9\\,329', '6\\,966'
        ),
        'bai2': [
            ('x + 42\\,390 = 95\\,140', 'x = 95\\,140 - 42\\,390', 'x = 52\\,750'),
            ('x - 56\\,240 = 78\\,390', 'x = 78\\,390 + 56\\,240', 'x = 134\\,630'),
            ('95\\,400 - x = 48\\,730', 'x = 95\\,400 - 48\\,730', 'x = 46\\,670'),
            ('x \\times 5 = 87\\,650', 'x = 87\\,650 : 5', 'x = 17\\,530'),
            ('x : 6 = 15\\,348', 'x = 15\\,348 \\times 6', 'x = 92\\,088'),
            ('96\\,544 : x = 8', 'x = 96\\,544 : 8', 'x = 12\\,068')
        ],
        'bai3': [
            ('7\\,\\text{tấn}\\,520\\,\\text{kg}', '\\text{kg}', '7\\,520'),
            ('5\\,\\text{tạ}\\,68\\,\\text{kg}', '\\text{kg}', '568'),
            ('9\\,\\text{yến}\\,4\\,\\text{kg}', '\\text{kg}', '94'),
            ('8\\,000\\,\\text{kg}', '\\text{tấn}', '8'),
            ('9\\,\\text{m}^2\\,64\\,\\text{dm}^2', '\\text{dm}^2', '964'),
            ('20\\,\\text{dm}^2\\,15\\,\\text{cm}^2', '\\text{cm}^2', '2\\,015'),
            ('7\\,\\text{m}^2', '\\text{dm}^2', '700'),
            ('5\\,200\\,\\text{cm}^2', '\\text{dm}^2', '52'),
            ('4\\,\\text{thế kỉ}\\,50\\,\\text{năm}', '\\text{năm}', '450'),
            ('7\\,\\text{thế kỉ}', '\\text{năm}', '700'),
            ('5\\,\\text{phút}\\,30\\,\\text{giây}', '\\text{giây}', '330'),
            ('360\\,\\text{giây}', '\\text{phút}', '6')
        ],
        'bai4': {
            'de': 'Một khu vườn hình chữ nhật có chu vi $170\,\\text{m}$, chiều dài hơn chiều rộng $15\,\\text{m}$. Trong khu vườn đó, người ta đào một cái ao hình vuông cạnh $10\,\\text{m}$, phần đất còn lại dùng để trồng cây ăn quả. Tính diện tích phần đất trồng cây ăn quả.',
            'b1': 'Nửa chu vi khu vườn là: $170 : 2 = 85\ (\\text{m})$',
            'b2': 'Chiều dài khu vườn là: $(85 + 15) : 2 = 50\ (\\text{m})$',
            'b3': 'Chiều rộng khu vườn là: $50 - 15 = 35\ (\\text{m})$',
            'b4': 'Diện tích cả khu vườn là: $50 \\times 35 = 1750\ (\\text{m}^2)$',
            'b5': 'Diện tích cái ao hình vuông là: $10 \\times 10 = 100\ (\\text{m}^2)$',
            'b6': 'Diện tích đất trồng cây ăn quả là: $1750 - 100 = 1650\ (\\text{m}^2)$. Đáp số: $1650\ \\text{m}^2$.'
        },
        'bai5': {
            'bieuthuc': '$125 \\times 78 \\times 8$',
            'buoc1': '$= (125 \\times 8) \\times 78$',
            'buoc2': '$= 1000 \\times 78$',
            'ans': '$= 78000$'
        }
    },
    {
        'ma_de': '404',
        'raw_tn': [
            ('Nếu biết số lớn và hiệu, ta tìm số bé bằng cách:',
             'Lấy số lớn cộng hiệu',
             'Lấy số lớn trừ hiệu',
             'Lấy hiệu trừ số lớn',
             'Lấy số lớn chia hiệu',
             'B'),
            ('Nếu biết số bé và hiệu, ta tìm số lớn bằng cách:',
             'Lấy số bé trừ hiệu',
             'Lấy số bé cộng hiệu',
             'Lấy hiệu chia số bé',
             'Lấy số bé nhân 2',
             'B'),
            ('Tổng của hai số là $150$, hiệu của hai số là $40$. Số bé là:',
             '$50$', '$55$', '$60$', '$95$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $6\\,\\text{tấn}\\,75\\,\\text{kg} = \\dots\\,\\text{kg}$ là:',
             '$675$', '$6\\,075$', '$6\\,750$', '$67\\,500$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $5\\,\\text{m}^2\\,86\\,\\text{dm}^2 = \\dots\\,\\text{dm}^2$ là:',
             '$586$', '$5\\,086$', '$5\\,860$', '$59$', 'A'),
            ('Khoảng thời gian $\\dfrac{1}{6}$ giờ bằng bao nhiêu phút?',
             '$8$ phút', '$10$ phút', '$12$ phút', '$15$ phút', 'B'),
            ('Hai số lẻ liên tiếp có tổng bằng $88$. Hai số đó là:',
             '$43$ và $45$', '$42$ và $46$', '$41$ và $47$', '$44$ và $44$', 'A'),
            ('Chị hơn em $5$ tuổi. Tổng số tuổi của hai chị em là $19$ tuổi. Tuổi của em là:',
             '$6$ tuổi', '$7$ tuổi', '$8$ tuổi', '$12$ tuổi', 'B'),
            ('Một mảnh đất hình chữ nhật có chu vi $120\\,\\text{m}$, chiều dài hơn chiều rộng $16\\,\\text{m}$. Chiều rộng là:',
             '$22\\,\\text{m}$', '$38\\,\\text{m}$', '$25\\,\\text{m}$', '$30\\,\\text{m}$', 'A'),
            ('Làm tròn số $891\\,500$ đến hàng trăm nghìn ta được số:',
             '$800\\,000$', '$900\\,000$', '$890\\,000$', '$1\\,000\\,000$', 'B'),
            ('Số tự nhiên liền sau số $999\\,999$ là:',
             '$999\\,998$', '$1\\,000\\,000$', '$1\\,000\\,001$', '$100\\,000$', 'B'),
            ('Hai tổ công nhân dệt được $240$ chiếc áo, tổ 1 dệt nhiều hơn tổ 2 là $30$ chiếc. Tổ 1 dệt được:',
             '$105$ chiếc', '$135$ chiếc', '$140$ chiếc', '$120$ chiếc', 'B')
        ],
        'bai1': (
            '$478\\,635 + 386\\,489$', '$529\\,460 + 284\\,753$',
            '$865\\,420 - 478\\,695$', '$942\\,150 - 567\\,384$',
            '$17\\,345 \\times 5$', '$14\\,682 \\times 6$',
            '$56\\,952 : 7$', '$73\\,485 : 9$'
        ),
        'bai1_ans': (
            '865\\,124', '814\\,213',
            '386\\,725', '374\\,766',
            '86\\,725', '88\\,092',
            '8\\,136', '8\\,165'
        ),
        'bai2': [
            ('x + 45\\,670 = 98\\,240', 'x = 98\\,240 - 45\\,670', 'x = 52\\,570'),
            ('x - 63\\,480 = 85\\,720', 'x = 85\\,720 + 63\\,480', 'x = 149\\,200'),
            ('96\\,200 - x = 53\\,480', 'x = 96\\,200 - 53\\,480', 'x = 42\\,720'),
            ('x \\times 7 = 94\\,682', 'x = 94\\,682 : 7', 'x = 13\\,526'),
            ('x : 9 = 12\\,345', 'x = 12\\,345 \\times 9', 'x = 111\\,105'),
            ('75\\,840 : x = 5', 'x = 75\\,840 : 5', 'x = 15\\,168')
        ],
        'bai3': [
            ('9\\,\\text{tấn}\\,180\\,\\text{kg}', '\\text{kg}', '9\\,180'),
            ('7\\,\\text{tạ}\\,82\\,\\text{kg}', '\\text{kg}', '782'),
            ('8\\,\\text{yến}\\,5\\,\\text{kg}', '\\text{kg}', '85'),
            ('6\\,000\\,\\text{kg}', '\\text{tấn}', '6'),
            ('8\\,\\text{m}^2\\,75\\,\\text{dm}^2', '\\text{dm}^2', '875'),
            ('16\\,\\text{dm}^2\\,50\\,\\text{cm}^2', '\\text{cm}^2', '1\\,650'),
            ('5\\,\\text{m}^2', '\\text{dm}^2', '500'),
            ('4\\,800\\,\\text{cm}^2', '\\text{dm}^2', '48'),
            ('7\\,\\text{thế kỉ}\\,30\\,\\text{năm}', '\\text{năm}', '730'),
            ('8\\,\\text{thế kỉ}', '\\text{năm}', '800'),
            ('4\\,\\text{phút}\\,50\\,\\text{giây}', '\\text{giây}', '290'),
            ('420\\,\\text{giây}', '\\text{phút}', '7')
        ],
        'bai4': {
            'de': 'Một sân trường hình chữ nhật có chu vi $140\,\\text{m}$, chiều dài hơn chiều rộng $14\,\\text{m}$. Người ta lát gạch men toàn bộ mặt sân, biết rằng cứ mỗi mét vuông cần $4$ viên gạch men. Hỏi người ta cần tất cả bao nhiêu viên gạch men để lát kín sân trường đó?',
            'b1': 'Nửa chu vi sân trường là: $140 : 2 = 70\ (\\text{m})$',
            'b2': 'Chiều dài sân trường là: $(70 + 14) : 2 = 42\ (\\text{m})$',
            'b3': 'Chiều rộng sân trường là: $42 - 14 = 28\ (\\text{m})$',
            'b4': 'Diện tích sân trường là: $42 \\times 28 = 1176\ (\\text{m}^2)$',
            'b5': 'Số viên gạch men cần dùng là: $1176 \\times 4 = 4704\ (\\text{viên})$. Đáp số: $4704\ \\text{viên gạch men}$.'
        },
        'bai5': {
            'bieuthuc': '$48 \\times 326 + 48 \\times 673 + 48$',
            'buoc1': '$= 48 \\times (326 + 673 + 1)$',
            'buoc2': '$= 48 \\times 1000$',
            'ans': '$= 48000$'
        }
    },
    {
        'ma_de': '405',
        'raw_tn': [
            ('Trong bài toán tổng - hiệu, hiệu hai số bằng:',
             'Số lớn trừ Số bé',
             'Số lớn cộng Số bé',
             'Số bé trừ Số lớn',
             'Tổng chia cho 2',
             'A'),
            ('Tổng hai số bằng $200$, hiệu hai số bằng $50$. Số lớn là:',
             '$100$', '$125$', '$75$', '$150$', 'B'),
            ('Tổng hai số bằng $160$, hiệu hai số bằng $40$. Số bé là:',
             '$50$', '$60$', '$70$', '$80$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $8\\,\\text{tấn}\\,45\\,\\text{kg} = \\dots\\,\\text{kg}$ là:',
             '$845$', '$8\\,045$', '$8\\,450$', '$84\\,500$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $9\\,\\text{m}^2\\,53\\,\\text{dm}^2 = \\dots\\,\\text{dm}^2$ là:',
             '$953$', '$9\\,053$', '$9\\,530$', '$98$', 'A'),
            ('Khoảng thời gian $\\dfrac{1}{10}$ giờ bằng bao nhiêu phút?',
             '$4$ phút', '$5$ phút', '$6$ phút', '$10$ phút', 'C'),
            ('Hai số chẵn liên tiếp có tổng bằng $98$. Hai số đó là:',
             '$48$ và $50$', '$47$ và $51$', '$46$ và $52$', '$49$ và $49$', 'A'),
            ('Mẹ hơn con $30$ tuổi. Tổng số tuổi hai mẹ con là $48$ tuổi. Tuổi mẹ là:',
             '$35$ tuổi', '$39$ tuổi', '$40$ tuổi', '$42$ tuổi', 'B'),
            ('Một khu vườn hình chữ nhật có chu vi $160\\,\\text{m}$, chiều dài hơn chiều rộng $24\\,\\text{m}$. Chiều dài là:',
             '$48\\,\\text{m}$', '$52\\,\\text{m}$', '$56\\,\\text{m}$', '$60\\,\\text{m}$', 'B'),
            ('Làm tròn số $726\\,400$ đến hàng trăm nghìn ta được số:',
             '$700\\,000$', '$730\\,000$', '$800\\,000$', '$720\\,000$', 'A'),
            ('Giá trị của biểu thức $m - n$ với $m = 84\\,000, n = 36\\,000$ là:',
             '$46\\,000$', '$48\\,000$', '$50\\,000$', '$52\\,000$', 'B'),
            ('Một cửa hàng bán được tất cả $180\\,\\text{kg}$ gạo tẻ và gạo nếp, trong đó gạo tẻ nhiều hơn gạo nếp là $40\\,\\text{kg}$. Gạo nếp bán được là:',
             '$70\\,\\text{kg}$', '$110\\,\\text{kg}$', '$60\\,\\text{kg}$', '$80\\,\\text{kg}$', 'A')
        ],
        'bai1': (
            '$564\\,820 + 287\\,395$', '$396\\,745 + 458\\,628$',
            '$912\\,400 - 456\\,825$', '$825\\,630 - 378\\,945$',
            '$18\\,245 \\times 4$', '$24\\,168 \\times 3$',
            '$65\\,436 : 6$', '$68\\,296 : 8$'
        ),
        'bai1_ans': (
            '852\\,215', '855\\,373',
            '455\\,575', '446\\,685',
            '72\\,980', '72\\,504',
            '10\\,906', '8\\,537'
        ),
        'bai2': [
            ('x + 52\\,380 = 97\\,450', 'x = 97\\,450 - 52\\,380', 'x = 45\\,070'),
            ('x - 47\\,650 = 86\\,390', 'x = 86\\,390 + 47\\,650', 'x = 134\\,040'),
            ('94\\,500 - x = 48\\,620', 'x = 94\\,500 - 48\\,620', 'x = 45\\,880'),
            ('x \\times 6 = 78\\,936', 'x = 78\\,936 : 6', 'x = 13\\,156'),
            ('x : 8 = 16\\,425', 'x = 16\\,425 \\times 8', 'x = 131\\,400'),
            ('87\\,360 : x = 7', 'x = 87\\,360 : 7', 'x = 12\\,480')
        ],
        'bai3': [
            ('5\\,\\text{tấn}\\,640\\,\\text{kg}', '\\text{kg}', '5\\,640'),
            ('8\\,\\text{tạ}\\,75\\,\\text{kg}', '\\text{kg}', '875'),
            ('6\\,\\text{yến}\\,9\\,\\text{kg}', '\\text{kg}', '69'),
            ('4\\,000\\,\\text{kg}', '\\text{tấn}', '4'),
            ('7\\,\\text{m}^2\\,82\\,\\text{dm}^2', '\\text{dm}^2', '782'),
            ('24\\,\\text{dm}^2\\,60\\,\\text{cm}^2', '\\text{cm}^2', '2\\,460'),
            ('9\\,\\text{m}^2', '\\text{dm}^2', '900'),
            ('6\\,300\\,\\text{cm}^2', '\\text{dm}^2', '63'),
            ('8\\,\\text{thế kỉ}\\,20\\,\\text{năm}', '\\text{năm}', '820'),
            ('5\\,\\text{thế kỉ}', '\\text{năm}', '500'),
            ('5\\,\\text{phút}\\,45\\,\\text{giây}', '\\text{giây}', '345'),
            ('480\\,\\text{giây}', '\\text{phút}', '8')
        ],
        'bai4': {
            'de': 'Hai kho thóc chứa tất cả $450\,\\text{tấn}$ thóc. Nếu người ta chuyển $30\,\\text{tấn}$ thóc từ kho thứ nhất sang kho thứ hai thì số thóc ở hai kho bằng nhau. Hỏi lúc đầu mỗi kho chứa bao nhiêu tấn thóc?',
            'b1': 'Lúc đầu kho thứ nhất nhiều hơn kho thứ hai số thóc là: $30 \\times 2 = 60\ (\\text{tấn})$',
            'b2': 'Lúc đầu kho thứ nhất chứa số thóc là: $(450 + 60) : 2 = 255\ (\\text{tấn})$',
            'b3': 'Lúc đầu kho thứ hai chứa số thóc là: $255 - 60 = 195\ (\\text{tấn})$. Đáp số: Kho thứ nhất: $255\ \\text{tấn}$; Kho thứ hai: $195\ \\text{tấn}$.'
        },
        'bai5': {
            'bieuthuc': '$250 \\times 46 \\times 4$',
            'buoc1': '$= (250 \\times 4) \\times 46$',
            'buoc2': '$= 1000 \\times 46$',
            'ans': '$= 46000$'
        }
    },
    {
        'ma_de': '406',
        'raw_tn': [
            ('Biết tổng và hiệu của hai số, cách tìm số lớn là:',
             'Tổng trừ hiệu chia 2',
             'Tổng cộng hiệu chia 2',
             'Tổng nhân hiệu',
             'Tổng chia hiệu',
             'B'),
            ('Hai số có tổng bằng $240$ và hiệu bằng $60$. Số bé là:',
             '$80$', '$90$', '$100$', '$150$', 'B'),
            ('Hai số có tổng bằng $180$ và hiệu bằng $20$. Số lớn là:',
             '$90$', '$100$', '$110$', '$80$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $4\\,\\text{tấn}\\,95\\,\\text{kg} = \\dots\\,\\text{kg}$ là:',
             '$495$', '$4\\,095$', '$4\\,950$', '$49\\,500$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $6\\,\\text{m}^2\\,68\\,\\text{dm}^2 = \\dots\\,\\text{dm}^2$ là:',
             '$668$', '$6\\,068$', '$6\\,680$', '$69$', 'A'),
            ('Khoảng thời gian $\\dfrac{1}{12}$ giờ bằng bao nhiêu phút?',
             '$4$ phút', '$5$ phút', '$6$ phút', '$8$ phút', 'B'),
            ('Hai số lẻ liên tiếp có tổng bằng $104$. Hai số đó là:',
             '$51$ và $53$', '$50$ và $54$', '$49$ và $55$', '$52$ và $52$', 'A'),
            ('Bố hơn con $32$ tuổi. Tổng tuổi bố và con là $52$ tuổi. Tuổi con là:',
             '$8$ tuổi', '$10$ tuổi', '$12$ tuổi', '$14$ tuổi', 'B'),
            ('Một mảnh đất hình chữ nhật có nửa chu vi $75\\,\\text{m}$, chiều dài hơn chiều rộng $15\\,\\text{m}$. Chiều rộng là:',
             '$30\\,\\text{m}$', '$45\\,\\text{m}$', '$25\\,\\text{m}$', '$35\\,\\text{m}$', 'A'),
            ('Làm tròn số $845\\,700$ đến hàng trăm nghìn ta được số:',
             '$800\\,000$', '$900\\,000$', '$850\\,000$', '$840\\,000$', 'A'),
            ('Hiệu giữa số bé nhất có 6 chữ số khác nhau và số lớn nhất có 5 chữ số là:',
             '$2\\,346$', '$2\\,345$', '$2\\,347$', '$1\\,000$', 'A'),
            ('Hai kho thóc có tất cả $320\\,\\text{tấn}$ thóc, kho thứ nhất nhiều hơn kho thứ hai $40\\,\\text{tấn}$. Kho thứ hai có:',
             '$140\\,\\text{tấn}$', '$180\\,\\text{tấn}$', '$130\\,\\text{tấn}$', '$150\\,\\text{tấn}$', 'A')
        ],
        'bai1': (
            '$647\\,350 + 286\\,795$', '$482\\,560 + 369\\,748$',
            '$843\\,200 - 378\\,654$', '$754\\,120 - 468\\,355$',
            '$16\\,425 \\times 5$', '$15\\,836 \\times 6$',
            '$73\\,647 : 7$', '$85\\,392 : 9$'
        ),
        'bai1_ans': (
            '934\\,145', '852\\,308',
            '464\\,546', '285\\,765',
            '82\\,125', '95\\,016',
            '10\\,521', '9\\,488'
        ),
        'bai2': [
            ('x + 48\\,350 = 96\\,210', 'x = 96\\,210 - 48\\,350', 'x = 47\\,860'),
            ('x - 54\\,280 = 79\\,460', 'x = 79\\,460 + 54\\,280', 'x = 133\\,740'),
            ('97\\,200 - x = 52\\,470', 'x = 97\\,200 - 52\\,470', 'x = 44\\,730'),
            ('x \\times 5 = 93\\,475', 'x = 93\\,475 : 5', 'x = 18\\,695'),
            ('x : 7 = 18\\,246', 'x = 18\\,246 \\times 7', 'x = 127\\,722'),
            ('76\\,968 : x = 8', 'x = 76\\,968 : 8', 'x = 9\\,621')
        ],
        'bai3': [
            ('6\\,\\text{tấn}\\,720\\,\\text{kg}', '\\text{kg}', '6\\,720'),
            ('9\\,\\text{tạ}\\,54\\,\\text{kg}', '\\text{kg}', '954'),
            ('7\\,\\text{yến}\\,3\\,\\text{kg}', '\\text{kg}', '73'),
            ('5\\,000\\,\\text{kg}', '\\text{tấn}', '5'),
            ('8\\,\\text{m}^2\\,56\\,\\text{dm}^2', '\\text{dm}^2', '856'),
            ('14\\,\\text{dm}^2\\,75\\,\\text{cm}^2', '\\text{cm}^2', '1\\,475'),
            ('4\\,\\text{m}^2', '\\text{dm}^2', '400'),
            ('7\\,200\\,\\text{cm}^2', '\\text{dm}^2', '72'),
            ('5\\,\\text{thế kỉ}\\,60\\,\\text{năm}', '\\text{năm}', '560'),
            ('6\\,\\text{thế kỉ}', '\\text{năm}', '600'),
            ('6\\,\\text{phút}\\,20\\,\\text{giây}', '\\text{giây}', '380'),
            ('540\\,\\text{giây}', '\\text{phút}', '9')
        ],
        'bai4': {
            'de': 'Một khu đất hình chữ nhật có chu vi $200\,\\text{m}$, chiều dài hơn chiều rộng $24\,\\text{m}$. Người ta dành một phần đất có diện tích $450\,\\text{m}^2$ để làm nhà ở, phần đất còn lại dùng để trồng hoa. Tính diện tích phần đất trồng hoa.',
            'b1': 'Nửa chu vi khu đất là: $200 : 2 = 100\ (\\text{m})$',
            'b2': 'Chiều dài khu đất là: $(100 + 24) : 2 = 62\ (\\text{m})$',
            'b3': 'Chiều rộng khu đất là: $62 - 24 = 38\ (\\text{m})$',
            'b4': 'Diện tích cả khu đất là: $62 \\times 38 = 2356\ (\\text{m}^2)$',
            'b5': 'Diện tích phần đất trồng hoa là: $2356 - 450 = 1906\ (\\text{m}^2)$. Đáp số: $1906\ \\text{m}^2$.'
        },
        'bai5': {
            'bieuthuc': '$54 \\times 418 + 54 \\times 581 + 54$',
            'buoc1': '$= 54 \\times (418 + 581 + 1)$',
            'buoc2': '$= 54 \\times 1000$',
            'ans': '$= 54000$'
        }
    },
    {
        'ma_de': '407',
        'raw_tn': [
            ('Hai số có tổng bằng $300$ và hiệu bằng $80$. Số lớn là:',
             '$180$', '$190$', '$200$', '$110$', 'B'),
            ('Hai số có tổng bằng $250$ và hiệu bằng $50$. Số bé là:',
             '$90$', '$100$', '$110$', '$150$', 'B'),
            ('Tổng của hai số lẻ liên tiếp luôn là một số:',
             'Lẻ', 'Chẵn', 'Chia hết cho 5', 'Có tận cùng là 0', 'B'),
            ('Số thích hợp điền vào chỗ chấm $9\\,\\text{tấn}\\,60\\,\\text{kg} = \\dots\\,\\text{kg}$ là:',
             '$960$', '$9\\,060$', '$9\\,600$', '$96\\,000$', 'B'),
            ('Số thích hợp điền vào chỗ chấm $7\\,\\text{m}^2\\,74\\,\\text{dm}^2 = \\dots\\,\\text{dm}^2$ là:',
             '$774$', '$7\\,074$', '$7\\,740$', '$78$', 'A'),
            ('Khoảng thời gian $\\dfrac{1}{2}$ giờ bằng bao nhiêu phút?',
             '$20$ phút', '$30$ phút', '$40$ phút', '$45$ phút', 'B'),
            ('Hai số chẵn liên tiếp có tổng bằng $114$. Hai số đó là:',
             '$56$ và $58$', '$55$ và $59$', '$54$ và $60$', '$57$ và $57$', 'A'),
            ('Mẹ hơn con $24$ tuổi. Bốn năm nữa tổng số tuổi của hai mẹ con là $52$ tuổi. Hiệu số tuổi của hai mẹ con bốn năm nữa là:',
             '$24$ tuổi', '$28$ tuổi', '$20$ tuổi', '$32$ tuổi', 'A'),
            ('Một mảnh đất hình chữ nhật có chu vi $160\\,\\text{m}$, chiều dài hơn chiều rộng $20\\,\\text{m}$. Chiều dài là:',
             '$40\\,\\text{m}$', '$50\\,\\text{m}$', '$60\\,\\text{m}$', '$30\\,\\text{m}$', 'B'),
            ('Làm tròn số $954\\,800$ đến hàng trăm nghìn ta được số:',
             '$900\\,000$', '$950\\,000$', '$1\\,000\\,000$', '$960\\,000$', 'C'),
            ('Giá trị của biểu thức $a \\times 4$ với $a = 15\\,000$ là:',
             '$50\\,000$', '$60\\,000$', '$70\\,000$', '$80\\,000$', 'B'),
            ('Hai đội trồng rừng được $500$ cây, đội Một trồng nhiều hơn đội Hai $60$ cây. Đội Một trồng được:',
             '$220$ cây', '$280$ cây', '$260$ cây', '$300$ cây', 'B')
        ],
        'bai1': (
            '$718\\,450 + 195\\,684$', '$536\\,790 + 378\\,425$',
            '$856\\,300 - 489\\,745$', '$932\\,450 - 576\\,824$',
            '$19\\,348 \\times 5$', '$22\\,684 \\times 4$',
            '$68\\,544 : 8$', '$53\\,445 : 7$'
        ),
        'bai1_ans': (
            '914\\,134', '915\\,215',
            '366\\,555', '355\\,626',
            '96\\,740', '90\\,736',
            '8\\,568', '7\\,635'
        ),
        'bai2': [
            ('x + 57\\,420 = 98\\,350', 'x = 98\\,350 - 57\\,420', 'x = 40\\,930'),
            ('x - 65\\,390 = 78\\,460', 'x = 78\\,460 + 65\\,390', 'x = 143\\,850'),
            ('98\\,300 - x = 54\\,720', 'x = 98\\,300 - 54\\,720', 'x = 43\\,580'),
            ('x \\times 4 = 94\\,368', 'x = 94\\,368 : 4', 'x = 23\\,592'),
            ('x : 8 = 17\\,352', 'x = 17\\,352 \\times 8', 'x = 138\\,816'),
            ('89\\,424 : x = 6', 'x = 89\\,424 : 6', 'x = 14\\,904')
        ],
        'bai3': [
            ('7\\,\\text{tấn}\\,850\\,\\text{kg}', '\\text{kg}', '7\\,850'),
            ('6\\,\\text{tạ}\\,92\\,\\text{kg}', '\\text{kg}', '692'),
            ('8\\,\\text{yến}\\,7\\,\\text{kg}', '\\text{kg}', '87'),
            ('3\\,000\\,\\text{kg}', '\\text{tấn}', '3'),
            ('9\\,\\text{m}^2\\,45\\,\\text{dm}^2', '\\text{dm}^2', '945'),
            ('22\\,\\text{dm}^2\\,80\\,\\text{cm}^2', '\\text{cm}^2', '2\\,280'),
            ('7\\,\\text{m}^2', '\\text{dm}^2', '700'),
            ('8\\,100\\,\\text{cm}^2', '\\text{dm}^2', '81'),
            ('6\\,\\text{thế kỉ}\\,40\\,\\text{năm}', '\\text{năm}', '640'),
            ('9\\,\\text{thế kỉ}', '\\text{năm}', '900'),
            ('5\\,\\text{phút}\\,50\\,\\text{giây}', '\\text{giây}', '350'),
            ('600\\,\\text{giây}', '\\text{phút}', '10')
        ],
        'bai4': {
            'de': 'Hai thùng dầu chứa tất cả $360\,\\text{lít}$ dầu. Nếu người ta rót $25\,\\text{lít}$ dầu từ thùng thứ nhất sang thùng thứ hai thì thùng thứ nhất vẫn còn nhiều hơn thùng thứ hai là $10\,\\text{lít}$ dầu. Hỏi lúc đầu mỗi thùng chứa bao nhiêu lít dầu?',
            'b1': 'Lúc đầu thùng thứ nhất nhiều hơn thùng thứ hai số lít dầu là: $25 \\times 2 + 10 = 60\ (\\text{lít})$',
            'b2': 'Lúc đầu thùng thứ nhất chứa số lít dầu là: $(360 + 60) : 2 = 210\ (\\text{lít})$',
            'b3': 'Lúc đầu thùng thứ hai chứa số lít dầu là: $360 - 210 = 150\ (\\text{lít})$. Đáp số: Thùng thứ nhất: $210\ \\text{lít}$; Thùng thứ hai: $150\ \\text{lít}$.'
        },
        'bai5': {
            'bieuthuc': '$125 \\times 64 \\times 8$',
            'buoc1': '$= (125 \\times 8) \\times 64$',
            'buoc2': '$= 1000 \\times 64$',
            'ans': '$= 64000$'
        }
    }
]

# Ma trận đáp án mục tiêu phân bố đều 3A, 3B, 3C, 3D cho 7 mã đề (không có chuỗi lặp > 2)
TARGET_KEYS = {
    '401': list('CADBACBDACDB'),
    '402': list('BDACDACBDABC'),
    '403': list('ACBDBDACBDCA'),
    '404': list('DBCACBDACBAD'),
    '405': list('BADCADBCDBCA'),
    '406': list('CDABDCADBCAB'),
    '407': list('ABCDBACBADDC')
}

def diversify_multiple_choice(raw_list):
    """
    Đảo vị trí các phương án A, B, C, D sao cho đáp án đúng chuyển tới vị trí TARGET_KEYS.
    Bảo toàn 100% tính đúng đắn toán học của câu hỏi và đáp án.
    """
    diversified_list = []
    for item in raw_list:
        md = item['ma_de']
        target_pattern = TARGET_KEYS[md]
        new_tn = []
        for q_idx, (q_text, a, b, c, d, orig_ans) in enumerate(item['raw_tn']):
            orig_opts = [a, b, c, d]
            orig_ans_idx = ord(orig_ans) - ord('A')
            correct_opt = orig_opts[orig_ans_idx]
            incorrect_opts = [opt for i, opt in enumerate(orig_opts) if i != orig_ans_idx]
            
            target_ans = target_pattern[q_idx]
            target_idx = ord(target_ans) - ord('A')
            
            new_opts = [None] * 4
            new_opts[target_idx] = correct_opt
            inc_iter = iter(incorrect_opts)
            for i in range(4):
                if new_opts[i] is None:
                    new_opts[i] = next(inc_iter)
            
            new_tn.append((q_text, new_opts[0], new_opts[1], new_opts[2], new_opts[3], target_ans))
        
        new_item = {
            'ma_de': md,
            'tn': new_tn,
            'bai1': item['bai1'],
            'bai1_ans': item['bai1_ans'],
            'bai2': item['bai2'],
            'bai3': item['bai3'],
            'bai4': item['bai4'],
            'bai5': item['bai5']
        }
        diversified_list.append(new_item)
    return diversified_list

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base_dir, f"TUAN_{WEEK_NUM:02d}")
    os.makedirs(out_dir, exist_ok=True)

    ma_de_list = diversify_multiple_choice(RAW_MA_DE_LIST)

    # 1. Render LaTeX
    tex_content = render_tex(WEEK_NUM, WEEK_TITLE, ma_de_list, grade=4)
    tex_path = os.path.join(out_dir, f"Phieu_Bai_Tap_Tuan_{WEEK_NUM:02d}_Toan4.tex")
    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(tex_content)
    print("Wrote:", tex_path)

    # 2. Render Markdown Đáp án
    md_content = render_markdown_answers(WEEK_NUM, WEEK_TITLE, TOPICS, ma_de_list, grade=4)
    md_path = os.path.join(out_dir, "DAP_AN_VA_THANG_DIEM.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print("Wrote:", md_path)

    # 3. Biên dịch và kiểm tra 14 trang
    success = compile_and_verify(WEEK_NUM, base_dir)
    if success:
        print("ALL 7 EXAM CODES COMPILED TO EXACTLY 14 PAGES!")
    else:
        print("Compilation failed or page count mismatch!")

if __name__ == "__main__":
    main()
