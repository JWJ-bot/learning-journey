import numpy as np
import matplotlib.pyplot as plt

student_id = 255497
a = student_id - 15
b = student_id + 15
I = [a, b]

x = np.linspace(a, b, 4001)

y_sin = np.sin(x)
y_cos = np.cos(x)

# tan 在 π/2 + kπ 处有渐近线，屏蔽附近点
y_tan = np.tan(x)
y_tan = np.ma.masked_where(np.abs(np.cos(x)) < 0.02, y_tan)

fig, ax = plt.subplots(figsize=(10, 5.5), dpi=150)

# 三条曲线：颜色、线型都不同
ax.plot(x, y_sin, color="#1f77b4", linestyle="-",  linewidth=2.2, label=r"$\sin(x)$")
ax.plot(x, y_cos, color="#d62728", linestyle="--", linewidth=2.2, label=r"$\cos(x)$")
ax.plot(x, y_tan, color="#2ca02c", linestyle="-.", linewidth=2.0, label=r"$\tan(x)$")

ax.set_xlim(a, b)
ax.set_ylim(-4, 4)

# 7 个刻度，对应 7 个标签
xticks = np.linspace(a, b, 7)
ax.set_xticks(xticks)
ax.set_xticklabels([f"{int(t)}" for t in xticks], rotation=20, ha="right")
ax.tick_params(axis="x", labelsize=8)

# 坐标轴、网格、标题、图例
ax.axhline(0, color="black", linewidth=0.8, alpha=0.6)
ax.grid(True, linestyle=":", alpha=0.5)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title(rf"$\sin(x)$, $\cos(x)$ and $\tan(x)$  ($I=[{a},{b}]$)")
ax.legend(loc="upper right", framealpha=0.95)

fig.tight_layout()
fig.savefig("sin_cos_tan_plot.png", bbox_inches="tight")
plt.show()