# ĐÁP ÁN CHUẨN MỰC & PHÂN TÍCH TƯ DUY — BÀI HÌNH 03
## CHUYÊN ĐỀ HÌNH HỌC 9+ (PHƯƠNG PHÁP SƠ ĐỒ PHÂN TÍCH ĐI LÊN)
### Nguồn: Đề 03 - Tuyển tập 55 Đề Thi Tuyển Sinh Vào Lớp 10
### Đã thẩm định tọa độ hình học & phản biện chuyên gia API (`claude-sonnet-5-5`)

---

## 📌 ĐỀ BÀI
Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$). Vẽ đường tròn $(O)$ đường kính $BC$. Đường tròn $(O)$ cắt các cạnh $AB, AC$ lần lượt tại $D$ và $E$ ($D \ne B, E \ne C$). Gọi $H$ là giao điểm của $BE$ và $CD$.
- **a)** Chứng minh bốn điểm $A, D, H, E$ cùng nằm trên một đường tròn. Xác định vị trí tâm $I$ của đường tròn đó.
- **b)** Chứng minh $AE \cdot AC = AB \cdot AD$ và $\triangle ADE \backsim \triangle ACB$.
- **c)** Gọi $I$ là trung điểm của $AH$. Chứng minh $IE$ là tiếp tuyến của đường tròn $(O)$ đường kính $BC$.

---

## 📝 LỜI GIẢI XUÔI CHUẨN MỰC & BAREM ĐIỂM

### Ý a) Chứng minh $A, D, H, E$ cùng thuộc một đường tròn và xác định tâm $I$. *(1,0 điểm — Mức cơ bản)*
* Vì $D, E$ thuộc đường tròn $(O)$ đường kính $BC$ nên $\widehat{BDC} = 90^\circ$ và $\widehat{BEC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn).
  Suy ra $CD \perp AB$ tại $D$ và $BE \perp AC$ tại $E$, tức $\widehat{ADH} = \widehat{AEH} = 90^\circ$. *(0,5 đ)*
* Gọi $I$ là trung điểm của $AH$. Trong hai tam giác vuông $\triangle ADH$ (vuông tại $D$) và $\triangle AEH$ (vuông tại $E$), các đường trung tuyến ứng với cạnh huyền cho:
  $$IA = ID = IH = IE = \dfrac{AH}{2}.$$
  Vậy bốn điểm $A, D, H, E$ cùng thuộc đường tròn tâm $I$ (là trung điểm của $AH$), đường kính $AH$. *(0,5 đ)*

---

### Ý b) Chứng minh $AE \cdot AC = AB \cdot AD$ và $\triangle ADE \backsim \triangle ACB$. *(1,0 điểm)*
* **Ý 1 ($AE \cdot AC = AB \cdot AD$):**
  * Ta có $\widehat{BDC} = \widehat{BEC} = 90^\circ$ (chắn nửa đường tròn $(O)$) $\implies \widehat{ADC} = \widehat{AEB} = 90^\circ$. *(0,25 đ)*
  * Xét $\triangle AEB$ và $\triangle ADC$ có:
    * $\widehat{BAC}$ là góc chung;
    * $\widehat{AEB} = \widehat{ADC} = 90^\circ$.
    $\implies \triangle AEB \backsim \triangle ADC$ (g-g). *(0,25 đ)*
  * Suy ra tỉ số đồng dạng:
    $$\dfrac{AE}{AD} = \dfrac{AB}{AC} \implies AE \cdot AC = AB \cdot AD.$$ *(0,25 đ)*
