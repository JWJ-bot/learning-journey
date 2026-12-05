import numpy as np
from scipy.linalg import lu

# 设置学号
student_id = 255497

# 取学号后两位作为均值
mu = student_id % 100

# 设置方差
variance = 1
sigma = np.sqrt(variance)

# 随机生成10×15的高斯矩阵
np.random.seed(42)
A = np.random.normal(mu, sigma, (10, 15))

# 设置矩阵输出精度
np.set_printoptions(precision=4, suppress=True)

# 输出原始矩阵
print("原始高斯矩阵 A：")
print(A)


# ==========================
# 1. LU分解
# ==========================

print("\n========== LU分解 ==========")

P, L, U = lu(A)

print("置换矩阵 P：")
print(P)

print("下三角矩阵 L：")
print(L)

print("上三角矩阵 U：")
print(U)

# 验证LU分解
print("LU分解误差：")
print(np.linalg.norm(A - P @ L @ U))


# ==========================
# 2. QR分解
# ==========================

print("\n========== QR分解 ==========")

Q, R = np.linalg.qr(A, mode='reduced')

print("正交矩阵 Q：")
print(Q)

print("上三角矩阵 R：")
print(R)

# 验证QR分解
print("QR分解误差：")
print(np.linalg.norm(A - Q @ R))


# ==========================
# 3. 奇异值分解（SVD）
# ==========================

print("\n========== 奇异值分解 SVD ==========")

U, S, VT = np.linalg.svd(A, full_matrices=False)

# 将奇异值转换为对角矩阵
Sigma = np.diag(S)

print("左奇异矩阵 U：")
print(U)

print("奇异值矩阵 Sigma：")
print(Sigma)

print("右奇异矩阵 VT：")
print(VT)

# 验证SVD分解
print("SVD分解误差：")
print(np.linalg.norm(A - U @ Sigma @ VT))