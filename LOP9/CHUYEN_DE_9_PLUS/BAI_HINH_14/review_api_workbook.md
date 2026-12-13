# Thẩm định Bài Hình 14

**Kết luận:** Đáp số đúng: **S_max = 2025R²**, đạt khi E là điểm chính giữa cung nhỏ BC. Tuy nhiên, đoạn chứng minh EB + EC = EM trong "hướng giải" có cặp tam giác bằng nhau bị ghi sai (xem mục 1). Phần b1 đúng.

## 1. Kiểm tra thứ tự tia và cặp tam giác bằng nhau

**Thứ tự điểm.** Trên (O): B(0°), E (trong khoảng 0°–120°), C(120°), A(180°), M(240°). Thứ tự B, E, C, M là đúng.

Hệ quả:
- E và B cùng phía dây CM nên ∠CEM = ∠CBM = 60°.
- Tia CB nằm giữa hai tia CE và CM, vì B nằm trên cung EM không chứa C.
- ∠ECB < 60° (bằng nửa số đo cung BE, mà cung BE < 120°).

**Dựng J.** Lấy J ∈ đoạn EM sao cho EJ = EC.
- EC < EM, vì trong △ECM có ∠EMC < 60° < ∠ECM. Vậy J nằm trong đoạn EM.
- △EJC đều (EJ = EC, ∠CEJ = 60°), nên CJ = CE và ∠ECJ = 60°.
- ∠ECM = ∠ECJ + ∠JCM = 60° + ∠JCM (tia CJ nằm trong góc ECM).
- ∠ECM = ∠ECB + ∠BCM = ∠ECB + 60°.
- Suy ra **∠JCM = ∠ECB**.

**Cặp tam giác đúng:** △CJM = △CEB (c-g-c) với CJ = CE, ∠JCM = ∠ECB, CM = CB. Các đỉnh tương ứng là C→C, J→E, M→B, nên **JM = EB**.

Từ đó EM = EJ + JM = EC + EB.

**Các chỗ sai trong hướng giải:**
- "△BCJ = △MCE" và "BJ = ME" đều sai, vì ∠BCJ ≠ ∠MCE.
- Cách ghi "∠BCJ = ∠BCM − ∠MCJ" làm tia CJ nằm giữa CB và CM, trái với thực tế.
- Cặp đúng là △CJM = △CEB.

**Kiểm chứng:** Định lý Ptolemy cho tứ giác BECM nội tiếp với BC = CM = BM cho EM·BC = EB·CM + EC·BM, tức EM = EB + EC. Kết quả trùng.

## 2. Sơ đồ phân tích đi lên

**Câu a:** BEFI nội tiếp ⇐ ∠BEF + ∠BIF = 180° ⇐ ∠AEB = 90° (góc nội tiếp chắn nửa đường tròn) và ∠FIB = 90° (CI ⊥ AB).

**Câu b1:** AE·AF = CB·CD
- ⇐ AE·AF = AI·AB (△AIF ~ △AEB) và AI·AB = AC² (△AIC ~ △ACB)
- ⇐ AC² = CB·CD (△CAD ~ △CBA)

**Câu b2:** S ≤ 2025R²
- ⇐ EB·EC ≤ R²
- ⇐ EB·EC ≤ (EB+EC)²/4 = EM²/4 và EM ≤ 2R
- ⇐ EB + EC = EM
- ⇐ dựng J ∈ EM, EJ = EC, chứng minh △CJM = △CEB
- ⇐ △BCM đều ⇐ AC = R ⇒ △OAC đều, CM đối xứng với CB qua AB

## 3. Lời giải xuôi và barem (3,5đ)

**a) (1,0đ)**
- Có ∠AEB = 90° (góc nội tiếp chắn nửa đường tròn); F ∈ AE nên ∠BEF = 90°. (0,25)
- Ix ⊥ AB nên ∠BIF = 90°. (0,25)
- ∠BEF + ∠BIF = 180°. (0,25)
- Hai góc đối nhau nên BEFI nội tiếp. (0,25)

**b1) (1,0đ)**
- △AIF ~ △AEB (góc A chung, ∠AIF = ∠AEB = 90°), nên AE·AF = AI·AB. (0,25)
- △AIC ~ △ACB (góc A chung, ∠AIC = ∠ACB = 90°), nên AC² = AI·AB. (0,25)
- △CAD ~ △CBA (∠ACD = ∠BCA = 90°, ∠CAD = ∠CBA vì cùng phụ ∠CAB), nên AC² = CB·CD. (0,25)
- Vậy AE·AF = AI·AB = AC² = CB·CD. (0,25)

**b2) (1,5đ)**
- AB = 2AC nên AC = R = OA = OC, △OAC đều, ∠ABC = 30°. (0,25)
- AB là trung trực của CM nên BC = BM, ∠CBM = 60°. Vậy △BCM đều, CB = CM = BM = R√3. (0,25)
- Thứ tự B, E, C, M nên ∠CEM = ∠CBM = 60°. Lấy J ∈ EM sao cho EJ = EC thì △ECJ đều. (0,25)
- Tia CB nằm giữa CE và CM, nên ∠JCM = ∠ECM − 60° = ∠ECM − ∠BCM = ∠ECB. (0,25)
- △CJM = △CEB (c-g-c) nên JM = EB, suy ra EM = EJ + JM = EC + EB. (0,25)
- EB·EC ≤ (EB+EC)²/4 = EM²/4 ≤ (2R)²/4 = R² (EM là dây nên EM ≤ 2R), do đó S ≤ 2025R². Dấu "=" khi EM = 2R, tức E đối xứng M qua O, chính là điểm chính giữa cung nhỏ BC (E ở 60°, EB = EC = R). **Max S = 2025R².** (0,25)

## Lưu ý cho sơ đồ tư duy
- Nhánh **Chốt:** ∠CEM = ∠CBM = 60°, △BCM đều, EB + EC = EM.
- Hình vẽ phải có thứ tự **B – E – C – A – M** trên đường tròn. Đây là chỗ học sinh hay nhầm.
- Ghi rõ tương ứng đỉnh: **C→C, J→E, M→B**.