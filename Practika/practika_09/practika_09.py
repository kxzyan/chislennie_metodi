from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def interpolate(x, y, t):
    x, y, t = map(np.asarray, (x, y, t))
    if np.any(np.diff(x) <= 0) or np.any((t < x[0]) | (t > x[-1])):
        raise ValueError("Проверьте порядок узлов и границы")
    j = np.clip(x.searchsorted(t), 1, len(x) - 1)
    w = (t - x[j - 1]) / (x[j] - x[j - 1])
    linear = y[j - 1] + w * (y[j] - y[j - 1])
    poly = np.zeros_like(t, dtype=float)
    for i, xi in enumerate(x):
        term = np.ones_like(poly)
        for k, xk in enumerate(x):
            if k != i:
                term *= (t - xk) / (xi - xk)
        poly += term * y[i]
    return linear, poly


def experiment(ax, title, x, y, points, func):
    for pred in interpolate(x, y, x):
        assert np.allclose(pred, y)
    grid = np.linspace(x[0], x[-1], 401)
    ax.plot(grid, func(grid), "k--", label="Функция")
    ax.scatter(x, y, color="black", s=18, zorder=4)
    ax.set_title(title)
    ax.grid(alpha=0.2)
    print(title)
    print("x       точно    линейно   Лагранж   |ош. лин.|   |ош. Л.|")
    a, b = interpolate(x, y, points)
    exact = func(points)
    for row in zip(points, exact, a, b, abs(a - exact), abs(b - exact)):
        print(" ".join(f"{v:9.5f}" for v in row))
    for label, curve in zip(["Линейная", "Лагранж"], interpolate(x, y, grid)):
        ax.plot(grid, curve, label=label)
        print(label, "максимальная ошибка на сетке", np.max(abs(curve - func(grid))))
    ax.legend()


fig, axis = plt.subplots(figsize=(8, 4), layout="constrained")
experiment(
    axis,
    "Интерполяция exp(x)",
    np.arange(5),
    [1.0, 2.718, 7.389, 20.086, 54.598],
    np.arange(0.5, 4, 1),
    np.exp,
)
fig.savefig(Path(__file__).with_name("graph.png"))
