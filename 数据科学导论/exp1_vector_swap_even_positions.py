import numpy as np

# 固定随机种子，保证结果可复现；想每次不同就删掉 42
rng = np.random.default_rng(42)

# 两个长度为 100 的标准正态向量
a = rng.standard_normal(100)
b = rng.standard_normal(100)

# 复制两份，用来存放对调后的结果，保留原始向量
a_swapped = a.copy()
b_swapped = b.copy()

# slice(1, None, 2) 取的是 1,3,5,...,99，
even = slice(1, None, 2)

# 对调偶数位
tmp = a_swapped[even].copy()
a_swapped[even] = b_swapped[even]
b_swapped[even] = tmp

# 输出 4 个向量
np.set_printoptions(precision=4, linewidth=120)

for name, v in [
    ("a（对调前）", a),
    ("b（对调前）", b),
    ("a_swapped（对调后）", a_swapped),
    ("b_swapped（对调后）", b_swapped),
]:
    print(f"{name}，长度={len(v)}：")
    print(v)
    print()

# 校验：奇数位没变，偶数位已经互换
assert np.array_equal(a_swapped[0::2], a[0::2])
assert np.array_equal(b_swapped[0::2], b[0::2])
assert np.array_equal(a_swapped[1::2], b[1::2])
assert np.array_equal(b_swapped[1::2], a[1::2])

print("校验通过：奇数位保持不变，偶数位已互换。")