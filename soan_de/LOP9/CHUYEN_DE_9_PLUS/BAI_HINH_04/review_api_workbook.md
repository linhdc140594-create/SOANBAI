# THẨM ĐỊNH BÀI HÌNH BAI_HINH_04

## 0. Kết luận nhanh

| Hạng mục | Kết quả |
|---|---|
| Đề bài | Đúng, đủ dữ kiện. Điều kiện AB < AC **không cần dùng** (chỉ để hình vẽ không đối xứng). |
| Câu b (hướng chứng minh đề xuất) | **Đúng**, nhưng phải bổ sung hai điều kiện "cùng phía" khi dùng góc nội tiếp và điều kiện "tia KL nằm trong ∠AKB, tia KI nằm trong ∠BKC". |
| Câu c, Cách 1 | **Đúng và chặt chẽ**, ngắn hơn Cách 2. Bắt buộc phải thêm bước kiểm tra tia IH nằm trong ∠LIK. |
| Câu c, kết luận "tâm nội tiếp" | **Chỉ cần hai đường phân giác trong** (KH và IH). Phân giác thứ ba là hệ quả. |

---

## 1. Thẩm định câu b

**Các sự kiện hình học nền** (do ΔABC nhọn):
- Các chân đường cao I, K, L nằm **bên trong** các cạnh BC, CA, AB.
- H nằm trong ΔABC và nằm giữa A–I, B–K, C–L.

**Kiểm tra từng bước:**

1. **AKHL nội tiếp.** ∠AKH = ∠ALH = 90°, nên A, K, H, L cùng thuộc đường tròn đường kính AH. Bước này **phải được chứng minh**, vì câu a chưa có. Nên ghi rõ trong bài.
2. **∠AKL = ∠AHL.** Thứ tự các đỉnh trên đường tròn là A, L, H, K, nên AL là một cạnh của tứ giác lồi nội tiếp. K và H nằm **cùng phía** với AL nên hai góc nội tiếp cùng chắn cung AL bằng nhau. ✔
3. **∠IKC = ∠IHC.** Tứ giác C, I, H, K có IC là cạnh, K và H cùng phía với IC. ✔
4. **∠AHL = ∠IHC** (đối đỉnh). Điều này đúng vì H nằm giữa A và I, đồng thời nằm giữa L và C. ✔

   Từ các bước 2, 3, 4 suy ra **∠AKL = ∠IKC**. ✔

5. **Chỗ cần kiểm tra kỹ nhất: tia KB nằm giữa hai tia KL và KI.**
   - Hai tia KA và KC đối nhau. Vì L ∈ cạnh AB nên tia KL nằm **trong** ∠AKB, và ∠LKB = 90° − ∠AKL (do ∠AKB = 90°).
   - Vì I ∈ cạnh BC nên tia KI nằm **trong** ∠BKC, và ∠IKB = 90° − ∠IKC.
   - Hai tia KL, KI cùng thuộc nửa mặt phẳng bờ AC chứa B, nằm về hai phía của đường thẳng KB. Tính từ tia KA, các tia xếp theo thứ tự KA, KL, KB, KI, KC với số đo góc lần lượt là ∠AKL < 90° = ∠AKB < 180° − ∠IKC. Do đó tia KB nằm giữa KL và KI.
   - Vậy ∠LKB = ∠IKB và KB là phân giác trong của ∠LKI. ✔

   Nhận xét của bạn ("hai tia KL, KI nằm về hai phía của BK và cùng thuộc một nửa mặt phẳng bờ AC") là **đúng và đủ**. Nên diễn đạt bằng thứ tự tia KA, KL, KB, KI, KC để học sinh khó mắc lỗi hơn.

---

## 2. Thẩm định câu c

### 2.1. Cách 1 (qua ∠LBH = ∠KCH)

- ∠LIH = ∠LBH. Tứ giác B, I, H, L có LH là cạnh, I và B cùng phía với LH. ✔
- ∠KIH = ∠KCH. Tứ giác C, I, H, K có KH là cạnh, I và C cùng phía với KH. ✔
- ∠LBH = ∠ABK = 90° − ∠BAC, vì tia BH trùng tia BK và L thuộc tia BA. ∠KCH = ∠ACL = 90° − ∠BAC. Hai góc này bằng nhau. ✔
- Suy ra ∠LIH = ∠KIH.

**Lỗ hổng cần vá.** Hai góc bằng nhau **chưa** suy ra được IH là phân giác trong, vì còn phải biết L và K ở hai phía của đường thẳng IH. Nếu L, K cùng phía thì hai tia IL, IK trùng nhau. Phần bù như sau:
- B và C ở hai phía của đường thẳng AI (vì I nằm giữa B và C).
- L ∈ đoạn AB nên L cùng phía với B. K ∈ đoạn AC nên K cùng phía với C. Vậy L và K nằm **hai phía** của đường thẳng AI, tức đường thẳng IH.
- Hai góc ∠LIH, ∠KIH bằng nhau và đều nhọn (∠LIH = ∠LBH nhọn), nên tổng nhỏ hơn 180°. Do đó tia IH nằm trong ∠LIK, tức IH là **phân giác trong**. ✔

### 2.2. Cách 2 (tương tự câu b)

- ∠BIL = ∠BHL (BIHL nội tiếp) và ∠CIK = ∠CHK (CIHK nội tiếp).
- ∠BHL = ∠CHK (đối đỉnh), nên ∠BIL = ∠CIK.
- Rồi ∠LIH = 90° − ∠BIL = 90° − ∠CIK = ∠KIH, kèm kiểm tra vị trí tia.

### 2.3. So sánh

| Tiêu chí | Cách 1 | Cách 2 |
|---|---|---|
| Dùng cả BIHL và CIHK | ✔ | ✔ |
| Số bước | Ít hơn (không cần góc đối đỉnh, không cần "90° − …") | Nhiều hơn |
| Kiến thức thêm | "Cùng phụ ∠A" | Góc đối đỉnh |
| Song song với câu b | Không | Có (cùng mô-típ) |

**Nhận xét:** Cách 1 **ngắn g