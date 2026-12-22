# Thẩm định Bài Hình 13

## 1. Thẩm định độ chặt chẽ

**Kết luận: hướng chứng minh đúng và đủ ý.** Tôi cũng kiểm bằng số: với R=2, P(−2;1), Q(2;3) thì H(−1,6; 1,2), M(−1,25; 0,75), N(−0,25; 0,75). Khi đó ∠AHB=90° và MN // AB.

Cần bổ sung các điều kiện vị trí sau (nên ghi bằng chữ nhỏ trong sơ đồ):

- **H nằm trong đoạn PQ, H ≠ P, Q.** Vì ∠PIQ = 90° nên chân đường cao từ I rơi vào trong đoạn PQ. Do đó H nằm trên nửa mặt phẳng chứa Ax, By, và H, P, Q cùng phía với AB. Điều này cho phép dùng "cùng chắn cung" ở ∠AHI = ∠API và ∠BHI = ∠BQI.
- **Tia HI nằm giữa HA, HB.** Vì I ∈ đoạn AB và H ∉ AB. Nhờ đó ∠AHB = ∠AHI + ∠BHI.
- **M ∈ đoạn PI, N ∈ đoạn IQ.** APHI nội tiếp có A, H ở hai phía của PI, nên hai đường chéo AH và PI cắt nhau trong đoạn. Tương tự với N. Do đó M ∈ tia IP, N ∈ tia IQ, M ∈ tia HA, N ∈ tia HB. Nhờ vậy ∠MIN = ∠PIQ, ∠MHN = ∠AHB, ∠IHN = ∠IHB, ∠AIM = ∠AIP.
- **∠IMN = ∠IHN (cùng chắn IN).** Cần M, H cùng phía với đường IQ. Điều này đúng vì M ∈ đoạn IP và H ∈ đoạn PQ nên cả hai cùng phía với P.
- **Góc so le trong.** Cần N và A khác phía đường PI. Điều này đúng vì Q và A khác phía PI, mà N ∈ đoạn IQ.

Các lỗi nhỏ về cách trình bày:

- Dòng "∠API + ∠BQI = ∠API + ∠AIP" cần ghi rõ lý do ∠BQI = ∠AIP. Đó là ∠BQI = 90° − ∠BIQ = ∠AIP (vì ∠AIP + ∠BIQ = 90°). Lý do này đủ, không cần thêm tam giác đồng dạng.
- "H thuộc nửa đường tròn (O)" chỉ là hệ quả phụ, không cần để chứng minh MN // AB.
- Câu 1 chưa có trong hai trang chia, nên phải thêm ở phần lời giải.

## 2. Sơ đồ phân tích đi lên

**Trang 1 (bước đệm):**
∠AHB = 90°
⇐ ∠AHI + ∠BHI = 90° (HI nằm giữa HA, HB)
⇐ ∠API + ∠BQI = 90° (APHI, BQHI nội tiếp)
⇐ ∠API = 90° − ∠AIP; ∠BQI = 90° − ∠BIQ; ∠AIP + ∠BIQ = 90°

**Trang 2 (đích):**
MN // AB
⇐ ∠IMN = ∠MIA (so le trong)
⇐ ∠IMN = ∠IHN (IMHN nội tiếp), rồi ∠IHN = ∠IHB = ∠IQB = ∠AIP = ∠MIA
⇐ I, H cùng nhìn MN dưới góc 90°: ∠MIN = 90° (gt), ∠MHN = ∠AHB = 90° (Trang 1)

## 3. Lời giải xuôi và barem (3,0đ)

**Câu 1 (1,0đ).**
- Ax ⊥ AB nên ∠PAI = 90°. (0,25)
- IH ⊥ PQ nên ∠PHI = 90°. (0,25)
- A, H cùng nhìn PI dưới góc 90° nên A, H thuộc đường tròn đường kính PI. (0,25)
- Vậy tứ giác APHI nội tiếp. (0,25)

**Câu 2 (2,0đ).**
- Tương tự (By ⊥ AB, IH ⊥ PQ), tứ giác BQHI nội tiếp đường tròn đường kính IQ. (0,25)
- Từ hai tứ giác nội tiếp: ∠AHI = ∠API và ∠BHI = ∠BQI. (0,25)
- Có ∠AIP + ∠BIQ = 90° (do ∠PIQ = 90°, A, I, B thẳng hàng). Suy ra ∠API = 90° − ∠AIP, ∠BQI = 90° − ∠BIQ = ∠AIP. Do đó ∠API + ∠BQI = 90°. (0,25)
- Vậy ∠AHB = ∠AHI + ∠BHI = 90° (tia HI nằm giữa HA, HB). (0,25)
- Có ∠MIN = ∠PIQ = 90° và ∠MHN = ∠AHB = 90°. Suy ra I, H thuộc đường tròn đường kính MN, tức IMHN nội tiếp. (0,25)
- Từ đó ∠IMN = ∠IHN (cùng chắn IN, M và H cùng phía IQ). (0,25)
- Có ∠IHN = ∠IHB = ∠IQB (BQHI nội tiếp) = ∠AIP (chứng minh trên) = ∠AIM. (0,25)
- Suy ra ∠IMN = ∠MIA ở vị trí so le trong (N và A khác phía IM). Vậy MN // AI, tức MN // AB. (0,25)

**Tổng: 1,0 + 2,0 = 3,0đ.**