import numpy as np
from scipy.stats import binom

# 设置参数
n = 50       # 射击次数
p = 0.1      # 每次命中概率

# 计算击中10次以上且40次以下的概率
# 使用累积分布函数计算
P = binom.cdf(40, n, p) - binom.cdf(9, n, p)

# 输出结果
print("射击次数：", n)
print("每次命中概率：", p)
print("击中10次以上且40次以下的概率：", P)
print("概率百分比：", P * 100, "%")