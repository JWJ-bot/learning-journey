import numpy as np

# 设置随机种子，保证每次运行结果一样（可选，方便实验）
np.random.seed(0)

# 生成两个长度100，标准正态分布向量
vec1 = np.random.randn(100)
vec2 = np.random.randn(100)

# 复制两份用来修改，不要直接改原向量
vec1_new = vec1.copy()
vec2_new = vec2.copy()

# 第2、4、6...100位，对应numpy下标 1,3,5,...,99
idx = np.arange(1, 100, 2)

# 偶数位数值对调
vec1_new[idx], vec2_new[idx] = vec2[idx], vec1[idx]

print("===== 对调前向量1 =====")
print(vec1)
print("===== 对调前向量2 =====")
print(vec2)
print("===== 对调后向量1 =====")
print(vec1_new)
print("===== 对调后向量2 =====")
print(vec2_new)
