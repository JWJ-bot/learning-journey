from pathlib import Path

import numpy as np
from itertools import combinations
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
COLORS = ("#2563ae", "#d45339", "#19866a", "#7653ad", "#a36c0a")


def save_csv(name, values, header, formats):
    np.savetxt(ROOT / name, values, delimiter=",", header=header, comments="", fmt=formats)


def font(size):
    for name in ("msyh.ttc", "simsun.ttc", "PingFang.ttc", "NotoSansCJK-Regular.ttc",
                 "NotoSansCJKsc-Regular.otf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    raise RuntimeError("绘图需要中文字体，请安装微软雅黑、宋体或思源黑体。")


def scatter(points, labels, title, limits, centers=None, boundary=None, support=None):
    image = Image.new("RGB", (670, 475), "#ffffff")
    draw = ImageDraw.Draw(image)
    left, top, right, bottom = 68, 70, 639, 387
    x_min, x_max, y_min, y_max = limits

    def xy(point):
        x, y = point
        return (left + (x - x_min) / (x_max - x_min) * (right - left),
                bottom - (y - y_min) / (y_max - y_min) * (bottom - top))

    draw.text((left, 25), title, fill="#15243a", font=font(27))
    for x in range(int(np.ceil(x_min)), int(np.floor(x_max)) + 1):
        px, _ = xy((x, 0))
        draw.line((px, top, px, bottom), fill="#e2e8f0")
        draw.text((px, bottom + 9), str(x), fill="#334155", font=font(15), anchor="mt")
    for y in range(int(np.ceil(y_min)), int(np.floor(y_max)) + 1):
        _, py = xy((0, y))
        draw.line((left, py, right, py), fill="#e2e8f0")
        draw.text((left - 9, py), str(y), fill="#334155", font=font(15), anchor="rm")
    draw.rectangle((left, top, right, bottom), outline="#90a0b6")
    draw.text(((left + right) / 2, 427), "x1", fill="#23344b", font=font(17), anchor="mm")
    draw.text((19, (top + bottom) / 2), "x2", fill="#23344b", font=font(17), anchor="mm")

    if boundary is not None:
        w, b = boundary
        for level in (-1, 0, 1):
            intersections = []
            for y in (y_min, y_max):
                if abs(w[0]) > 1e-12:
                    x = (level - b - w[1] * y) / w[0]
                    if x_min <= x <= x_max:
                        intersections.append(xy((x, y)))
            for x in (x_min, x_max):
                if abs(w[1]) > 1e-12:
                    y = (level - b - w[0] * x) / w[1]
                    if y_min < y < y_max:
                        intersections.append(xy((x, y)))
            if len(intersections) == 2:
                draw.line(intersections, fill="#23344b" if level == 0 else "#8c9cb0",
                          width=3 if level == 0 else 1)
    for point, label in zip(points, labels):
        px, py = xy(point)
        draw.ellipse((px - 5, py - 5, px + 5, py + 5), fill=COLORS[label], outline="white")
    if centers is not None:
        for px, py in map(xy, centers):
            draw.line((px - 8, py - 8, px + 8, py + 8), fill="#172539", width=3)
            draw.line((px - 8, py + 8, px + 8, py - 8), fill="#172539", width=3)
    if support is not None:
        for px, py in map(xy, support):
            draw.ellipse((px - 10, py - 10, px + 10, py + 10), outline="#172539", width=2)
        draw.text((left, 447), "圆圈：支持向量　深线：分类边界　浅线：间隔线",
                  fill="#334155", font=font(16))
    return image


def hard_margin_svm(negative, positive):
    # 对于两个分离的二维凸包，可以在一个顶点与另一凸包的一条边上找到最近点对。
    # 所有边都包含在由点对组成的候选线段中。
    best_distance = np.inf
    for vertices, other, reverse in ((negative, positive, False), (positive, negative, True)):
        for first, second in combinations(other, 2):
            direction = second - first
            squared_length = direction @ direction
            if squared_length == 0:
                continue
            fractions = np.clip((vertices - first) @ direction / squared_length, 0, 1)
            closest = first + fractions[:, None] * direction
            distances = np.sum((vertices - closest) ** 2, axis=1)
            index = distances.argmin()
            if distances[index] < best_distance:
                best_distance = distances[index]
                pair = (vertices[index], closest[index])
                low, high = pair[::-1] if reverse else pair
    w = 2 * (high - low) / best_distance
    b = -w @ ((low + high) / 2)
    return w, b


def svm():
    rng = np.random.default_rng(43)
    negative = rng.uniform((-4.2, -1.8), (-0.65, 2.0), (30, 2))
    positive = rng.uniform((0.65, -1.55), (4.2, 2.25), (30, 2))
    points = np.vstack((negative, positive))
    labels = np.repeat([-1, 1], 30)
    w, b = hard_margin_svm(negative, positive)
    scores = points @ w + b
    margins = labels * scores
    support = np.isclose(margins, 1, atol=1e-9, rtol=0)
    assert np.all(margins >= 1 - 1e-9) and len(np.unique(labels[support])) == 2
    print(f"分类边界：{w[0]:.6f} × x1 {w[1]:+.6f} × x2 {b:+.6f} = 0")
    correct = int(np.sum(np.sign(scores) == labels))
    print(f"训练集分类正确：{correct}/{len(labels)}")
    print(f"支持向量数：{int(support.sum())}")
    vectors = np.column_stack((np.flatnonzero(support) + 1, labels[support], points[support]))
    for sample, group, x, y in vectors:
        print(f"样本 {int(sample)}，类别 {int(group):+d}，坐标（{x:.6f}，{y:.6f}）")
    save_csv("svm_support_vectors.csv", vectors, "sample,class,x1,x2",
             ["%d", "%d", "%.10f", "%.10f"])
    panel = scatter(points, (labels + 1) // 2, "线性硬间隔 SVM",
                    (-5, 5, -3, 3), boundary=(w, b), support=points[support])
    panel.save(ROOT / "svm.png")
    print("分类图已保存到 svm.png，支持向量已保存到 svm_support_vectors.csv。")


if __name__ == "__main__":
    svm()
