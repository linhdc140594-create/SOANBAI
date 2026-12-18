# PHẢN BIỆN & LỜI GIẢI CHUẨN API (`claude-sonnet-5-5`) — LOP7 TUẦN 16

## Buổi 1 – Câu 14 (0,5đ) & Buổi 2 – Câu 14 (0,5đ)

**Bài 1.** Cho a/b = c/d (a, b, c, d ≠ 0). Chứng minh (a²+b²)/(c²+d²) = ab/(cd).

*Lưu ý phản biện:* cần c²+d² ≠ 0 (đúng vì c, d ≠ 0) và cd ≠ 0 (đúng) nên các biểu thức đều xác định.

**Lời giải**

Đặt a/b = c/d = k (k ≠ 0 vì a, c ≠ 0). Khi đó a = bk, c = dk. (0,25đ)

Ta có:
- a²+b² = b²k² + b² = b²(k²+1) (0,25đ)
- c²+d² = d²(k²+1) (0,25đ)

Vì d² ≠ 0 và k²+1 > 0 nên c²+d² ≠ 0, do đó

(a²+b²)/(c²+d²) = b²(k²+1) / [d²(k²+1)] = b²/d². (0,25đ)

Mặt khác:

ab/(cd) = (bk·b)/(dk·d) = b²k/(d²k) = b²/d² (vì k ≠ 0). (0,25đ)

Vậy (a²+b²)/(c²+d²) = ab/(cd). (0,25đ)

*Cách khác (tính chất dãy tỉ số bằng nhau):* từ a/b = c/d suy ra a/c = b/d = t, nên a² / c² = b²/d² = ab/(cd) = t². Áp dụng dãy tỉ số bằng nhau: (a²+b²)/(c²+d²) = a²/c² = ab/(cd). Cách này đòi hỏi chỉ rõ các tỉ số bằng nhau nên cách đặt k ở trên chặt chẽ hơn.

**Bài 2.** Tìm GTNN của A = |x−2| + |x−7| + 3.

**Lời giải**

Áp dụng |m| + |n| ≥ |m + n|, dấu "=" xảy ra khi m·n ≥ 0.

Ta có |x−2| + |x−7| = |x−2| + |7−x| ≥ |(x−2) + (7−x)| = 5. (0,25đ)

Suy ra A ≥ 5 + 3 = 8. (0,25đ)

Dấu "=" xảy ra khi (x−2)(7−x) ≥ 0, tức là 2 ≤ x ≤ 7. (0,25đ)

*Kiểm tra:* với x = 2 thì A = 0 + 5 + 3 = 8. Đúng.

Vậy GTNN của A bằng 8, đạt được khi và chỉ khi 2 ≤ x ≤ 7. (0,25đ)

*Lưu ý:* điều kiện dấu "=" là cả một đoạn [2; 7], không phải một giá trị x duy nhất. Nếu chỉ ghi x = 2 hoặc x = 7 thì thiếu nghiệm.

---

## Buổi 2 – Câu 13 (2,0đ – Hình học Tam giác cân)

**Đề bài (Toán 7, chương trình GDPT 2018):** ΔABC cân tại A (góc A < 90°), M là trung điểm BC.

**Phản biện đề:** Điều kiện "∠A < 90°" không cần thiết cho chứng minh, vì tam giác cân có hai góc đáy luôn nhọn. Nó chỉ đảm bảo hình vẽ quen thuộc. Khi vẽ ta có E nằm trên đoạn AB và F nằm trên đoạn AC. Thực ra, do hai góc đáy B, C nhọn nên chân đường vuông góc E, F luôn nằm trong đoạn AB, AC, kể cả khi A ≥ 90°. Vậy điều kiện này không ảnh hưởng đến lời giải.

---

## a) Chứng minh ΔABM = ΔACM, AM ⊥ BC, AM là phân giác ∠BAC

**Xét ΔABM và ΔACM có:**
- AB = AC (ΔABC cân tại A) **(0,25đ)**
- MB = MC (M là trung điểm BC) **(0,25đ)**
- AM là cạnh chung **(0,25đ)**

⇒ ΔABM = ΔACM (c.c.c) **(0,25đ)**

**Suy ra AM ⊥ BC:**
Từ ΔABM = ΔACM ⇒ ∠AMB = ∠AMC (hai góc tương ứng) **(0,25đ)**.
Mà ∠AMB + ∠AMC = 180° (hai góc kề bù) nên ∠AMB = ∠AMC = 90°, tức AM ⊥ BC **(0,25đ)**.

**Suy ra AM là phân giác:**
Cũng từ hai tam giác bằng nhau, ∠BAM = ∠CAM (hai góc tương ứng). Tia AM nằm giữa hai tia AB, AC (vì M thuộc đoạn BC) nên AM là tia phân giác của ∠BAC **(0,25đ)**.

---

## b) Chứng minh ΔMBE = ΔMCF, ME = MF và EF // BC

**Chứng minh ΔMBE = ΔMCF:**
Xét hai tam giác vuông MBE (vuông tại E) và MCF (vuông tại F):
- MB = MC (giả thiết) **(0,25đ)**
- ∠B = ∠C (ΔABC cân tại A) **(0,25đ)**

⇒ ΔMBE = ΔMCF (cạnh huyền – góc nhọn) **(0,25đ)**

**Suy ra ME = MF** (hai cạnh tương ứng) **(0,25đ)**.
Đồng thời BE = CF (hai cạnh tương ứng).

**Chứng minh EF // BC:**
Cách 1 (dùng tỉ lệ, phù hợp với lớp 7 vì không cần định lý Talet):
Có AB = AC và BE = CF.
E nằm trên đoạn AB (vì ∠B nhọn) nên AE = AB − BE. Tương tự AF = AC − CF.
Do đó AE = AF **(0,25đ)**.
Vậy ΔAEF cân tại A, suy ra ∠AEF = (180° − ∠A)/2 **(0,25đ)**.
Mà ΔABC cân tại A nên ∠ABC = (180° − ∠A)/2.
Do đó ∠AEF = ∠ABC, hai góc ở vị trí đồng vị ⇒ EF // BC **(0,25đ)**.

Cách 2 (dùng kết quả câu a): Do AE = AF và ∠EAM = ∠FAM nên AM là phân giác của góc đỉnh A trong tam giác cân AEF, suy ra AM ⊥ EF. Mà AM ⊥ BC nên EF // BC (cùng vuông góc với AM).

---

## Gợi ý barem tổng

| Phần | Điểm |
|---|---|
| a) c.c.c (3 yếu tố + kết luận) | 1,0 |
| a) AM ⊥ BC | 0,5 |
| a) Phân giác | 0,25 |
| b) ΔMBE = ΔMCF | 0,75 |
| b) ME = MF | 0,25 |
| b) AE = AF, EF // BC | 0,75 |
| **Tổng** | **3,5** (có thể quy đổi về thang 10 theo phân phối đề) |

**Lưu ý chấm:** Học sinh phải nêu rõ "cạnh huyền – góc nhọn" khi chứng minh hai tam giác vuông bằng nhau. Nếu thiếu lập luận E nằm giữa A và B (để có AE = AB − BE) thì trừ 0,25đ. Cách 2 cho điểm tương đương.

---

