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


fig, axes = plt.subplots(1, 3, figsize=(14, 4), layout="constrained")
experiment(
    axes[0],
    "Экспонента",
    np.arange(0, 3.1, 0.5),
    [1, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086],
    np.arange(0.25, 3, 0.5),
    np.exp,
)
x = np.linspace(-2, 2, 9)
experiment(
    axes[1],
    "Излом в нуле",
    x,
    abs(x),
    np.array([-1.75, -0.75, -0.25, 0.25, 0.75, 1.75]),
    np.abs,
)
hours = np.arange(0, 24, 2)
temp = np.array(
    [15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 23.1, 24.0, 23.2, 20.1, 17.5, 15.8]
)
keep = hours != 12
x, y = hours[keep], temp[keep]
ax = axes[2]
grid = np.linspace(0, 22, 401)
ax.set_title("Температура, °C по часам")
ax.scatter(x, y, color="k", s=15)
ax.scatter(12, temp[6], label="Контроль", marker="*", s=90)
for label, curve, pred in zip(
    ["Линейная", "Лагранж"], interpolate(x, y, grid), interpolate(x, y, 12)
):
    print(label, "12 ч", float(pred), "ошибка", abs(temp[6] - pred))
    ax.plot(grid, curve, label=label)
ax.legend()
fig.savefig(Path(__file__).with_name("graph.png"))
