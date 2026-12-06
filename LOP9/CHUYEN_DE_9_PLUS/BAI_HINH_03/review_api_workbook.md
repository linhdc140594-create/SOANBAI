# THẨM ĐỊNH BÀI BAI_HINH_03

**Kết luận chung:** Đề đúng, không mâu thuẫn, phù hợp mức luyện thi vào 10. Tôi đã kiểm tra thêm bằng số với B(0;0), C(4;0), A(1;3) (tam giác nhọn, AB < AC). Khi đó H(1;1), I(1;2), E(2;2), O(2;0), AE·AC = 6 = AB·AD, và IE ⊥ OE.

**Hai lưu ý nhỏ về đề:**
- Câu a đã xác định I là tâm đường tròn (ADHE), tức trung điểm AH. Câu c lại viết "Gọi I là trung điểm của AH", nên trùng lặp. Nên sửa thành "Với I là tâm đường tròn ở câu a, chứng minh IE là tiếp tuyến của (O)".
- Điều kiện AB < AC không dùng ở câu nào. Có thể giữ để hình vẽ không đối xứng, hoặc bỏ.

---

## 1. Thẩm định câu b

**Ý 1 (AE·AC = AB·AD):** Đúng. Hướng chuẩn là ΔAEB ∽ ΔADC (g.g), vì có Â chung và ∠AEB = ∠ADC = 90° (góc nội tiếp chắn nửa đường tròn (O)). Từ đó AE/AD = AB/AC, suy ra AE·AC = AB·AD.

**Ý 2 (ΔADE ∽ ΔACB):** Đúng, nhưng phải viết đúng thứ tự đỉnh. Từ AE·AC = AB·AD suy ra AD/AC = AE/AB. Cùng với Â chung, ta có **ΔADE ∽ ΔACB (c.g.c)**, tương ứng A↔A, **D↔C, E↔B**.

**Lỗi học sinh hay mắc:**
1. Viết ΔADE ∽ ΔABC (sai). Đúng phải là ΔACB.
2. Đổi tỉ lệ thức sai. Từ AE·AC = AB·AD phải suy ra AD/AC = AE/AB, không phải AD/AB = AE/AC.
3. Viết ΔAEB ∽ ΔADC rồi lấy tỉ số lệch đỉnh, ví dụ AE/AB = AD/AC. Tỉ số này vẫn đúng nhưng đúng "tình cờ", học sinh thường không giải thích được.
4. Dùng ∠ADE = ∠ACB mà không nói rõ tứ giác BDEC nội tiếp (góc ngoài bằng góc trong đối). Dùng được, nhưng khi đó phải nêu rõ lý do.

---

## 2. Thẩm định câu c

### 2.1 Cách 1: ∠IEO = ∠IEH + ∠HEO (qua F, ΔBHF)

Cách này **đúng**, nhưng dài và có chỗ cần bổ sung.

- ΔIEH cân tại I (IE = IH) là hợp lý, vì IE là trung tuyến ứng cạnh huyền của ΔAEH vuông tại E.
- ∠IHE = ∠BHF (đối đỉnh) cần H nằm giữa A và F, và H nằm giữa B và E. Điều này đúng vì H nằm trong tam giác nhọn, nhưng thường bị bỏ qua.
- ∠OBE = ∠FBH cần F nằm trên tia BC. Điều này đúng vì F nằm trong đoạn BC.
- Điểm yếu lớn nhất là **"tia EH nằm giữa EI và EO"** thường chỉ được khẳng định, không chứng minh.
- Cách này cần thêm hai tam giác cân và một tam giác vuông, tức là nhiều bước hơn cách 2.

### 2.2 Cách 2: ∠IEA + ∠OEC = 90°

Cách này **đúng, ngắn nhất và trực quan nhất**. Chuỗi suy luận:
- ΔIAE cân tại I nên ∠IEA = ∠IAE = ∠HAE = ∠FAC = 90° − ∠ACB (ΔAFC vuông tại F).
- ΔOEC cân tại O nên ∠OEC = ∠OCE = ∠ACB.
- Do đó ∠IEA + ∠OEC = 90°, và vì A, E, C thẳng hàng nên ∠IEO = 90°.

Ưu điểm:
- Chỉ dùng hai tam giác cân và ΔAFC vuông.
- Không cần góc đối đỉnh.
- Chỉ cần lập luận vị trí tia một lần, ở bước cuối.

Về cách viết "∠IEB + ∠OEB = 90°": đây thực chất là cách 1 (cùng cần EB nằm giữa EI và EO). Nó không ngắn hơn cách 1.

**Đề xuất:** dùng cách 2 làm lời giải chính và đưa cách 1 làm cách tham khảo.

### 2.3 Tia EH (tức tia EB) có luôn nằm giữa tia EI và tia EO không?

