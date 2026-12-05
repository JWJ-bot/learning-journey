import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False

student_id = 2554977
I = [student_id - 15, student_id + 15]
a, b = I


def xy(t):
    x = np.sin(t) - t * np.cos(t)
    y = np.cos(t) - t * np.sin(t)
    return x, y


t_curve = np.linspace(a, b, 4001)
x_curve, y_curve = xy(t_curve)

t_step = np.linspace(a, b, 200)
x_step, y_step = xy(t_step)

fig, axes = plt.subplots(
    2, 1,
    figsize=(8, 10),
    sharex=True,
    sharey=True,
)

# ===== 曲线图：x-y 平面 =====
axes[0].plot(
    x_curve,
    y_curve,
    color="#1f77b4",
    linewidth=1.6,
)
axes[0].set_title("曲线图：x-y 平面")
axes[0].set_xlabel("x")
axes[0].set_ylabel("y")
axes[0].set_aspect("equal", adjustable="box")
axes[0].grid(True, linestyle=":", alpha=0.6)

# ===== 阶梯图：x-y 平面 =====
axes[1].step(
    x_step,
    y_step,
    where="mid",
    color="#d62728",
    linewidth=1.3,
)
axes[1].set_title("阶梯图：x-y 平面")
axes[1].set_xlabel("x")
axes[1].set_ylabel("y")
axes[1].set_aspect("equal", adjustable="box")
axes[1].grid(True, linestyle=":", alpha=0.6)

fig.suptitle(f"t 区间：[{a}, {b}]", fontsize=14)
fig.tight_layout()
plt.show()