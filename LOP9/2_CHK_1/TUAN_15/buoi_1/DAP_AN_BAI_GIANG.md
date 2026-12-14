# ĐÁP ÁN CHI TIẾT PHIẾU BÀI GIẢNG — TOÁN 9 - TUẦN 15 - BUỔI 1 (CÂU 11b & CÂU 13)

## Câu 11b. Rút gọn biểu thức chứa căn (6 ý đổi số)

- **a)** $A = \dfrac{\sqrt{x}-1}{\sqrt{x}(\sqrt{x}+5)} \cdot \dfrac{5(\sqrt{x}+5)}{\sqrt{x}-1} = \dfrac{5}{\sqrt{x}}$
- **b)** $B = \dfrac{\sqrt{x}-1}{\sqrt{x}(\sqrt{x}-2)} \cdot \dfrac{3(\sqrt{x}-2)}{\sqrt{x}-1} = \dfrac{3}{\sqrt{x}}$
- **c)** $C = \dfrac{\sqrt{x}+1}{\sqrt{x}(\sqrt{x}+3)} \cdot \dfrac{2(\sqrt{x}+3)}{\sqrt{x}+1} = \dfrac{2}{\sqrt{x}}$
- **d)** $D = \dfrac{x-4}{\sqrt{x}(\sqrt{x}+2)} \cdot \dfrac{\sqrt{x}(\sqrt{x}+2)}{\sqrt{x}-2} = \dfrac{(\sqrt{x}-2)(\sqrt{x}+2)}{\sqrt{x}-2} = \sqrt{x} + 2$
- **e)** $E = \dfrac{(\sqrt{x}+3)-(\sqrt{x}-3)}{(\sqrt{x}-3)(\sqrt{x}+3)} \cdot \dfrac{\sqrt{x}+3}{3} = \dfrac{6}{3(\sqrt{x}-3)} = \dfrac{2}{\sqrt{x} - 3}$
- **f)** $F = \dfrac{x-1}{\sqrt{x}(\sqrt{x}-1)} \cdot \dfrac{\sqrt{x}-1}{\sqrt{x}+1} = \dfrac{(\sqrt{x}-1)(\sqrt{x}+1)}{\sqrt{x}(\sqrt{x}+1)} = \dfrac{\sqrt{x} - 1}{\sqrt{x}}$

---

## Câu 13.1 (Hình học đường tròn — Bộ số nguyên đẹp $15 - 20 - 25$)

**a) Chứng minh 4 điểm $A, B, O, C$ cùng thuộc một đường tròn và $OA \perp BC$ tại $H$:**
- Vì $AB, AC$ là hai tiếp tuyến của $(O)$ nên $AB \perp OB$ và $AC \perp OC \Rightarrow \widehat{OBA} = \widehat{OCA} = 90^\circ$.
- Gọi $K$ là trung điểm của $OA$.
  - $\triangle OBA$ vuông tại $B$ có trung tuyến $BK$ ứng với cạnh huyền $OA \Rightarrow KB = KO = KA = \dfrac{OA}{2}$.
  - $\triangle OCA$ vuông tại $C$ có trung tuyến $CK$ ứng với cạnh huyền $OA \Rightarrow KC = KO = KA = \dfrac{OA}{2}$.
  - Suy ra $KA = KB = KO = KC$, nên 4 điểm $A, B, O, C$ cùng thuộc đường tròn tâm $K$, đường kính $OA$.
- Ta có $AB = AC$ (tính chất hai tiếp tuyến cắt nhau) và $OB = OC = R \Rightarrow OA$ là đường trung trực của đoạn thẳng $BC$.
- Vì $H = OA \cap BC$ nên $OA \perp BC$ tại $H$ và $H$ là trung điểm của $BC$.

**b) Chứng minh $OH \cdot OA = R^2$ và $AB^2 = AH \cdot AO$ (chuẩn GDPT 2018 dùng tam giác đồng dạng):**
- Xét $\triangle OHB$ và $\triangle OBA$: $\widehat{OHB} = \widehat{OBA} = 90^\circ$ và $\widehat{BOA}$ chung $\Rightarrow \triangle OHB \sim \triangle OBA$ (g.g).
  $$\Rightarrow \dfrac{OH}{OB} = \dfrac{OB}{OA} \Rightarrow OH \cdot OA = OB^2 = R^2.$$
