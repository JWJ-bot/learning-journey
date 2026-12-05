import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 随机生成50名学生成绩
np.random.seed(42)

scores = np.random.normal(75, 10, 50)

# 将成绩转换为整数，并限制在0到100之间
scores = np.round(scores)
scores = np.clip(scores, 0, 100)
scores = scores.astype(int)

# 设置直方图区间
bins = np.arange(0, 101, 10)

# 创建画布
plt.figure(figsize=(10, 6))

# 绘制直方图
counts, edges, patches = plt.hist(
    scores,
    bins=bins,
    edgecolor='black',
    rwidth=0.9
)

# 设置标题和坐标轴
plt.title('50名学生成绩统计直方图')
plt.xlabel('成绩区间')
plt.ylabel('学生人数')

# 设置横坐标
plt.xticks(
    np.arange(5, 100, 10),
    ['0-9', '10-19', '20-29', '30-39',
     '40-49', '50-59', '60-69',
     '70-79', '80-89', '90-100']
)

# 添加网格线
plt.grid(axis='y', linestyle='--', alpha=0.5)

# 在柱子上显示人数
for i in range(len(counts)):
    plt.text(
        (edges[i] + edges[i+1]) / 2,
        counts[i],
        str(int(counts[i])),
        ha='center',
        va='bottom'
    )

# 显示图形
plt.show()

# 输出成绩数据
print("50名学生的成绩：")
print(scores)

# 输出统计结果
print("平均成绩：", np.mean(scores))
print("最高成绩：", np.max(scores))
print("最低成绩：", np.min(scores))