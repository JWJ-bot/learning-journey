from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent

def save_csv(name, values, header, formats):
    np.savetxt(ROOT / name, values, delimiter=",", header=header, comments="", fmt=formats)


def regression():
    # 各列依次为年份、人口自然增长率、国民总收入、CPI 增长率和人均 GDP。
    data = np.array([
        [1990, 14.39, 18718, 3.1, 1644],
        [1991, 12.98, 21826, 3.4, 1893],
        [1992, 11.60, 26937, 6.4, 2311],
        [1993, 11.45, 35260, 14.7, 2998],
        [1994, 11.21, 48108, 24.1, 4044],
        [1995, 10.55, 59811, 17.1, 5046],
        [1996, 10.42, 70142, 8.3, 5846],
        [1997, 10.06, 78061, 2.8, 6420],
        [1998, 9.14, 83024, -0.8, 6796],
        [1999, 8.18, 88479, -1.4, 7159],
        [2000, 7.58, 98000, 0.4, 7858],
        [2001, 6.95, 108068, 0.7, 8622],
        [2002, 6.45, 119096, -0.8, 9398],
        [2003, 6.01, 135174, 1.2, 10542],
        [2004, 5.87, 159587, 3.9, 12336],
        [2005, 5.89, 184089, 1.8, 14040],
    ])
    y = data[:, 1]
    predictors = data[:, 2:]
    design = np.column_stack((np.ones(len(y)), predictors))
    coefficients, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    fitted = design @ coefficients
    residuals = y - fitted
    r2 = 1 - (residuals @ residuals) / np.sum((y - y.mean()) ** 2)
    adjusted_r2 = 1 - (1 - r2) * (len(y) - 1) / (len(y) - rank)
    assert rank == 4 and np.allclose(design.T @ residuals, 0, atol=1e-6)
    intercept, gni, cpi, gdp = coefficients
    correlation = np.corrcoef(predictors[:, 0], predictors[:, 2])[0, 1]
    print(f"样本：1990—2005 年，共 {len(y)} 条")
    print(f"预测的人口自然增长率 = {intercept:.6f} {gni:+.9f} × 国民总收入"
          f" {cpi:+.9f} × CPI 增长率 {gdp:+.9f} × 人均 GDP")
    print(f"决定系数 R²：{r2:.4f}")
    print(f"调整后 R²：{adjusted_r2:.4f}")
    print(f"国民总收入与人均 GDP 的相关系数：{correlation:.4f}")
    save_csv("regression.csv", np.column_stack((data, fitted, residuals)),
             "year,y,gni,cpi_growth,gdp_per_capita,fitted,residual",
             ["%d", "%.2f", "%d", "%.1f", "%d", "%.8f", "%.8f"])
    print("逐年实际值、拟合值和残差已保存到 regression.csv。")


if __name__ == "__main__":
    regression()
