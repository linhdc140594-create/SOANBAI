## Bài 1. A = 2 + 2² + ... + 2⁶⁰ chia hết cho 7

**Kiểm chứng chặt chẽ (các bước dễ hở):**
- Phải nêu rõ A có **60 số hạng** và 60 = 3·20, nhờ vậy nhóm 3 số liên tiếp thì **không sót, không lặp** số hạng nào.
- Trong nhóm phải rút được nhân tử chung: 2^(3k+1) + 2^(3k+2) + 2^(3k+3) = 2^(3k+1)(1 + 2 + 4) = 7·2^(3k+1)—chỗ sai phổ biến là *cộng* 2 + 4 + 8 = 14 rồi quên rằng 14 = 7·2 (vẫn đúng, nhưng phải nói rõ).
- Bước cuối bắt buộc dùng **tính chất chia hết của tổng** ("mỗi nhóm ⋮ 7 ⇒ tổng 20 nhóm ⋮ 7"); bỏ bước này là mất chặt chẽ.
- Hướng thứ hai: A = 2(2⁶⁰ − 1) = 2[(2³)²⁰ − 1] = 2(8²⁰ − 1); vì 8²⁰ − 1 = (8 − 1)(...) = 7·(...) nên A ⋮ 7. Hướng này cũng chặt, chỉ cần nhớ 60 = 3·20. Lưu ý: không cần dùng ƯCLN(2,7) = 1 vì chỉ chiều "⋮" chứ không "chia hết cho" ngược lại.

**Lời giải (5 dòng):**
Ta chia A thành 20 nhóm, mỗi nhóm 3 số hạng liên tiếp (do 60 = 3·20):
A = (2 + 2² + 2³) + (2⁴ + 2⁵ + 2⁶) + ... + (2⁵⁸ + 2⁵⁹ + 2⁶⁰).
Nhóm thứ k (k = 0; 1; ...; 19) là 2^(3k+1) + 2^(3k+2) + 2^(3k+3) = 2^(3k+1)(1 + 2 + 4) = 7·2^(3k+1), chia hết cho 7.
Vậy A là tổng của 20 số hạng, mỗi số hạng chia hết cho 7.
Theo tính chất chia hết của một tổng, A ⋮ 7. ∎

**Barem 0,25đ (tổng 1,0đ):**
- 0,25đ: chỉ ra A có 60 số hạng và 60 = 3·20 ⇒ tách được thành 20 nhóm 3 số hạng liên tiếp, phủ hết A.
- 0,25đ: viết đúng dạng nhóm tổng quát 2^(3k+1) + 2^(3k+2) + 2^(3k+3) = 2^(3k+1)(1 + 2 + 4).
- 0,25đ: tính 1 + 2 + 4 = 7 ⇒ mỗi nhóm bằng 7·2^(3k+1), chia hết cho 7.
- 0,25đ: viện dẫn tính chất chia hết của tổng và kết luận A ⋮ 7 (thiếu bước này trừ 0,25đ; nhóm thiếu/thừa số hạng ⇒ không cho 0,25đ đầu).

## Bài 2. ƯCLN(2n+1, 3n+2) = 1 với mọi n ∈ N

**Kiểm chứng chặt chẽ:**
- Phải đặt d = ƯCLN(2n+1, 3n+2) và nói rõ **d ∈ N\***, d | (2n+1), d | (3n+2); điều kiện d ≥ 1 là cái cho phép kết luận d = 1 từ d | 1.
- Muốn khử n phải nhân chéo 2 và 3 (BSCNN(2,3) = 6): 2(3n+2) −