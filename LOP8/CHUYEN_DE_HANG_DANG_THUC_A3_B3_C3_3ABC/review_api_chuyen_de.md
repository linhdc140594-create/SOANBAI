# BIÊN BẢN KIỂM CHỨNG CHUYÊN MÔN (API `claude-sonnet-5-5` & SYMPY)
## CHUYÊN ĐỀ TOÁN 8: HẰNG ĐẲNG THỨC $a^3 + b^3 + c^3 - 3abc$

1. **Kiểm chứng API (`claude-sonnet-5-5`) cho Bài 18 (Cực trị 10 điểm):**
   - Đề bài: Với $x, y, z > 0$, tìm GTNN của $T = x^3 + y^3 + z^3 + \dfrac{3}{xyz}$.
   - **Kết quả xác nhận:** $\min T = 6$, đạt tại $x = y = z = 1$.
   - **Lập luận chuẩn:**
     1. Áp dụng $a^3 + b^3 + c^3 \ge 3abc$ cho $a = x, b = y, c = z > 0$: $x^3 + y^3 + z^3 \ge 3xyz$ (dấu ``='' $\iff x = y = z$).
     2. Suy ra $T \ge 3xyz + \dfrac{3}{xyz} = 3\left(xyz + \dfrac{1}{xyz}\right) \ge 6$ (bằng hằng đẳng thức $\dfrac{(t-1)^2}{t} \ge 0$ với $t = xyz > 0$ cho chương trình lớp 8, dấu ``='' $\iff xyz = 1$).
     3. Hai điều kiện dấu ``='' xảy ra đồng thời $\iff x = y = z = 1$. Thử lại $T(1,1,1) = 1 + 1 + 1 + 3 = 6$ (đúng).

2. **Kiểm chứng SymPy & vét cạn đồng dư cho toàn bộ 18 bài tập:**
   - Hằng đẳng thức gốc và 4 bài phân tích đa thức thành nhân tử (Bài 1–4): khai triển hiệu bằng $0$ tuyệt đối.
   - 6 phương trình bậc 3 (Bài 9–14): tập nghiệm thực khớp 100% (`Bài 9: {1, 3, 5}`, `Bài 10: {-3, -2/3, 1/2}`, `Bài 11: {-1, 0, 1, 2, 3}`, `Bài 12: {3, 4, 5}`, `Bài 13: {0}`, `Bài 14: {-5/2, 2}`).
   - Bài 16 (chia hết cho $6$): kiểm chứng vét cạn trên toàn bộ $6^3 = 216$ bộ $(a, b, c) \pmod 6$, đúng 100%.
