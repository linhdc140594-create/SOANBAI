# Thẩm định BAI_HINH_10

**Kết luận chung:** lời giải của bạn đúng hướng và đúng đáp số: OM = R√2, S_min = 2R². Có 3 chỗ cần bổ sung cho chặt chẽ.

## Các điểm cần sửa hoặc bổ sung

1. **Chứng minh MP = MC + CP.** Cần nói rõ C nằm giữa M và P. Vì ΔMOP vuông tại O và OC ⊥ MP, chân đường cao C nằm trong đoạn MP. Nếu không nêu điều này thì MP = MC + CP chưa có căn cứ.
2. **Lý do OC ⊥ MP.** MC là tiếp tuyến tại C và P ∈ MC nên OC ⊥ MP. Cần ghi rõ.
3. **Chứng minh M tồn tại.** Câu "OH < R < R√2" chưa đủ. Lập luận đúng như sau.
   - M thuộc tia đối của tia BA nên OM² = OH² + HM², với HM tăng liên tục và nghiêm ngặt từ HB đến +∞.
   - Do đó OM lấy mọi giá trị trong (R; +∞), mỗi giá trị đúng một lần.
   - Vì R√2 > R nên có duy nhất một điểm M thỏa OM = R√2.
4. **Nhận xét thêm:**
   - "Không cần hệ thức lượng cũ" là hợp lý, vì chương trình 2018 đã bỏ hệ thức h² = b'c'. Dùng tam giác đồng dạng là chuẩn.
   - Nên viết (MC + CP)² ≥ 4·MC·CP thay vì căn bậc hai, để tránh phải xét dấu.
5. **Kiểm tra đáp số bằng cách khác.** Đặt OM = x. Khi đó OP = xR/√(x² − R²) và S = OP·OM = Rx²/√(x² − R²). Tại x² = 2R² thì S = R·2R²/R = 2R². Kết quả khớp.

## Sơ đồ phân tích đi lên

**b1)** OK·OM = R²
⇐ OK/OC = OC/OM
⇐ ΔOKC ∼ ΔOCM
⇐ ∠OKC = ∠OCM = 90° và ∠O chung
⇐ OM ⊥ CD (OM là trung trực của CD) và MC là tiếp tuyến.

**b2)** S_MPQ nhỏ nhất
⇐ MP nhỏ nhất (vì S = R·MP)
⇐ MP = MC + CP với MC·CP = R² không đổi
⇐ MC = CP (đẳng thức)
⇐ MC = CP = R
⇐ ΔMCO vuông cân tại C
⇒ OM = R√2.

## Lời giải xuôi và barem

**Hình vẽ đúng:** 0,25 đ.

**a) (1,0 đ)**
- OC ⊥ MC (MC là tiếp tuyến), nên ∠OCM = 90°. (0,25)
- H là trung điểm của dây AB, d không qua O nên H ≠ O, suy ra OH ⊥ AB, tức ∠OHM = 90°. (0,25)
- H và C cùng nhìn đoạn OM dưới góc 90°, nên H, C thuộc đường tròn đường kính OM. (0,25)
- Vậy tứ giác OMCH nội tiếp. (0,25)

**b1) (0,75 đ)**
- MC = MD (tính chất hai tiếp tuyến cắt nhau) và OC = OD = R, nên OM là đường trung trực của CD. Do đó OM ⊥ CD tại K. (0,25)
- Xét ΔOKC và ΔOCM có ∠OKC = ∠OCM = 90° và ∠COM chung, nên ΔOKC ∼ ΔOCM (g-g). (0,25)
- Suy ra OK/OC = OC/OM, tức OK·OM = OC² = R². (0,25)

**b2) (1,5 đ)**
- MO là phân giác ∠PMQ (do MC = MD) và MO ⊥ PQ tại O. Vậy ΔMPQ cân tại M và O là trung điểm của PQ. Khi đó S_MPQ = 2S_MOP = 2·(1/2)·OC·MP = R·MP, vì OC ⊥ MP. (0,25)
- ΔMOP vuông tại O, OC ⊥ MP nên C nằm giữa M và P. Do đó MP = MC + CP. (0,25)
- Trong hai tam giác vuông MCO và OCP có ∠CMO = ∠COP, vì cùng phụ với ∠COM. Vậy ΔMCO ∼ ΔOCP (g-g). Suy ra MC/OC = OC/CP, tức MC·CP = R². (0,5)
- Ta có MP² = (MC + CP)² ≥ 4·MC·CP = 4R², nên MP ≥ 2R. Do đó S_MPQ = R·MP ≥ 2R². (0,25)
- Dấu "=" xảy ra ⇔ MC = CP. Kết hợp MC·CP = R² cho MC = R. Khi đó OM = √(OC² + MC²) = R√2. Điểm M tồn tại duy nhất như phần "bổ sung 3" ở trên. Vậy S_min = 2R² khi OM = R√2. (0,25)

**Tổng: 3,5 đ.**