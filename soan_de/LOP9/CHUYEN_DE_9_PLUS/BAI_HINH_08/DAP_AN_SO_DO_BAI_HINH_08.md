# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 08
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho tam giác $ABC$ nhọn ($AB < AC$). Đường tròn $(O)$ đường kính $BC$ cắt $AB, AC$ lần lượt tại $E$ và $D$; $BD$ cắt $CE$ tại $H$, $AH$ cắt $BC$ tại $I$. Từ $A$ kẻ hai tiếp tuyến $AM, AN$ của đường tròn $(O)$ ($M, N$ là các tiếp điểm).
- **a)** Chứng minh tứ giác $AEHD$ nội tiếp.
- **b)** Chứng minh $AB \cdot BE = BI \cdot BC$, từ đó suy ra $AB \cdot BE + AC \cdot CD = BC^2$.
- **c)** *(Phân hóa 9+ — Phương án A đã duyệt)* Chứng minh ba điểm $M, H, N$ thẳng hàng.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 4,00 ĐIỂM)

### Câu a) Chứng minh tứ giác $AEHD$ nội tiếp (1,00 điểm)
- Vẽ hình đúng, rõ ràng phục vụ câu a). **(0,25đ)**
- Vì $E, D \in (O)$ đường kính $BC$ nên $\widehat{BEC} = \widehat{BDC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn).
  Suy ra $CE \perp AB$ tại $E \Rightarrow \widehat{AEH} = 90^\circ$. **(0,25đ)**
- Tương tự $BD \perp AC$ tại $D \Rightarrow \widehat{ADH} = 90^\circ$. **(0,25đ)**
- Xét tứ giác $AEHD$ có $\widehat{AEH} + \widehat{ADH} = 90^\circ + 90^\circ = 180^\circ$ nên tứ giác $AEHD$ nội tiếp đường tròn (đường kính $AH$). **(0,25đ)**

---

### Câu b) Chứng minh $AB \cdot BE = BI \cdot BC$ và $AB \cdot BE + AC \cdot CD = BC^2$ (1,50 điểm)
1. Trong $\triangle ABC$, hai đường cao $BD$ và $CE$ cắt nhau tại $H \Rightarrow H$ là trực tâm của $\triangle ABC$.
   Do đó $AH \perp BC$ tại $I \Rightarrow \widehat{BIA} = \widehat{CIA} = 90^\circ$. **(0,25đ)**
2. Xét $\triangle BIA$ và $\triangle BEC$ có:
   - $\widehat{BIA} = \widehat{BEC} = 90^\circ$;
   - $\widehat{B}$ chung (do $\triangle ABC$ nhọn nên $E$ thuộc cạnh $AB$, $I$ thuộc cạnh $BC$).
   Suy ra $\triangle BIA \backsim \triangle BEC$ (g-g). **(0,25đ)**
3. Từ đồng dạng suy ra $\dfrac{BI}{BE} = \dfrac{BA}{BC} \Rightarrow AB \cdot BE = BI \cdot BC$. **(0,25đ)**
4. Tương tự, xét $\triangle CIA$ và $\triangle CDB$ có $\widehat{CIA} = \widehat{CDB} = 90^\circ$ và $\widehat{C}$ chung, suy ra $\triangle CIA \backsim \triangle CDB$ (g-g). **(0,25đ)**
5. Suy ra $\dfrac{CI}{CD} = \dfrac{CA}{CB} \Rightarrow AC \cdot CD = CI \cdot BC$. **(0,25đ)**
6. Vì $\triangle ABC$ nhọn nên chân đường cao $I$ nằm giữa $B$ và $C$ ($BI + CI = BC$). Cộng vế theo vế hai đẳng thức trên:
   $$AB \cdot BE + AC \cdot CD = BI \cdot BC + CI \cdot BC = BC(BI + CI) = BC^2 \quad \text{(đpcm)}.$$ **(0,25đ)**

---

### Câu c) Chứng minh ba điểm $M, H, N$ thẳng hàng (1,50 điểm)
*(Vì $\triangle ABC$ nhọn nên $\widehat{BAC} < 90^\circ$, điểm $A$ nằm ngoài $(O)$, tồn tại hai tiếp tuyến $AM, AN$.)*
1. Gọi $K$ là giao điểm của $AO$ và $MN$.
   Ta có $AM = AN$ (tính chất hai tiếp tuyến cắt nhau) và $OM = ON = R \Rightarrow AO$ là đường trung trực của $MN \Rightarrow AO \perp MN$ tại $K$.
   Xét $\triangle AMK$ và $\triangle AOM$ có $\widehat{AKM} = \widehat{AMO} = 90^\circ$ và $\widehat{OAM}$ chung $\Rightarrow \triangle AMK \backsim \triangle AOM$ (g-g) $\Rightarrow \dfrac{AM}{AO} = \dfrac{AK}{AM} \Rightarrow AM^2 = AK \cdot AO$. **(0,25đ)**
2. Xét $\triangle AME$ và $\triangle ABM$ có:
   - $\widehat{MAE}$ chung ($E$ nằm giữa $A$ và $B$);
   - $\widehat{AME} = \widehat{ABM}$ (góc tạo bởi tiếp tuyến $AM$ và dây $ME$ bằng góc nội tiếp chắn cung $ME$).
   Suy ra $\triangle AME \backsim \triangle ABM$ (g-g) $\Rightarrow \dfrac{AM}{AB} = \dfrac{AE}{AM} \Rightarrow AM^2 = AE \cdot AB$. **(0,25đ)**
3. Xét $\triangle AEH$ và $\triangle AIB$ có $\widehat{AEH} = \widehat{AIB} = 90^\circ$ và $\widehat{EAH}$ chung $\Rightarrow \triangle AEH \backsim \triangle AIB$ (g-g) $\Rightarrow \dfrac{AE}{AI} = \dfrac{AH}{AB} \Rightarrow AE \cdot AB = AH \cdot AI$. **(0,25đ)**
4. Từ (1), (2), (3) suy ra:
   $$AK \cdot AO = AH \cdot AI \implies \dfrac{AK}{AI} = \dfrac{AH}{AO}.$$ **(0,25đ)**
5. Do $AB < AC$ nên $I \ne O$ ($\triangle AIO$ không suy biến). Xét $\triangle AKH$ và $\triangle AIO$ có $\dfrac{AK}{AI} = \dfrac{AH}{AO}$ và $\widehat{KAH} = \widehat{IAO}$ chung $\Rightarrow \triangle AKH \backsim \triangle AIO$ (c-g-c).
   Suy ra $\widehat{AKH} = \widehat{AIO} = 90^\circ$, tức là $KH \perp AO$ tại $K$. **(0,25đ)**
6. Mặt khác, ta đã có $MN \perp AO$ tại $K$. Qua điểm $K$ chỉ có duy nhất một đường thẳng vuông góc với $AO$ nên $H \in MN$.
   Vậy **ba điểm $M, H, N$ thẳng hàng** (đpcm). **(0,25đ)**
   *(Ghi chú: Nếu trường hợp đặc biệt $AB = AC$ thì $I \equiv O$, $H, K \in AO$, đẳng thức $AK \cdot AO = AH \cdot AO \Rightarrow AK = AH \Rightarrow H \equiv K \in MN$, kết luận vẫn đúng.)*
