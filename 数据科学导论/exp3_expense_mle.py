import numpy as np

# 过去12个月的生活支出数据
expenses = np.array([
    1587, 1425, 1640, 1663,
    1316, 1394, 1565, 1512,
    1548, 1448, 1656, 1643
])

# 样本数量
n = len(expenses)

# 计算均值的极大似然估计
mu_hat = np.mean(expenses)

# 计算方差的极大似然估计
sigma2_hat = np.mean((expenses - mu_hat) ** 2)

# 计算标准差
sigma_hat = np.sqrt(sigma2_hat)

# 输出结果
print("========== 正态分布参数的极大似然估计 ==========")

print("过去12个月的生活支出：")
print(expenses)

print("\n样本数量：", n)

print("\n均值的极大似然估计：")
print("mu =", round(mu_hat, 4))

print("\n方差的极大似然估计：")
print("sigma^2 =", round(sigma2_hat, 4))

print("\n标准差的估计：")
print("sigma =", round(sigma_hat, 4))