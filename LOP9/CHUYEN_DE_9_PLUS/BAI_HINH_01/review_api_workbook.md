# Thẩm định BAI_HINH_01

**Kết luận:** đề đúng, không mâu thuẫn. Câu b2 chứng minh bằng góc nội tiếp được, nhưng rất dễ sai phía. Tôi đề xuất cách dùng đường song song (an toàn tuyệt đối), và vẫn kiểm chứng cách góc nội tiếp theo yêu cầu của bạn.

## 1. Kiểm chứng vị trí bằng tọa độ

Chọn A(0;0), B(4;0), C(0;3). Khi đó BC = 5, M là điểm đối xứng của A qua BC.

- M(72/25; 96/25), có BM = BA = 4.
- Lấy N(1;0), tức AN = 1. Khi đó P = (13/5; 24/5), I = (9/5; 12/5).
- AM có hướng (3;4), I = 0,6·(3;4) nên I ∈ AM. I nằm **giữa A và M**.
- Ngoài ra AM ⟂ BC, và BC là trung trực của AM (vì BA = BM, CA = CM).

**Đối với đường thẳng CN** (CI ⟂ NP vì CI là trung tuyến của tam giác cân CPN):
- A và I nằm **khác phía** đối với CN.
- Tứ giác nội tiếp đường tròn đường kính CN có thứ tự đỉnh **C – A – N – I** (CN là đường chéo).
- A và I cùng phía đối với AC, nên **∠CIA = ∠CNA** (cùng chắn cung CA).

**Đối với đường thẳng CP**:
- M và I nằm **cùng phía** đối với CP (đây là chỗ dễ nhầm).
- Tứ giác nội tiếp đường tròn đường kính CP có thứ tự **C – I – M – P** (CM và IP là hai đường chéo).
- I và P nằm khác phía đối với CM, nên **∠CIM + ∠CPM = 180°**. Tuyệt đối không viết ∠CIM = ∠CPM.

**Hệ quả (cách dùng 180°):**
- ∠CIA = ∠CNA (cùng chắn cung CA).
- ∠CIM = 180° − ∠CPM.
- Từ △CAN = △CMP suy ra ∠CNA = ∠CPM.
- Vậy ∠CIA + ∠CIM = ∠CNA + 180° − ∠CPM = 180°. Vì A và M khác phía đối với CI, nên A, I, M thẳng hàng.

**Cách dùng cặp góc "đối đỉnh":**
- ∠NIA = ∠NCA (cùng chắn cung NA; C, I cùng phía đối với AN).
- ∠PIM = ∠PCM (cùng chắn cung PM; C, I cùng phía đối với PM).
- ∠NCA = ∠PCM (do △CAN = △CMP).
- Vậy ∠NIA = ∠PIM. Vì A, M khác phía đối với NP, nên A, I, M thẳng hàng.

Cả hai cách đều đúng, nhưng phụ thuộc 3 điều kiện "cùng phía/khác phía" mà học sinh khó chứng minh được ở lớp 9. Nếu trình bày thì phải nêu các điều kiện đó, nên cách này rủi ro khi chấm.

**Khuyến nghị:** dùng cách vẽ NK ∥ BM (mục 3), không cần xét vị trí tứ giác nội tiếp.

## 2. Sơ đồ phân tích đi lên

**Câu a**
```
Tứ giác ACMB nội tiếp
      ↑
A, M ∈ đường tròn đường kính BC (tâm O là trung điểm BC)
      ↑
∠CAB = 90° (gt)   và   ∠CMB = 90° (BM ⊥ CM, BM là tiếp tuyến)
```

**Câu b1**
```
△CPN cân tại C
      ↑
CN = CP
      ↑
△CAN = △CMP (c.g.c)
      ↑
CA = CM (bán kính) ; ∠CAN = ∠CMP = 90° ; AN = MP (gt)
                          ↑
          ∠CMP = 180° − ∠CMB = 90° (M nằm giữa B và P)
```

**Câu b2**
```
AM đi qua trung điểm I của NP
      ↑
I là trung điểm của KM (K ∈ AM)
      ↑
NKPM là hình bình hành (đường chéo NP, KM)
      ↑
NK ∥ MP  và  NK = MP  (cùng hướng BM)
      ↑                      ↑
NK ∥ BM (cách vẽ)      NK = NA = MP
                              ↑
                   △ANK ∼ △ABM, mà BA = BM (hai tiếp tuyến)
```

## 3. Lời giải xuôi

**a)** Ta có ∠CAB = 90° (gt). Vì BM là tiếp tuyến của (C) tại M nên BM ⊥ CM, tức ∠CMB = 90°. Gọi O là trung điểm BC. Trong hai tam giác vuông CAB và CMB, các trung tuyến ứng với cạnh huyền cho OA = OM = OB = OC = BC/2. Vậy bốn điểm A, C, M, B cùng thuộc đường tròn tâm O, đường kính BC. Do A và M khác phía đối với BC nên ACMB là tứ giác lồi, hay tứ giác ACMB nội tiếp.

**b1)** M nằm giữa B và P nên ∠CMP = 180° − ∠CMB = 90° = ∠CAN. Xét △CAN và △CMP có:
- CA = CM (bán kính),
- ∠CAN = ∠CMP = 90°,
- AN = MP (gt).

Suy ra △CAN = △CMP (c.g.c), nên CN = CP. Vậy △CPN cân tại C.

**b2)** Gọi I là trung điểm NP. Qua N kẻ đường thẳng song song với BM, cắt AM tại K. Vì N thuộc đoạn AB nên K thuộc đoạn AM, và vectơ NK cùng hướng với BM, cũng cùng hướng với MP.

Theo tính chất hai tiếp tuyến cắt nhau (hoặc do CA = CM, ∠CAB = ∠CMB = 90°), ta có BA = BM. Từ NK ∥ BM suy ra △ANK ∼ △ABM. Do BA = BM nên NA = NK. Mà NA = MP (gt) nên NK = MP.

Tứ giác NKPM có NK ∥ MP, NK = MP và hai vectơ NK, MP cùng hướng, nên là hình bình hành. Hai đường chéo NP và KM cắt nhau tại trung điểm của mỗi đường, nên I (trung điểm NP) cũng là trung điểm KM. Vì K, M ∈ AM nên I ∈ AM.

Vậy đường thẳng AM đi qua trung điểm I của NP. ∎

*Kiểm tra số:* với số liệu ở mục 1, K = (0,72; 0,96) và NK = (−0,28; 0,96) = MP. Trung điểm KM = (1,8; 2,4) = I.