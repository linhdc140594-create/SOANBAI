# THẨM ĐỊNH BAI_HINH_02

**Kết luận chung:** Đề đúng, đủ dữ kiện, không mâu thuẫn. Điều kiện "tam giác nhọn" quyết định tính chặt chẽ của cả hai câu. Nó bảo đảm H nằm **trong** tam giác, D nằm **giữa** B và C, E nằm trên đoạn AC, và M khác B, C. Dữ kiện R không dùng đến ở câu c.

---

## 1. Thẩm định câu b

**Có cần lưu ý trường hợp đặc biệt không? Có, và tam giác nhọn loại hết các trường hợp suy biến:**

| Rủi ro | Vì sao không xảy ra |
|---|---|
| M trùng B hoặc C (AB hay AC là đường kính) | Khi đó ∠C = 90° hoặc ∠B = 90°, trái giả thiết nhọn |
| H trùng B hoặc C | H = B ⇔ ∠B = 90°, trái giả thiết |
| B, C, H, M thẳng hàng | H nằm **bên trong** tam giác nhọn nên H ∉ BC. M ≠ B, C nằm trên (O) nên M ∉ BC (đường thẳng BC chỉ cắt (O) tại B, C). Vậy bốn điểm không thẳng hàng và BHCM là tứ giác thật |
| BM trùng CH (hai đường "song song" bị trùng nhau) | BM ≡ CH sẽ kéo theo C ∈ BM, tức BC ⊥ AB, trái ∠B < 90° |
| BC là đường kính nên OI suy biến | BC là đường kính ⇒ ∠A = 90°, trái giả thiết. Vậy O ∉ BC, ΔOBC tồn tại |

**Chứng minh I là trung điểm BC theo GDPT 2018:** Có OB = OC = R nên ΔOBC cân tại O. OI ⊥ BC tại I nên OI là đường cao ứng với đáy. Trong tam giác cân, đường cao ứng với đáy đồng thời là đường trung tuyến, nên IB = IC. Cách khác nếu muốn tự chứng minh: ΔOIB = ΔOIC (cạnh huyền – cạnh góc vuông, vì OB = OC và OI chung) ⇒ IB = IC.

**Hai điểm cần ghi rõ khi trình bày:**
- BM ⊥ AB vì ∠ABM là góc nội tiếp chắn nửa đường tròn.
- CH ⊥ AB vì H là trực tâm. Đề chỉ cho AD và BE cắt nhau tại H, nên cần viết "đường cao thứ ba kẻ từ C cũng đi qua H" (ba đường cao đồng quy).

---

## 2. Thẩm định câu c

### 2.1 So sánh hai cách chứng minh DH·DA = DB·DC

**Cách trực tiếp (nên dùng).** Xét ΔDBH và ΔDAC:
- ∠BDH = ∠ADC = 90°.
- ∠DBH = ∠EBC = 90° − ∠ACB (trong ΔBEC vuông tại E). Do H thuộc đoạn BE nên ∠DBH = ∠EBC.
- ∠DAC = 90° − ∠ACB (trong ΔADC vuông tại D).

Suy ra ∠DBH = ∠DAC, nên ΔDBH ∽ ΔDAC (g-g), do đó DB/DA = DH/DC, tức **DH·DA = DB·DC**.

**Cách kéo dài AD cắt (O) tại K.** Phải chứng minh D là trung điểm HK, tức ∠KBC = ∠KAC = ∠HBC rồi dùng tam giác cân BHK. Sau đó cần thêm ΔDBK ∽ ΔDAC (hoặc hệ thức hai dây cắt nhau, vốn không nằm trong yêu cầu cần đạt của Toán 9 GDPT 2018) để có DK·DA = DB·DC.

**Kết luận:** Cách trực tiếp hoàn toàn chặt chẽ, chỉ cần **một** cặp tam giác đồng dạng và không cần vẽ thêm. Điều kiện chặt chẽ duy nhất là H ∈ đoạn BE và H ∈ đoạn AD, và điều này đúng do tam giác nhọn. Cách kéo dài dài hơn khoảng gấp đôi và dễ mất điểm ở bước phụ.

### 2.2 Bất đẳng thức DB·DC ≤ BC²/4

Do tam giác nhọn nên D nằm giữa B và C, suy ra DB + DC = BC. Ta có:

4·DB·DC = (DB + DC)² − (DB − DC)² = BC² − (DB − DC)² ≤ BC².

Vì (DB − DC)² ≥ 0 nên DB·DC ≤ BC²/4. Cách này không cần gọi tên Cauchy.

### 2.3 Dấu "=" và vị trí điểm A

DB·DC = BC²/4 ⇔ DB = DC ⇔ D là trung điểm BC ⇔ D ≡ I.