**Có, luôn đúng khi tam giác ABC nhọn.** Chứng minh:
- Vì H nằm trong tam giác nhọn nên I (trung điểm AH) và O (trung điểm BC) đều nằm cùng phía với B so với đường thẳng AC.
- ∠AEI và ∠CEO là các góc ở đáy của tam giác cân (IA = IE; OE = OC) nên đều **nhọn**.
- Vì BE ⊥ AC nên ∠AEB = ∠CEB = 90°.
- Suy ra tia EI nằm trong góc AEB (vì ∠AEI < 90°), và tia EO nằm trong góc BEC (vì ∠CEO < 90°).
- Hai góc AEB và BEC kề bù nên EB nằm giữa EI và EO. Đồng thời ∠IEO = 180° − ∠AEI − ∠CEO.

Với tam giác không nhọn (chẳng hạn tù tại A hoặc B), H ra ngoài tam giác và D, E không còn nằm trên cạnh. Khi đó mọi vị trí tia phải xét lại, nên giả thiết "nhọn" là cần thiết.

---

## 3. Sơ đồ phân tích đi lên

**Câu b (ý 1 và ý 2)**
```
ΔADE ∽ ΔACB (D↔C, E↔B)
        ↑  (c.g.c)
Â chung  và  AD/AC = AE/AB
        ↑  (hoán vị trung tỉ)
AE·AC = AB·AD
        ↑
AE/AD = AB/AC
        ↑
ΔAEB ∽ ΔADC (g.g)
        ↑
Â chung  và  ∠AEB = ∠ADC = 90°
        ↑
(góc nội tiếp chắn nửa đường tròn (O) đường kính BC)
```

**Câu c**
```
IE là tiếp tuyến của (O)
        ↑  (E ∈ (O))
IE ⊥ OE, tức ∠IEO = 90°
        ↑  (A, E, C thẳng hàng; I, O cùng phía AC)
∠IEA + ∠OEC = 90°
   ↑                          ↑
∠IEA = 90° − ∠ACB        ∠OEC = ∠ACB
   ↑                          ↑
∠IEA = ∠IAE = ∠FAC       ΔOEC cân tại O (OE = OC)
(ΔIAE cân: IE = IA)
   ↑
ΔAFC vuông tại F  ⇐  AH ⊥ BC tại F
                      ⇐  H là trực tâm ΔABC
                      ⇐  BE ⊥ AC, CD ⊥ AB
```

---

## 4. Lời giải xuôi và barem

### Câu b (1,0 đ)

| Nội dung | Điểm |
|---|---|
| D, E ∈ (O) đường kính BC nên ∠BDC = ∠BEC = 90°, suy ra ∠ADC = ∠AEB = 90° | 0,25 |
| Xét ΔAEB và ΔADC có Â chung, ∠AEB = ∠ADC = 90° nên ΔAEB ∽ ΔADC (g.g) | 0,25 |
| Suy ra AE/AD = AB/AC, nên AE·AC = AB·AD | 0,25 |
| Từ AE·AC = AB·AD suy ra AD/AC = AE/AB. Xét ΔADE và ΔACB có Â chung và AD/AC = AE/AB nên ΔADE ∽ ΔACB (c.g.c) | 0,25 |

*Lưu ý chấm:* viết ΔADE ∽ ΔABC thì trừ 0,25 ở ý cuối.

### Câu c (1,0 đ)

| Nội dung | Điểm |
|---|---|
| BE ⊥ AC, CD ⊥ AB và BE ∩ CD = H nên H là trực tâm ΔABC, suy ra AH ⊥ BC tại F. ΔAFC vuông tại F nên ∠FAC = 90° − ∠ACB | 0,25 |
| ΔAEH vuông tại E có I là trung điểm AH nên IE = IA. Suy ra ∠IEA = ∠IAE = ∠HAE = ∠FAC = 90° − ∠ACB | 0,25 |
| OE = OC (bán kính) nên ΔOEC cân tại O, suy ra ∠OEC = ∠OCE = ∠ACB | 0,25 |
| ∠IEA, ∠OEC đều nhọn; I, O cùng phía với B so với AC; A, E, C thẳng hàng nên ∠IEO = 180° − (∠IEA + ∠OEC) = 180° − 90° = 90°. Vậy IE ⊥ OE tại E ∈ (O), nên IE là tiếp tuyến của (O) | 0,25 |

*Lưu ý chấm:*
- Nếu học sinh làm theo cách 1, vẫn cho đủ điểm nếu có lập luận EB nằm giữa EI và EO. Thiếu lập luận này thì trừ 0,25.
- Nếu thiếu kết luận "E ∈ (O) nên IE là tiếp tuyến" thì trừ 0,25.