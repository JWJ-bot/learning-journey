from pathlib import Path

import numpy as np
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent


def save_csv(name, values, header, formats):
    np.savetxt(ROOT / name, values, delimiter=",", header=header, comments="", fmt=formats)


def wine_pca():
    # 数据来源：UCI Wine，作者 S. Aeberhard 和 M. Forina，许可证 CC BY 4.0。
    desktop_zip = Path("C:/Users/29312/Desktop/wine.zip")
    if desktop_zip.is_file():
        with ZipFile(desktop_zip) as archive, archive.open("wine.data") as wine_file:
            data = np.loadtxt(wine_file, delimiter=",")
        print(f"数据来源：{desktop_zip} 内的 wine.data")
    else:
        local_data = ROOT / "wine.data"
        data = np.loadtxt(local_data, delimiter=",")
        print(f"数据来源：{local_data}")
    assert data.shape == (178, 14) and np.isfinite(data).all()
    features = data[:, 1:]
    standardized = (features - features.mean(axis=0)) / features.std(axis=0, ddof=1)
    _, singular_values, components = np.linalg.svd(standardized, full_matrices=False)
    # 统一每个主成分的方向，使绝对值最大的载荷为正。
    pivots = np.argmax(np.abs(components), axis=1)
    components *= np.sign(components[np.arange(len(components)), pivots])[:, None]
    ratios = singular_values ** 2 / np.sum(singular_values ** 2)
    cumulative = np.cumsum(ratios)
    count = int(np.searchsorted(cumulative, 0.90, side="right") + 1)
    scores = standardized @ components[:count].T
    assert scores.shape == (178, count) and cumulative[count - 2] <= 0.90 < cumulative[count - 1]
    print(f"样本数：{len(data)}，原始属性数：{features.shape[1]}")
    print(f"保留主成分数：{count}")
    for index, ratio in enumerate(cumulative[:count], start=1):
        print(f"前 {index} 个主成分的累计贡献率：{ratio:.2%}")
    print(f"降维矩阵：{scores.shape[0]} 行 × {scores.shape[1]} 列")
    print("主成分得分已保存到 wine_pca.csv，贡献率已保存到 wine_pca_variance.csv。")
    columns = ",".join(f"PC{i}" for i in range(1, count + 1))
    save_csv("wine_pca.csv", np.column_stack((data[:, 0], scores)),
             "class," + columns, ["%d"] + ["%.10f"] * count)
    save_csv("wine_pca_variance.csv",
             np.column_stack((np.arange(1, len(ratios) + 1), ratios, cumulative)),
             "component,variance_ratio,cumulative_ratio", ["%d", "%.10f", "%.10f"])


if __name__ == "__main__":
    wine_pca()
