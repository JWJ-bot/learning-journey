import numpy as np
import matplotlib.pyplot as plt

# 中文显示设置
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False

# ===== 1. 10 月支出数据（示例数据，可替换）=====
categories = ["餐饮", "衣服", "娱乐", "学习", "通讯", "日用品"]
amounts = np.array([800, 300, 150, 100, 50, 100])

total = amounts.sum()
colors = plt.get_cmap("tab10").colors[:len(categories)]

# 打印统计表
print("10 月各项支出：")
for c, a in zip(categories, amounts):
    print(f"{c}：{a} 元，占 {a / total:.1%}")
print(f"合计：{total} 元")

# ===== 2. 创建画布 =====
fig = plt.figure(figsize=(13, 10), dpi=150)
fig.suptitle("10月各项支出构成", fontsize=18, fontweight="bold")

# ===== 方式一：基础饼图 =====
ax1 = fig.add_subplot(2, 2, 1)
wedges1, texts1, autotexts1 = ax1.pie(
    amounts,
    colors=colors,
    startangle=90,
    counterclock=False,
    autopct="%1.1f%%",
    pctdistance=0.75,
    wedgeprops={"edgecolor": "white", "linewidth": 1.5},
)
ax1.set_title("方式一：基础饼图", fontsize=13)
for t in autotexts1:
    t.set_fontsize(9)
    t.set_color("black")

# ===== 方式二：分离式饼图 =====
ax2 = fig.add_subplot(2, 2, 2)
max_idx = int(np.argmax(amounts))
explode = [0.08 if i == max_idx else 0.02 for i in range(len(amounts))]

wedges2, texts2, autotexts2 = ax2.pie(
    amounts,
    colors=colors,
    startangle=90,
    counterclock=False,
    explode=explode,
    shadow=True,
    autopct="%1.1f%%",
    pctdistance=0.75,
    wedgeprops={"edgecolor": "white", "linewidth": 1.5},
)
ax2.set_title("方式二：分离式饼图", fontsize=13)
for t in autotexts2:
    t.set_fontsize(9)
    t.set_color("black")

# ===== 方式三：环形图 =====
ax3 = fig.add_subplot(2, 2, 3)
wedges3, texts3, autotexts3 = ax3.pie(
    amounts,
    colors=colors,
    startangle=90,
    counterclock=False,
    autopct="%1.1f%%",
    pctdistance=0.78,
    wedgeprops={"width": 0.42, "edgecolor": "white", "linewidth": 1.5},
)
ax3.text(
    0, 0,
    f"总计\n¥{total:,}",
    ha="center",
    va="center",
    fontsize=13,
    fontweight="bold",
)
ax3.set_title("方式三：环形图", fontsize=13)
for t in autotexts3:
    t.set_fontsize(8.5)
    t.set_color("black")

# ===== 方式四：南丁格尔玫瑰图 =====
ax4 = fig.add_subplot(2, 2, 4, projection="polar")
theta = np.linspace(0, 2 * np.pi, len(categories), endpoint=False)
width = 2 * np.pi / len(categories)

ax4.bar(
    theta,
    amounts,
    width=width * 0.9,
    color=colors,
    edgecolor="white",
    linewidth=1.0,
)
ax4.set_theta_zero_location("N")
ax4.set_theta_direction(-1)
ax4.set_xticks(theta)
ax4.set_xticklabels([])
ax4.set_yticklabels([])
ax4.set_title("方式四：南丁格尔玫瑰图", fontsize=13)

# ===== 3. 共用图例 =====
legend_labels = [
    f"{c}  ¥{a:,}（{a / total:.1%}）"
    for c, a in zip(categories, amounts)
]

fig.legend(
    wedges1,
    legend_labels,
    loc="lower center",
    ncol=3,
    frameon=False,
    fontsize=9,
    bbox_to_anchor=(0.5, 0.02),
)

fig.subplots_adjust(
    left=0.06,
    right=0.97,
    top=0.9,
    bottom=0.13,
    wspace=0.25,
    hspace=0.32,
)

plt.show()