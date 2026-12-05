import numpy as np
from scipy.integrate import nquad

# 定义被积函数
def f(x, y, z):
    return y * np.sin(x) * np.exp(x) + z * np.cos(x) * x**2

# 设置三个积分区间
# 注意：nquad按照从内层到外层的顺序设置积分区间
ranges = [
    (-np.pi / 2, np.pi),  # x的积分区间
    (0, 0.5),             # y的积分区间
    (-0.5, 1)             # z的积分区间
]

# 计算三重积分
result, error = nquad(f, ranges)

# 输出结果
print("========== 三重积分计算结果 ==========")
print("三重积分的数值结果为：", result)
print("数值计算误差为：", error)