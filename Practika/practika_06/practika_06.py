from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def rotation(degrees):
    t = np.deg2rad(degrees)
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s], [s, c]])


angles = np.arange(7) * np.pi / 3
vertices = np.vstack([np.cos(angles), np.sin(angles)])
fig, ax = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
for label, matrix in [
    ("Исходный", np.eye(2)),
    ("Поворот 45°", rotation(45)),
    ("Отражение", np.array([[0, 1], [1, 0]])),
]:
    v = matrix @ vertices
    ax[0].plot(*v, "o-", label=label)
    ax[0].annotate(
        "", xy=v[:, 1], xytext=v[:, 0], arrowprops=dict(arrowstyle="->", lw=2)
    )
    print(label, "det =", np.linalg.det(matrix), "первая вершина", v[:, 0])
ax[0].set_title("Направление обхода вершин")
points = np.vstack((np.random.default_rng(42).uniform(-2, 2, (2, 200)), np.ones(200)))
S = np.diag([1.5, 0.5, 1.0])
R = np.eye(3)
R[:2, :2] = rotation(60)
T = np.eye(3)
T[:2, 2] = [1, -1]
M = T @ R @ S
out = M @ points
restored = np.linalg.inv(M) @ out
print("Матрица композиции", M)
print("Ошибка возврата", abs(restored - points).max())
assert np.allclose(restored, points) and not np.allclose(S @ R @ T, M)
for label, p in [("Исходные", points), ("После T R S", out)]:
    ax[1].scatter(*p[:2], s=9, label=label)
ax[1].set_title("Масштаб, поворот и перенос")
for panel in ax:
    panel.axis("equal")
    panel.grid(alpha=0.2)
    panel.legend()
fig.savefig(Path(__file__).with_name("graph.png"))
