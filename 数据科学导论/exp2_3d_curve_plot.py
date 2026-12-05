import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 设置学号和区间
student_id = 255497
a = student_id - 15
b = student_id + 15
I = [a, b]

# 生成参数t
t = np.linspace(I[0], I[1], 2000)

# 计算三维坐标
x = np.sin(t) - t * np.cos(t)
y = np.cos(t) - t * np.sin(t)
z = t

# 创建三维画布
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 绘制三维曲线
ax.plot(x, y, z, color='red', linewidth=1.5)

# 设置坐标轴名称
ax.set_xlabel('X轴')
ax.set_ylabel('Y轴')
ax.set_zlabel('Z轴')

# 设置标题
ax.set_title('三维参数曲线图')

# 设置坐标轴范围
ax.set_zlim(a, b)

# 设置z轴为对数坐标
ax.set_zscale('log')

# 显示网格线
ax.grid(True)

# 显示图形
plt.show()