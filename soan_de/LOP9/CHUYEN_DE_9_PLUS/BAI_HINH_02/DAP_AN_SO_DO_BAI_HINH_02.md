# ĐÁP ÁN CHUẨN MỰC & PHÂN TÍCH TƯ DUY — BÀI HÌNH 02
## CHUYÊN ĐỀ HÌNH HỌC 9+ (PHƯƠNG PHÁP SƠ ĐỒ PHÂN TÍCH ĐI LÊN)
### Nguồn: Đề 02 - Tuyển tập 55 Đề Thi Tuyển Sinh Vào Lớp 10
### Đã thẩm định tọa độ hình học & phản biện chuyên gia API (`claude-sonnet-5-5`)

---

## 📌 ĐỀ BÀI
Cho đường tròn $(O)$, bán kính $R$ ($R > 0$) và dây cung $BC$ cố định. Một điểm $A$ chuyển động trên cung lớn $BC$ sao cho tam giác $ABC$ có ba góc nhọn. Kẻ các đường cao $AD, BE$ của tam giác $ABC$ cắt nhau tại $H$.
- **a)** Chứng minh rằng tứ giác $DHEC$ nội tiếp một đường tròn.
- **b)** Kẻ đường kính $AM$ của đường tròn $(O)$ và $OI$ vuông góc với $BC$ tại $I$. Chứng minh rằng $I$ là trung điểm của $HM$.
- **c)** Khi $BC$ cố định, xác định vị trí của $A$ trên đường tròn $(O)$ để tích $DH \cdot DA$ đạt giá trị lớn nhất.

---

## 📝 LỜI GIẢI XUÔI CHUẨN MỰC & BAREM ĐIỂM

### Ý a) Chứng minh tứ giác $DHEC$ nội tiếp một đường tròn. *(1,0 điểm — Mức cơ bản)*
* Ta có $AD \perp BC$ tại $D \implies \widehat{HDC} = 90^\circ$ và $BE \perp AC$ tại $E \implies \widehat{HEC} = 90^\circ$. *(0,5 đ)*
* Tứ giác $DHEC$ có $\widehat{HDC} + \widehat{HEC} = 90^\circ + 90^\circ = 180^\circ$, mà hai góc này ở vị trí đối nhau nên tứ giác $DHEC$ nội tiếp đường tròn đường kính $HC$. *(0,5 đ)*

---

### Ý b) Chứng minh rằng $I$ là trung điểm của $HM$. *(1,0 điểm)*
* Vì $AM$ là đường kính của $(O)$ nên $\widehat{ABM} = 90^\circ$ và $\widehat{ACM} = 90^\circ$ (các góc nội tiếp chắn nửa đường tròn), suy ra $MB \perp AB$ và $MC \perp AC$. *(0,25 đ)*
* Xét $\triangle ABC$ có hai đường cao $AD, BE$ cắt nhau tại $H$ nên $H$ là trực tâm của $\triangle ABC$. Do đó đường cao thứ ba đi qua $H$, suy ra $CH \perp AB$ và $BH \perp AC$.
  Từ đó suy ra:
  * $BH \parallel MC$ (cùng vuông góc với $AC$);
  * $CH \parallel MB$ (cùng vuông góc với $AB$). *(0,25 đ)*
* Vì $\triangle ABC$ nhọn nên $H$ nằm trong tam giác ($H \notin BC$) và $M \ne B, C$, suy ra tứ giác $BHCM$ là hình bình hành (có hai cặp cạnh đối song song). *(0,25 đ)*
* Xét $\triangle OBC$ có $OB = OC = R$ nên $\triangle OBC$ cân tại $O$, có đường cao $OI$ ($OI \perp BC$) nên $OI$ đồng thời là đường trung tuyến $\implies I$ là trung điểm của $BC$.
  Trong hình bình hành $BHCM$, hai đường chéo $BC$ và $HM$ cắt nhau tại trung điểm của mỗi đường. Vì $I$ là trung điểm của $BC$ nên $I$ cũng là trung điểm của $HM$ (đpcm). *(0,25 đ)*

