import numpy as np
import matplotlib.pyplot as plt

student_id = 2554977
I = [student_id - 15, student_id + 15]
a, b = I

# 取 1200 个 t，每个 t 对应一个散点
t = np.linspace(a, b, 1200)

# 按你写的公式
x = np.sin(t) - t * np.cos(t)
y = np.cos(t) - t * np.sin(t)

fig, ax = plt.subplots(figsize=(8, 8), dpi=150)

# 散点图：颜色表示 t 的变化
sc = ax.scatter(x, y,c=t, cmap="viridis", s=14, alpha=0.8,edgecolors="none",)

# 保证 x、y 轴比例一致，否则圆环会被拉成椭圆
ax.set_aspect("equal", adjustable="box")

# 坐标轴和网格
ax.axhline(0, color="black", linewidth=0.8, alpha=0.4)
ax.axvline(0, color="black", linewidth=0.8, alpha=0.4)
ax.grid(True, linestyle=":", alpha=0.6)

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title(r"$x=\sin t-t\cos t,\quad y=\cos t-t\sin t$")

# 四周留一点边距
ax.margins(0.05)

# 颜色条表示 t
cbar = fig.colorbar(sc, ax=ax, shrink=0.85)
cbar.set_label("t")

fig.tight_layout()
plt.show()