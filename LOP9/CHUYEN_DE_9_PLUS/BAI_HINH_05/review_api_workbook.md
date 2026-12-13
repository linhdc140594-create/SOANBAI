# Thẩm định BAI_HINH_05

**Kết luận:** Đề đúng. Các hướng chứng minh bạn đưa ra đều đúng, nhưng chặt chẽ tuyệt đối thì phải bổ sung một **bổ đề vị trí** (mục 0). Bổ đề này trả lời câu hỏi "ΔCDI có luôn nhọn không?" và cho biết N, K, H nằm ở đâu. Nhờ đó các cặp góc "cùng chắn cung" và các điều kiện "hai phía" mới có căn cứ. Cặp tứ giác nội tiếp ở câu c (CKMH và INMK) đều không suy biến. Tứ giác HKMI là suy biến vì H, M, I thẳng hàng, và lời giải dưới đây không dùng nó.

---

## 0. Bổ đề vị trí

Vì AB ⊥ CD tại H nên CD là đường kính và H nằm giữa C, D (H là trung điểm dây AB, H nằm trong đường tròn).

1. **N nằm giữa D và I (thứ tự D, N, I).**
   - Đoạn CN cắt đường thẳng AB tại M, nên C và N khác phía AB. D cũng khác phía C so với AB, nên N và D cùng phía AB.
   - N, M cùng phía CD (N thuộc tia CM, C ∈ CD) và A cùng phía đó. Vậy tia DN nằm trong nửa mặt phẳng bờ CD chứa A, nên I thuộc tia HA.
   - I thuộc đường thẳng DN, nằm trên AB, mà D và N cùng phía AB. Do đó I không nằm giữa D và N, tức N nằm giữa D và I.
   - (DN không song song AB, vì nếu song song thì DN ⊥ CD, DN là tiếp tuyến, vô lý.)

2. **ΔCDI nhọn.**
   - ∠ICD và ∠IDC là góc nhọn của các tam giác vuông IHC, IHD (H nằm giữa C, D).
   - ∠CID = ∠CIN, là góc nhọn của tam giác vuông CNI (N nằm trên tia ID, theo ý 1).

3. **Hệ quả.**
   - H ∈ đoạn CD, N ∈ đoạn DI.
   - Chân đường cao K của D thuộc đoạn CI, vì ΔCDI nhọn.
   - M là trực tâm nên nằm **trong** ΔCDI.

   Cũng có thể kiểm tra bằng số: HM·HI = HC·HD = HA² > HM². Vì HM < HA nên HI > HA > HM.

4. **Các cặp điểm khác phía** (do ba đường cao là các cevian cắt tam giác):
   - C, D khác phía HI, nên K (≠ I, trên CI) cùng phía C và N (≠ I, trên DI) cùng phía D. Vậy **K, N khác phía HI**.
   - Đường DK chia ΔCDI thành ΔDCK và ΔDKI, nên **H, N khác phía DK**.
   - Đường CN chia ΔCDI thành ΔCND và ΔCNI, nên **H, K khác phía CN**.

---

## 1. Sơ đồ phân tích đi lên

**Câu b:** CM·CN = CK·CI
⇐ CM/CI = CK/CN
⇐ ΔCMK ∼ ΔCIN
⇐ ∠CKM = ∠CNI = 90° và góc C chung
⇐ DM ⊥ CI tại K
⇐ M là trực tâm ΔCDI (IH ⊥ CD, CN ⊥ DI).

**Câu c:** M là tâm nội tiếp ΔHKN
⇐ HM và KM là phân giác trong của ∠KHN và ∠HKN.
- HM là phân giác ⇐ ∠MHN = ∠MHK (và K, N khác phía HI)
  ⇐ ∠MDN = ∠MCK, cùng bằng 90° − ∠CID
  ⇐ DNMH nội tiếp (câu a) và CKMH nội tiếp.
- KM là phân giác ⇐ ∠MKH = ∠MKN (và H, N khác phía DK)
  ⇐ ∠MCH = ∠MIN, cùng bằng 90° − ∠CDI
  ⇐ CKMH nội tiếp và INMK nội tiếp.

---

## 2. Lời giải và barem

**a) (1,0đ)**
- CD là đường kính, N ∈ (O), N 