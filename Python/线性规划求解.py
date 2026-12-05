import numpy as np
from scipy.optimize import linprog

# 目标函数系数
c = [-1, -0.8, -1.2]

# 不等式约束左侧系数矩阵
A = [
    [1, -1, 1],
    [3, 2, 4],
    [3, 2, 0]
]

# 不等式约束右侧常数
b = [30, 42, 30]

# 变量取值范围
bounds = [
    (0, None),
    (0, None),
    (0, None)
]

# 求解线性规划问题
result = linprog(
    c,
    A_ub=A,
    b_ub=b,
    bounds=bounds,
    method='highs'
)

# 判断求解是否成功
if result.success:

    print("========== 优化问题求解结果 ==========")

    # 输出最优解
    x1, x2, x3 = result.x

    print("最优解：")
    print("X1 =", x1)
    print("X2 =", x2)
    print("X3 =", x3)

    # 输出最优目标函数值
    print("\n最优目标函数值：")
    print("Z =", result.fun)

    # 计算各约束左侧的值
    A = np.array(A)
    b = np.array(b)
    x = result.x

    lhs = A @ x

    # 计算松弛变量
    slack = b - lhs

    print("\n========== 约束条件分析 ==========")

    for i in range(len(b)):
        print("约束", i+1)
        print("左侧计算值：", lhs[i])
        print("右侧限制值：", b[i])
        print("松弛量：", slack[i])

        if np.isclose(slack[i], 0):
            print("该约束为有效约束")
        else:
            print("该约束为非有效约束")

        print("--------------------------")

    # 判断非负约束
    print("\n========== 非负约束分析 ==========")

    for i, value in enumerate(x):
        if np.isclose(value, 0):
            print("X", i+1, ">= 0 为有效约束")
        else:
            print("X", i+1, ">= 0 为非有效约束")

else:
    print("优化问题求解失败：", result.message)