---

### Ý c) Tìm vị trí của $A$ để tích $DH \cdot DA$ đạt giá trị lớn nhất. *(1,0 điểm)*
* **Chứng minh $DH \cdot DA = DB \cdot DC$ (Cách trực tiếp ngắn gọn):**
  * Xét $\triangle DBH$ và $\triangle DAC$ có:
    * $\widehat{BDH} = \widehat{ADC} = 90^\circ$ (do $AD \perp BC$);
    * $\widehat{DBH} = \widehat{DAC}$ (cùng phụ với $\widehat{ACB}$, xét trong $\triangle BEC$ vuông tại $E$ và $\triangle ADC$ vuông tại $D$, lưu ý $H \in BE$ do $\triangle ABC$ nhọn).
    $\implies \triangle DBH \backsim \triangle DAC$ (g-g). *(0,25 đ)*
  * Suy ra tỉ số đồng dạng:
    $$\dfrac{DH}{DC} = \dfrac{DB}{DA} \implies DH \cdot DA = DB \cdot DC.$$ *(0,25 đ)*
* **Đánh giá bất đẳng thức (dùng hằng đẳng thức chuẩn SGK GDPT 2018):**
  * Do $\triangle ABC$ nhọn nên chân đường cao $D$ nằm giữa $B$ và $C$, suy ra $DB + DC = BC$ (không đổi).
  * Ta có:
    $$4 \cdot DB \cdot DC = (DB + DC)^2 - (DB - DC)^2 = BC^2 - (DB - DC)^2 \le BC^2$$
    (vì $(DB - DC)^2 \ge 0$ với mọi $DB, DC$).
  * Suy ra:
    $$DH \cdot DA = DB \cdot DC \le \dfrac{BC^2}{4}.$$ *(0,25 đ)*
* **Điều kiện dấu "$=$" xảy ra & kiểm tra điều kiện tam giác nhọn:**
  * Dấu "$=$" xảy ra khi và chỉ khi:
    $$DB = DC \iff D \equiv I \iff AD \text{ trùng với đường trung trực } OI \text{ của } BC \iff AB = AC$$
    $\iff A$ là **điểm chính giữa của cung lớn $BC$**.
  * **Kiểm tra điều kiện đề bài:** Khi $A$ là điểm chính giữa cung lớn $BC$, ta có $\widehat{BAC} = \dfrac{1}{2}\text{sđ}\stackrel{\frown}{BC}_{\text{nhỏ}} < 90^\circ$ và $\triangle ABC$ cân tại $A$ nên hai góc đáy bằng nhau và cùng nhỏ hơn $90^\circ$. Vậy $\triangle ABC$ có ba góc nhọn, thỏa mãn giả thiết.
  * **Kết luận:** Giá trị lớn nhất của tích $DH \cdot DA$ là $\dfrac{BC^2}{4}$, đạt được khi $A$ là **điểm chính giữa của cung lớn $BC$**. *(0,25 đ)*

---

## ⚠️ LƯU Ý SƯ PHẠM
* So với cách kéo dài $AD$ cắt $(O)$ tại $K$ rồi chứng minh $DH = DK$ và $DK \cdot DA = DB \cdot DC$, cách dùng trực tiếp **$\triangle DBH \backsim \triangle DAC$ (g-g)** ngắn hơn gần một nửa, không cần vẽ thêm đường phụ và không phải dùng hệ thức hai dây cắt nhau (vốn không còn là kiến thức trọng tâm trong SGK GDPT 2018).
* Dùng hằng đẳng thức $4ab = (a+b)^2 - (a-b)^2 \le (a+b)^2$ giúp học sinh lớp 9 dễ nhớ và tuyệt đối không bị trừ điểm do trích dẫn bất đẳng thức ngoài SGK.
