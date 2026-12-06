# -*- coding: utf-8 -*-
import math

def grouped_stats(intervals, freqs):
    n = sum(freqs)
    mids = [(a + b) / 2.0 for a, b in intervals]
    mean = sum(m * f for m, f in zip(mids, freqs)) / n
    var = sum(f * (m - mean) ** 2 for m, f in zip(mids, freqs)) / n
    sd = math.sqrt(var)
    # Quartiles Q1, Q3
    def quantile(p):
        pos = p * n
        cf = 0
        for (a, b), f in zip(intervals, freqs):
            if cf + f >= pos:
                return a + ((pos - cf) / f) * (b - a)
            cf += f
    q1 = quantile(0.25)
    q3 = quantile(0.75)
    return n, mean, var, sd, q1, q3, q3 - q1

print("=== MÃ ĐỀ 101 VERIFICATION ===")
# C11 (TN): Chiều cao cây ăn quả (De_03 C11)
ints101_c11 = [(2.0, 2.4), (2.4, 2.8), (2.8, 3.2), (3.2, 3.6), (3.6, 4.0)]
fr101_c11 = [10, 25, 47, 33, 20]
n, mean, var, sd, q1, q3, dq = grouped_stats(ints101_c11, fr101_c11)
print(f"101 C11: n={n}, Q1={q1:.4f}, Q3={q3:.4f}, DeltaQ={dq:.4f} -> {dq:.2f}")

# P2 C4 (Máy bay 101 - De_03 C16):
# 8h: P0=(50,120,4), v=(300,400,3)
d0 = math.sqrt(50**2 + 120**2 + 4**2)
# 9h: z = 4+3 = 7
# 10h: P2=(650,920,10), F=(1250,1020,0) -> dF = sqrt(600^2 + 100^2 + 10^2)
dF = math.sqrt((1250-650)**2 + (1020-920)**2 + (0-10)**2)
# Land with v2=(400,300,-5) from (650,920,10): t=2 -> (1450, 1520, 0)
print(f"101 P2C4: d0={d0:.2f}, dF={dF:.2f}")

# P3 C1 (101): Năng suất lúa (tấn/ha) - 6 nhóm đầy đủ
ints101_sa1 = [(5.0, 5.2), (5.2, 5.4), (5.4, 5.6), (5.6, 5.8), (5.8, 6.0), (6.0, 6.2)]
fr101_sa1 = [3, 4, 6, 5, 5, 2]
n, mean, var, sd, q1, q3, dq = grouped_stats(ints101_sa1, fr101_sa1)
print(f"101 P3C1: n={n}, mean={mean:.4f}, var={var:.6f}, sd={sd:.4f} -> {sd:.2f}")

# P3 C3 (101): Camera M(2; 3.5; 4), N(0; 0; 2) -> MN
mn101 = math.sqrt((2-0)**2 + (3.5-0)**2 + (4-2)**2)
print(f"101 P3C3: MN = sqrt({4 + 12.25 + 4}) = {mn101:.4f} -> {mn101:.2f}")

# P3 C4 (101): A(3; 5; 5), B(-1; 1; 1), C(1; 3; 3) -> I=(A+B+2C)/4 = (1,3,3)
# Let's pick distinct clean A, B, C so I=(1, 3, 3) and IA^2 + IB^2 + 2IC^2 = 36 -> Pmin = 4*9 + 36 = 72!
# Need IA + IB + 2IC = 0. Choose: IA = (2, 1, 2) [len^2=9? Wait], let's try:
# IA = (3, 0, 3) -> len^2 = 18; IB = (-1, 2, -1) -> len^2 = 6; IC = (-1, -1, -1) -> 2*IC^2 = 6? Wait:
# Check IA + IB + 2IC = (3-1-2, 0+2-2, 3-1-2) = (0,0,0)!
# IA^2 = 18, IB^2 = 6, 2*IC^2 = 2*3 = 6 -> sum = 30 -> 36 + 30 = 66!
# What if IC = (-2, -1, -1)? 2*IC = (-4, -2, -2), IA = (3, 0, 3), IB = (1, 2, -1) -> sum=(0,0,0)!
# IA^2 = 18, IB^2 = 6, 2*IC^2 = 2*(4+1+1) = 12 -> sum = 36 -> 4*9 + 36 = 72!! EXACT!!
I101 = (1, 3, 3)
A101 = (I101[0]+3, I101[1]+0, I101[2]+3)   # (4, 3, 6)
B101 = (I101[0]+1, I101[1]+2, I101[2]-1)   # (2, 5, 2)
C101 = (I101[0]-2, I101[1]-1, I101[2]-1)   # (-1, 2, 2)
assert tuple((A101[k]+B101[k]+2*C101[k])/4 for k in range(3)) == I101
M101 = (1, 3, 0)
dist2 = lambda P, Q: sum((p-q)**2 for p, q in zip(P, Q))
Pmin101 = dist2(M101, A101) + dist2(M101, B101) + 2*dist2(M101, C101)
print(f"101 P3C4: A={A101}, B={B101}, C={C101}, I={I101}, Pmin={Pmin101}")

# P3 C6 (101): Hành lang 24m và 3m -> (24^(2/3) + 3^(2/3))^(3/2)
l101 = (24**(2/3) + 3**(2/3))**(3/2)
print(f"101 P3C6: l_max = {l101:.4f} (15*sqrt(5) = {15*math.sqrt(5):.4f}) -> {l101:.1f}")

