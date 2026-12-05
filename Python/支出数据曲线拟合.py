import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# ==========================
# 1. 输入过去12个月的实际生活支出
# ==========================

print("请输入过去12个月每个月的实际生活支出（单位：元）：")

expenses = []

for i in range(12):
    money = float(input("第{}个月的生活支出：".format(i + 1)))
    expenses.append(money)

# 转换为数组
y = np.array(expenses)

# 设置月份
x = np.arange(1, 13)

# ==========================
# 2. 计算三种多项式拟合
# ==========================

# 一次多项式拟合
p1 = np.polyfit(x, y, 1)

# 二次多项式拟合
p2 = np.polyfit(x, y, 2)

# 三次多项式拟合
p3 = np.polyfit(x, y, 3)

# 生成平滑曲线的数据点
xx = np.linspace(1, 12, 300)

# 计算三种拟合曲线的函数值
y1 = np.polyval(p1, xx)
y2 = np.polyval(p2, xx)
y3 = np.polyval(p3, xx)

# ==========================
# 3. 统计生活支出
# ==========================

total = np.sum(y)
average = np.mean(y)

print("\n========== 生活支出统计 ==========")

print("过去12个月总支出：", round(total, 2), "元")
print("每月平均支出：", round(average, 2), "元")
print("最高月支出：", round(np.max(y), 2), "元")
print("最低月支出：", round(np.min(y), 2), "元")

# ==========================
# 4. 输出拟合多项式
# ==========================

print("\n========== 三种拟合曲线 ==========")

print("一次多项式拟合方程：")
print(np.poly1d(p1))

print("\n二次多项式拟合方程：")
print(np.poly1d(p2))

print("\n三次多项式拟合方程：")
print(np.poly1d(p3))

# ==========================
# 5. 绘制三种拟合曲线
# ==========================

plt.figure(figsize=(10, 6.5))

# 绘制一次拟合曲线
plt.plot(
    xx, y1,
    'r-',
    linewidth=2,
    label='一次多项式拟合'
)

# 绘制二次拟合曲线
plt.plot(
    xx, y2,
    'b--',
    linewidth=2,
    label='二次多项式拟合'
)

# 绘制三次拟合曲线
plt.plot(
    xx, y3,
    'g-.',
    linewidth=2.5,
    label='三次多项式拟合'
)

# 绘制实际支出数据点
plt.scatter(
    x, y,
    color='black',
    s=55,
    label='实际生活支出',
    zorder=5
)

# 设置标题和坐标轴
plt.title('过去12个月生活支出及多项式拟合', fontsize=15)
plt.xlabel('月份', fontsize=12)
plt.ylabel('生活支出（元）', fontsize=12)

# 设置横坐标
plt.xticks(x)

# 添加网格
plt.grid(
    True,
    linestyle=':',
    color='gray',
    alpha=0.7
)

# 设置图例
plt.legend(
    loc='best',
    fontsize=11,
    frameon=True,
    edgecolor='black'
)

plt.xlim(1, 12)

# 显示图形
plt.tight_layout()
plt.show()