* **Ý 2 ($\triangle ADE \backsim \triangle ACB$):**
  * Từ $AE \cdot AC = AB \cdot AD$ suy ra $\dfrac{AD}{AC} = \dfrac{AE}{AB}$.
  * Xét $\triangle ADE$ và $\triangle ACB$ có:
    * $\widehat{BAC}$ là góc chung;
    * $\dfrac{AD}{AC} = \dfrac{AE}{AB}$ (chứng minh trên).
    $\implies \triangle ADE \backsim \triangle ACB$ (c-g-c) *(chú ý đúng thứ tự đỉnh $D \leftrightarrow C, E \leftrightarrow B$)*. *(0,25 đ)*

---

### Ý c) Chứng minh $IE$ là tiếp tuyến của đường tròn $(O)$ đường kính $BC$. *(1,0 điểm)*
* **Cách tối ưu nhất (phân tích góc bẹt $\widehat{AEC} = 180^\circ$ — ngắn gọn, không cần góc đối đỉnh):**
  * Kéo dài $AH$ cắt $BC$ tại $F$.
    Xét $\triangle ABC$ có hai đường cao $BE \perp AC$ và $CD \perp AB$ cắt nhau tại $H$ nên $H$ là trực tâm của $\triangle ABC$.
    Suy ra $AH \perp BC$ tại $F$, do đó $\triangle AFC$ vuông tại $F \implies \widehat{FAC} = 90^\circ - \widehat{ACB}$. *(0,25 đ)*
  * Xét $\triangle AEH$ vuông tại $E$ có $I$ là trung điểm cạnh huyền $AH$ nên $IE = IA = \dfrac{AH}{2}$.
    Suy ra $\triangle IAE$ cân tại $I \implies \widehat{IEA} = \widehat{IAE} = \widehat{FAC} = 90^\circ - \widehat{ACB}$. *(0,25 đ)*
  * Xét $\triangle OEC$ có $OE = OC = R$ (bán kính $(O)$) nên $\triangle OEC$ cân tại $O$:
    $$\widehat{OEC} = \widehat{OCE} = \widehat{ACB}.$$ *(0,25 đ)*
  * Cộng từng vế hai đẳng thức trên:
    $$\widehat{IEA} + \widehat{OEC} = (90^\circ - \widehat{ACB}) + \widehat{ACB} = 90^\circ.$$
    Vì $\triangle ABC$ nhọn nên $I$ và $O$ nằm cùng phía với $B$ đối với đường thẳng $AC$, hai góc $\widehat{IEA}, \widehat{OEC}$ đều nhọn và $A, E, C$ thẳng hàng ($E$ nằm giữa $A$ và $C$). Suy ra:
    $$\widehat{IEO} = 180^\circ - (\widehat{IEA} + \widehat{OEC}) = 180^\circ - 90^\circ = 90^\circ.$$
    Do đó $IE \perp OE$ tại điểm $E \in (O)$.
    Vậy $IE$ là tiếp tuyến của đường tròn $(O)$ đường kính $BC$ (đpcm). *(0,25 đ)*

---

## ⚠️ LỖI SAI TRONG TỆP `de_bai.tex` CŨ ĐÃ ĐƯỢC PHÁT HIỆN & SỬA TRIỆT ĐỂ
* Trong bản `de_bai.tex` cũ của câu c), lời giải nhầm lẫn hai chỗ nghiêm trọng:
  1. Viết $\widehat{IHE} = \widehat{BHD}$ (sai, vì tia đối của $HI$ là $HF \perp BC$, nên góc đối đỉnh của $\widehat{IHE}$ là $\widehat{BHF}$, không phải $\widehat{BHD}$).
  2. Viết $\widehat{HEO} = \widehat{OEC}$ (sai, vì $H \in BE$ nên $\widehat{HEO} = \widehat{BEO} = \widehat{OBE}$, khác hoàn toàn với $\widehat{OEC}$).
* Bản Vở Sơ đồ tư duy mới đã sửa triệt để bằng cách dùng **$\widehat{IEA} + \widehat{OEC} = 90^\circ$**: vừa chính xác tuyệt đối 100%, vừa ngắn gọn và dễ vẽ sơ đồ nhất!