- **(Thuận)** D ≡ I thì AI ⊥ BC. Qua I chỉ có một đường vuông góc với BC mà OI ⊥ BC nên A, I, O thẳng hàng, tức A thuộc đường trung trực của BC, suy ra AB = AC. Vì A thuộc cung lớn nên A là **điểm chính giữa cung lớn BC**.
- **(Đảo)** Nếu A là điểm chính giữa cung lớn BC thì AB = AC. Tam giác ABC cân tại A nên đường cao AD đồng thời là trung tuyến, do đó D ≡ I và DB = DC.

**Kiểm tra điều kiện nhọn tại vị trí này.** Cung lớn nên ∠BAC = ½·sđ(cung nhỏ BC) < 90°. Hai góc đáy bằng nhau và mỗi góc bằng (180° − ∠BAC)/2 = 90° − ∠BAC/2 < 90°. Vậy tam giác ABC có ba góc nhọn, vị trí A thỏa mãn điều kiện đề bài, và GTLN **đạt được**.

**Kết luận:** (DH·DA)max = BC²/4, đạt khi A là điểm chính giữa cung lớn BC.

---

## 3. Sơ đồ phân tích đi lên

**Câu b**
```
        I là trung điểm của HM
                 ⇑
   BHCM là hình bình hành  (hai đường chéo HM, BC cắt nhau
                 ⇑          tại trung điểm của mỗi đường;
                            I là trung điểm BC)
      BM // CH  và  CM // BH
                 ⇑
 BM ⊥ AB, CH ⊥ AB  và  CM ⊥ AC, BH ⊥ AC
                 ⇑
 ∠ABM = ∠ACM = 90° (nội tiếp chắn nửa (O))  và  H là trực tâm ΔABC
```

**Câu c**
```
          (DH·DA) lớn nhất
                 ⇑
          DB·DC lớn nhất = BC²/4
                 ⇑
 DH·DA = DB·DC   và   4·DB·DC = BC² − (DB − DC)² ≤ BC²
        ⇑                          ⇑
 ΔDBH ∽ ΔDAC (g-g)      dấu "=" ⇔ DB = DC ⇔ D ≡ I
                                   ⇔ AB = AC
                                   ⇔ A là điểm chính giữa cung lớn BC
```

---

## 4. Lời giải xuôi và barem

### Câu b (1,0 điểm)

**Bước 1 (0,25đ).** Ta có ∠ABM = 90° (góc nội tiếp chắn nửa đường tròn) nên BM ⊥ AB. H là trực tâm ΔABC nên CH ⊥ AB. Do đó BM // CH.

**Bước 2 (0,25đ).** Tương tự, ∠ACM = 90° nên CM ⊥ AC. Lại có BH ⊥ AC (BE là đường cao). Do đó CM // BH.

**Bước 3 (0,25đ).** Tứ giác BHCM có BM // CH và CM // BH nên là hình bình hành. Tam giác ABC nhọn nên H nằm trong tam giác, H ∉ BC, và M ≠ B, C, nên tứ giác không suy biến.

**Bước 4 (0,25đ).** Xét ΔOBC có OB = OC = R nên cân tại O. OI ⊥ BC nên OI là đường cao, đồng thời là trung tuyến, suy ra I là trung điểm BC. Trong hình bình hành BHCM, hai đường chéo BC và HM cắt nhau tại trung điểm của mỗi đường. Vậy trung điểm của BC, tức I, cũng là trung điểm của HM. ∎

### Câu c (1,0 điểm)

**Bước 1 (0,25đ).** Xét ΔDBH và ΔDAC có ∠BDH = ∠ADC = 90°. Mặt khác ∠DBH = 90° − ∠ACB = ∠DAC (cùng phụ với ∠ACB, theo ΔBEC và ΔADC vuông). Suy ra ΔDBH ∽ ΔDAC (g-g).

**Bước 2 (0,25đ).** Từ đó DB/DA = DH/DC, suy ra DH·DA = DB·DC.

**Bước 3 (0,25đ).** Do D nằm giữa B và C nên DB + DC = BC. Ta có 4·DB·DC = (DB + DC)² − (DB − DC)² ≤ BC². Vậy DH·DA = DB·DC ≤ BC²/4.

**Bước 4 (0,25đ).** Dấu "=" xảy ra ⇔ DB = DC ⇔ D ≡ I ⇔ AB = AC ⇔ A là điểm chính giữa cung lớn BC. Khi đó ΔABC cân tại A, ∠A < 90° nên hai góc đáy đều nhọn, thỏa mãn đề bài.

**Kết luận:** (DH·DA)max = BC²/4 khi A là điểm chính giữa cung lớn BC. ∎

---

**Lưu ý chấm:**
- Nếu thang điểm thật của câu c chỉ là 0,5đ, gộp bước 1–2 thành 0,25đ và bước 3–4 thành 0,25đ.
- Nên trừ 0,25đ nếu học sinh quên kiểm tra tam giác nhọn tại vị trí A cực trị.
- Nên trừ 0,25đ nếu học sinh kết luận "DB = DC ⇒ A chính giữa cung" mà không nói rõ D ≡ I.