import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from scipy.interpolate import BarycentricInterpolator, CubicSpline


def f(x):
    """原函数。"""
    return (x**2 - 5 * x + 3) * np.exp(-4 * x) * np.cos(x)


def setup_chinese_font():
    """优先选择系统中可用的中文字体，避免中文标签显示为方框。"""
    candidates = [
        "Microsoft YaHei",
        "SimHei",
        "Noto Sans CJK SC",
        "Source Han Sans SC",
        "WenQuanYi Zen Hei",
        "DejaVu Sans",
    ]
    available = {item.name for item in font_manager.fontManager.ttflist}
    for name in candidates:
        if name in available:
            plt.rcParams["font.sans-serif"] = [name]
            break
    plt.rcParams["axes.unicode_minus"] = False


def main():
    setup_chinese_font()

    # 插值节点：x = 0, 0.1, ..., 1（共 11 个节点）
    x_nodes = np.linspace(0.0, 1.0, 11)
    y_nodes = f(x_nodes)

    # 用于绘制光滑曲线和计算误差的稠密网格
    x_dense = np.linspace(0.0, 1.0, 1001)
    y_true = f(x_dense)

    # 方法一：分段线性插值
    y_linear = np.interp(x_dense, x_nodes, y_nodes)

    # 方法二：三次样条插值
    spline = CubicSpline(x_nodes, y_nodes, bc_type="not-a-knot")
    y_spline = spline(x_dense)

    # 方法三：拉格朗日多项式插值（BarycentricInterpolator 得到同一个插值多项式）
    lagrange = BarycentricInterpolator(x_nodes, y_nodes)
    y_lagrange = lagrange(x_dense)

    methods = [
        ("分段线性插值", y_linear, "#1f77b4", "--", 1.8),
        ("三次样条插值", y_spline, "#d62728", "-.", 1.9),
        ("拉格朗日插值", y_lagrange, "#2ca02c", ":", 2.2),
    ]

    # 输出最大误差和平均绝对误差
    print(f"{'插值方法':<12}{'最大绝对误差':>16}{'平均绝对误差':>16}")
    print("-" * 46)
    for name, y_interp, *_ in methods:
        error = np.abs(y_interp - y_true)
        print(f"{name:<12}{error.max():>16.6e}{error.mean():>16.6e}")

    # 同一个 Figure 中：上图为插值曲线对比，下图为绝对误差
    fig = plt.figure(figsize=(11, 7.4), dpi=160)
    gs = fig.add_gridspec(2, 1, height_ratios=[2.5, 1.0], hspace=0.28)
    ax = fig.add_subplot(gs[0])
    ax_err = fig.add_subplot(gs[1], sharex=ax)

    ax.plot(x_dense, y_true, color="black", linewidth=2.8, label="原函数", zorder=1)
    for name, y_interp, color, linestyle, linewidth in methods:
        ax.plot(
            x_dense,
            y_interp,
            color=color,
            linestyle=linestyle,
            linewidth=linewidth,
            label=name,
            zorder=2,
        )
    ax.plot(
        x_nodes,
        y_nodes,
        "o",
        markersize=6,
        markerfacecolor="white",
        markeredgecolor="black",
        markeredgewidth=1.2,
        label="插值节点",
        zorder=5,
    )

    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(-0.35, 3.25)
    ax.set_ylabel("f(x)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper right", ncol=2, framealpha=0.95)
    ax.set_title("三种插值方法与原函数对比", fontsize=15, fontweight="bold", pad=12)

    # 误差曲线（对数纵轴）；节点处误差为 0，无法显示在对数轴上，故留空
    for name, y_interp, color, linestyle, linewidth in methods:
        error = np.abs(y_interp - y_true)
        error_plot = np.where(error > 1e-10, error, np.nan)
        ax_err.semilogy(
            x_dense,
            error_plot,
            color=color,
            linestyle=linestyle,
            linewidth=linewidth,
            label=name,
        )

    ax_err.set_xlim(0.0, 1.0)
    ax_err.set_ylim(1e-9, 2e-1)
    ax_err.set_xlabel("x")
    ax_err.set_ylabel("绝对误差")
    ax_err.grid(True, which="both", alpha=0.25)
    # 把图例放到误差子图上方，避免遮挡曲线
    ax_err.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=3,
        frameon=False,
    )

    fig.savefig("interpolation_comparison.png", bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