- Xét $\triangle AHB$ và $\triangle ABO$: $\widehat{AHB} = \widehat{ABO} = 90^\circ$ và $\widehat{BAO}$ chung $\Rightarrow \triangle AHB \sim \triangle ABO$ (g.g).
  $$\Rightarrow \dfrac{AH}{AB} = \dfrac{AB}{AO} \Rightarrow AB^2 = AH \cdot AO.$$

**c) Tính $AB, OH, BC$ với $R = 15\text{ cm}, OA = 25\text{ cm}$:**
- Áp dụng định lí Pythagore trong $\triangle OBA$ vuông tại $B$:
  $$AB = \sqrt{OA^2 - OB^2} = \sqrt{25^2 - 15^2} = \sqrt{400} = 20\text{ cm}.$$
- Từ câu b): $OH \cdot OA = R^2 \Rightarrow OH = \dfrac{R^2}{OA} = \dfrac{15^2}{25} = \dfrac{225}{25} = 9\text{ cm}$.
- Áp dụng định lí Pythagore trong $\triangle OHB$ vuông tại $H$:
  $$BH = \sqrt{OB^2 - OH^2} = \sqrt{15^2 - 9^2} = \sqrt{144} = 12\text{ cm}.$$
- Vì $H$ là trung điểm của $BC$ nên $BC = 2BH = 2 \cdot 12 = 24\text{ cm}$.

---

## Câu 13.2 (Hình học đường tròn — Mở rộng đường kính & đường trung bình)

**a) Chứng minh 4 điểm $E, M, O, N$ cùng thuộc một đường tròn và $OE \perp MN$ tại $I$:**
- Tương tự Câu 13.1a: $\widehat{OME} = \widehat{ONE} = 90^\circ$ (tính chất tiếp tuyến) $\Rightarrow$ trung điểm $P$ của $OE$ cách đều $E, M, O, N$ ($PE = PM = PO = PN = \dfrac{OE}{2}$) $\Rightarrow$ bốn điểm $E, M, O, N$ cùng thuộc đường tròn đường kính $OE$.
- Ta có $EM = EN$ (tính chất hai tiếp tuyến cắt nhau) và $OM = ON = R \Rightarrow OE$ là đường trung trực của $MN \Rightarrow OE \perp MN$ tại $I$ và $I$ là trung điểm của $MN$.

**b) Chứng minh $OI \cdot OE = R^2$ và $EM^2 = EI \cdot EO$:**
- $\triangle OIM \sim \triangle OME$ (g.g) $\Rightarrow \dfrac{OI}{OM} = \dfrac{OM}{OE} \Rightarrow OI \cdot OE = OM^2 = R^2$.
- $\triangle EIM \sim \triangle EMO$ (g.g) $\Rightarrow \dfrac{EI}{EM} = \dfrac{EM}{EO} \Rightarrow EM^2 = EI \cdot EO$.

**c) Chứng minh $DN \parallel OE$ và $OE \cdot DN = 2R^2$ (không cần dùng góc nội tiếp):**
- Lưu ý: $D \ne N$ (vì nếu $D \equiv N$ thì $MN$ là đường kính, hai tiếp tuyến tại $M, N$ song song, mâu thuẫn với việc chúng cắt nhau tại $E$), nên $\triangle MND$ tồn tại.
- Xét $\triangle MND$: $O$ là trung điểm của đường kính $MD$, $I$ là trung điểm của $MN$ (câu a).
- Suy ra $OI$ là đường trung bình của $\triangle MND$:
  $$OI \parallel DN \quad \text{và} \quad OI = \dfrac{1}{2}DN \Rightarrow DN = 2OI.$$
- Vì $O, I, E$ thẳng hàng nên $DN \parallel OE$.
- Nhân hai vế $DN = 2OI$ với $OE$ và kết hợp $OI \cdot OE = R^2$ (câu b), ta được:
  $$OE \cdot DN = OE \cdot (2OI) = 2(OI \cdot OE) = 2R^2 \quad (\text{đpcm}).$$
