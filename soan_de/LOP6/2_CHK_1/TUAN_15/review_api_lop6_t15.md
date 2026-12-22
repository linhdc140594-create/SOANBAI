# Kiểm chứng và chuẩn hóa Câu 14, Tuần 15 (cả 4 mã)

Tôi đã giải lại cả 4 mã và thử lại từng nghiệm bằng cách thay trực tiếp vào đề. Đề của cả 4 mã đều hợp lệ và có đáp số nguyên đẹp.

## Bài 1 (Buổi 1): tìm số nguyên n

**Ý tưởng chung:** tách 3n + a = 3(n + b) + r với r là hằng số. Khi đó (n + b) chia hết cho r, tức là (n + b) ∈ Ư(r).

| Mã | Biến đổi | Ước cần xét | n + b nhận giá trị | **Tập nghiệm n** |
|---|---|---|---|---|
| 101 | 3n+11 = 3(n+2) + 5 | (n+2) ∈ Ư(5) | ±1; ±5 | **{−7; −3; −1; 3}** |
| 102 | 3n+14 = 3(n+3) + 5 | (n+3) ∈ Ư(5) | ±1; ±5 | **{−8; −4; −2; 2}** |
| 103 | 3n+10 = 3(n+1) + 7 | (n+1) ∈ Ư(7) | ±1; ±7 | **{−8; −2; 0; 6}** |
| 104 | 3n+19 = 3(n+4) + 7 | (n+4) ∈ Ư(7) | ±1; ±7 | **{−11; −5; −3; 3}** |

**Lời giải mã 101:**
- Ta có 3n + 11 = 3(n + 2) + 5.
- Vì 3(n + 2) chia hết cho (n + 2) nên (3n + 11) chia hết cho (n + 2) khi và chỉ khi 5 chia hết cho (n + 2).
- Suy ra n + 2 ∈ Ư(5) = {−5; −1; 1; 5}, nên n ∈ {−7; −3; −1; 3}.
- Thử lại: n = −7 cho −10 : (−5) = 2; n = −3 cho 2 : (−1) = −2; n = −1 cho 8 : 1 = 8; n = 3 cho 20 : 5 = 4. Cả 4 giá trị đều thỏa mãn.

**Lưu ý chặt chẽ:** ở các mã này, n + b = 0 không nằm trong Ư(5) hay Ư(7), nên không cần loại trường hợp ước bằng 0. Học sinh phải lấy cả ước âm, vì n là số nguyên.

## Bài 2 (Buổi 2): tìm các cặp số nguyên (x; y)

**Ý tưởng chung:** đưa về dạng tích (x + a)(y + b) = 7, bằng cách cộng thêm ab vào hai vế. Phương trình dạng xy + bx + ay = c thành (x + a)(y + b) = c + ab.

| Mã | Biến đổi | Phương trình tích |
|---|---|---|
| 101 | xy+2x+3y+6 = 1+6 | (x+3)(y+2) = 7 |
| 102 | xy+3x+2y+6 = 1+6 | (x+2)(y+3) = 7 |
| 103 | xy+2x+5y+10 = −3+10 | (x+5)(y+2) = 7 |
| 104 | xy+3x+4y+12 = −5+12 | (x+4)(y+3) = 7 |

Vì 7 là số nguyên tố, hai thừa số (đều là số nguyên) chỉ nhận các cặp (1; 7), (7; 1), (−1; −7), (−7; −1).

**Tập nghiệm (x; y):**
- **Mã 101:** (−2; 5), (4; −1), (−4; −9), (−10; −3)
- **Mã 102:** (−1; 4), (5; −2), (−3; −10), (−9; −4)
- **Mã 103:** (−4; 5), (2; −1), (−6; −9), (−12; −3)
- **Mã 104:** (−3; 4), (3; −2), (−5; −10), (−11; −4)

**Thử lại mã 101:**
- (−2; 5): −10 − 4 + 15 = 1
- (4; −1): −4 + 8 − 3 = 1
- (−4; −9): 36 − 8 − 27 = 1
- (−10; −3): 30 − 20 − 9 = 1

Các mã 102, 103, 104 tôi cũng đã thử lại tương tự và tất cả đều đúng.

**Bảng lập cho mã 101:**

| x+3 | 1 | 7 | −1 | −7 |
|---|---|---|---|---|
| y+2 | 7 | 1 | −7 | −1 |
| x | −2 | 4 | −4 | −10 |
| y | 5 | −1 | −9 | −3 |

## Tính chặt chẽ ở lớp 6

- Chỉ dùng kiến thức SGK 2018: quan hệ chia hết và ước trong tập số nguyên ℤ, quy tắc dấu, đưa về tích bằng một số nguyên. Không dùng bất đẳng thức hay kiến thức ngoài chương trình.
- Cần ghi rõ “vì x, y ∈ ℤ nên (x + a), (y + b) ∈ ℤ và là ước của 7”.
- Lỗi thường gặp: quên ước âm, nên chỉ ra 2 nghiệm thay vì 4. Một lỗi nữa là cộng sai hằng số khi nhóm (ví dụ quên +6 hay +10 hay +12 ở vế phải).

## Barem đề xuất (mỗi bài 0,5đ)

**Bài 1:**
- **0,25đ:** tách đúng 3n + a = 3(n + b) + r và lập luận (n + b) ∈ Ư(r).
- **0,25đ:** liệt kê đủ 4 ước (cả âm), tìm đủ 4 giá trị n và kết luận. Thiếu một giá trị thì trừ 0,125đ, thiếu từ hai giá trị trở lên thì không cho điểm phần này.

**Bài 2:**
- **0,25đ:** biến đổi đúng về (x + a)(y + b) = 7.
- **0,25đ:** lập luận 7 có 4 cặp ước, lập bảng, tìm đủ 4 cặp (x; y) và kết luận. Đúng 3 cặp thì cho 0,125đ, từ 2 cặp trở xuống thì không cho điểm phần này.

**Ghi chú chấm:** nếu học sinh không thử lại nhưng suy luận “khi và chỉ khi” đúng thì không trừ điểm. Nếu chỉ dùng “suy ra” (một chiều) mà không thử lại thì trừ 0,125đ ở bước kết luận.