from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
COLORS = ("#2563ae", "#d45339", "#19866a", "#7653ad", "#a36c0a")


def save_csv(name, values, header, formats):
    np.savetxt(ROOT / name, values, delimiter=",", header=header, comments="", fmt=formats)


def kmeans(points, count, rng):
    best = None
    for _ in range(40):
        centers = points[rng.choice(len(points), count, replace=False)].copy()
        for _ in range(300):
            squared = np.sum((points[:, None, :] - centers) ** 2, axis=2)
            labels = squared.argmin(axis=1)
            if len(np.unique(labels)) != count:
                break
            updated = np.array([points[labels == i].mean(axis=0) for i in range(count)])
            if np.allclose(updated, centers, rtol=0, atol=1e-12):
                inertia = float(np.sum((points - updated[labels]) ** 2))
                if best is None or inertia < best[0]:
                    best = inertia, labels.copy(), updated
                break
            centers = updated
    if best is None:
        raise RuntimeError("聚类未得到所有簇均非空的收敛结果。")
    return best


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


def clustering():
    rng = np.random.default_rng(42)
    means = ((-1.35, -0.45), (1.35, -0.35), (0.0, 1.5))
    scales = ((1.02, 0.78), (0.75, 1.1), (1.12, 0.86))
    points = np.vstack([rng.normal(mean, scale, (30, 2)) for mean, scale in zip(means, scales)])
    original = np.repeat(np.arange(3), 30)
    limits = (-5, 5, -4, 5)
    panels = [scatter(points, original, "原始分组，每组 30 个样本", limits)]
    assignments = []
    for count in (3, 4, 5):
        inertia, labels, centers = kmeans(points, count, rng)
        print(f"K = {count}，各簇样本数：{np.bincount(labels).tolist()}，簇内平方和：{inertia:.2f}")
        panels.append(scatter(points, labels, f"K-means 聚类，K = {count}，簇内平方和 {inertia:.2f}",
                              limits, centers=centers))
        assignments.append(labels + 1)
    canvas = Image.new("RGB", (1352, 962), "#e2e8f0")
    names = ("kmeans_original.png", "kmeans_k3.png", "kmeans_k4.png", "kmeans_k5.png")
    for index, (panel, name) in enumerate(zip(panels, names)):
        panel.save(ROOT / name)
        canvas.paste(panel, ((index % 2) * 682, (index // 2) * 487))
    canvas.save(ROOT / "kmeans.png")
    save_csv("kmeans_assignments.csv", np.column_stack((points, original + 1, *assignments)),
             "x1,x2,original_group,k3,k4,k5", ["%.10f", "%.10f", "%d", "%d", "%d", "%d"])
    print("已保存原始分组图、三张聚类图及总览图 kmeans.png。")


if __name__ == "__main__":
    clustering()