print("\n=== MÃ ĐỀ 102 VERIFICATION ===")
# C11 (TN): Cân nặng 40 học sinh (De_04 C6) -> khoảng tứ phân vị
ints102_c11 = [(30, 40), (40, 50), (50, 60), (60, 70), (70, 80)]
fr102_c11 = [2, 10, 16, 8, 4]
n, mean, var, sd, q1, q3, dq = grouped_stats(ints102_c11, fr102_c11)
print(f"102 C11: n={n}, Q1={q1:.4f}, Q3={q3:.4f}, DeltaQ={dq:.4f} -> {dq:.2f}")

# P2 C4 (Máy bay 102):
# 9h: P0=(60, 80, 5), v=(200, 300, 2) (km/h)
d0_2 = math.sqrt(60**2 + 80**2 + 5**2) # sqrt(10025) ≈ 100.12
# 10h: z = 5+2 = 7
# 11h: P2 = (460, 680, 9), F=(860, 980, 0) -> dF = sqrt(400^2 + 300^2 + 9^2) = sqrt(250081) ≈ 500.08
dF_2 = math.sqrt((860-460)**2 + (980-680)**2 + (0-9)**2)
# Đạt độ cao 11 km: t = (11-5)/2 = 3h (12h) -> P3 = (660, 980, 11).
# Chuyển hướng v2 = (300, 200, -5.5) -> t2 = 11/5.5 = 2h -> B = (1260, 1380, 0)
# Better integer v2: reach z=9 km at t=2h (11h) -> P2=(460, 680, 9), v2=(350, 250, -3) -> t2=3h -> B=(1510, 1430, 0)
print(f"102 P2C4: d0={d0_2:.2f}, dF={dF_2:.2f}, B=(1510, 1430, 0)")

# P3 C1 (102): Thời gian sử dụng pin (giờ) - 5 nhóm đầy đủ
ints102_sa1 = [(7.2, 7.4), (7.4, 7.6), (7.6, 7.8), (7.8, 8.0), (8.0, 8.2)]
fr102_sa1 = [2, 6, 10, 8, 4]
n, mean, var, sd, q1, q3, dq = grouped_stats(ints102_sa1, fr102_sa1)
print(f"102 P3C1: n={n}, mean={mean:.4f}, var={var:.6f}, sd={sd:.4f} -> {sd:.2f}")

# P3 C2 (102): f(x) = (x^2 + 7x + m + 12)/(x + 3) đồng biến trên (1; +inf)
# f(x) = x + 4 + m/(x+3) -> f'(x) = 1 - m/(x+3)^2 >= 0 for x>1 <=> m <= (x+3)^2 for x>1 <=> m <= 16
# Số giá trị nguyên dương m: 1..16 (16 giá trị), nguyên không âm: 0..16 (17 giá trị)
print("102 P3C2: m <= 16 -> 16 nguyên dương (hoặc 17 nguyên không âm)")

# P3 C3 (102): Phòng triển lãm 6m x 8m x 4m, M(3; 4; 4), N(0; 0; 2) -> MN = sqrt(9+16+4) = sqrt(29) ≈ 5.39
mn102 = math.sqrt(3**2 + 4**2 + 2**2)
print(f"102 P3C3: MN = sqrt(29) = {mn102:.4f} -> {mn102:.2f}")

# P3 C4 (102): I=(2, -1, 4), IA + IB + 2IC = 0 -> IA=(2, 2, -2), IB=(2, 0, 2), IC=(-2, -1, 0)
I102 = (2, -1, 4)
A102 = (I102[0]+2, I102[1]+2, I102[2]-2)   # (4, 1, 2)
B102 = (I102[0]+2, I102[1]+0, I102[2]+2)   # (4, -1, 6)
C102 = (I102[0]-2, I102[1]-1, I102[2]+0)   # (0, -2, 4)
assert tuple((A102[k]+B102[k]+2*C102[k])/4 for k in range(3)) == I102
M102 = (2, -1, 0)
Pmin102 = dist2(M102, A102) + dist2(M102, B102) + 2*dist2(M102, C102)
print(f"102 P3C4: A={A102}, B={B102}, C={C102}, I={I102}, Pmin={Pmin102}")

# P3 C5 (102): Cửa hàng bán bưởi (từ De_05 C19): nhập 30k, bán 50k được 40 quả/ngày.
# Giảm x nghìn đồng -> bán thêm 4x quả? Let's check nice numbers:
# Giá nhập 30k, giá bán 50k -> bán 40 quả. Cứ giảm 1k bán thêm 5 quả -> L(x) = (20-x)(40+5x) = -5x^2 + 60x + 800
# Max tại x = 60/10 = 6 (nghìn) -> giá bán tối ưu = 50 - 6 = 44 nghìn đồng!
print("102 P3C5: L(x) = (20-x)(40+5x) max at x=6 -> giá bán tối ưu = 44 nghìn đồng")

# P3 C6 (102): Hành lang 16m và 2m -> (16^(2/3) + 2^(2/3))^(3/2) = 2 * (8^(2/3) + 1)^(3/2) = 2 * 5^(3/2) = 10*sqrt(5) ≈ 22.36 -> 22.4
l102 = (16**(2/3) + 2**(2/3))**(3/2)
print(f"102 P3C6: l_max = {l102:.4f} (10*sqrt(5) = {10*math.sqrt(5):.4f}) -> {l102:.1f}")
