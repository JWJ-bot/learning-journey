import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 定义微分方程的特解
def y(x):
    return (np.exp(x) + np.exp(1)) / x

# 设置自变量范围
x = np.linspace(0.1, 4, 500)

# 计算函数值
Y = y(x)

# 计算初始点
x0 = 1
y0 = 2 * np.exp(1)

# 创建画布
plt.figure(figsize=(10, 6))

# 绘制特解曲线
plt.plot(
    x, Y,
    'b-',
    linewidth=2,
    label='微分方程特解'
)

# 标记初始条件点
plt.scatter(
    x0, y0,
    color='red',
    s=60,
    label='初始点 (1, 2e)',
    zorder=5
)

# 设置图形标题
plt.title('微分方程特解函数图像')

# 设置坐标轴
plt.xlabel('自变量 x')
plt.ylabel('函数值 y')

# 设置坐标范围
plt.xlim(0.1, 4)
plt.ylim(0, 40)

# 添加网格和图例
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()

# 显示图形
plt.tight_layout()
plt.show()

# 输出特解
print("微分方程的特解为：")
print("y = (exp(x) + exp(1)) / x")

print("初始条件验证：")
print("y(1) =", y(1))