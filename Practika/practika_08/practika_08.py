from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def iterate(A, b, seidel, tol=1e-10):
    x = np.zeros(len(b))
    history = []
    for step in range(1000):
        old = x.copy()
        for i, row in enumerate(A):
            source = x if seidel else old
            x[i] = (b[i] - row @ source + row[i] * source[i]) / row[i]
        res = np.linalg.norm(A @ x - b, np.inf)
        history.append(res)
        if res < tol:
            return x, history
    raise ArithmeticError("Нет сходимости")


matrices = [
    [[10, -1, 2], [-1, 11, -1], [2, -1, 10]],
    [[5, -1, -2], [-1, 6, -1], [2, -1, 5]],
    [[3, -1, 2], [-1, 4, -1], [2, -1, 3]],
]
b = np.array([6, 25, -11])
for i, A in enumerate(np.array(matrices, dtype=float), 1):
    B = np.eye(3) - A / A.diagonal()[:, None]
    rho = max(abs(np.linalg.eigvals(B)))
    dominant = 2 * abs(A.diagonal()) > abs(A).sum(1)
    estimate = int(np.ceil(np.log(1e-10) / np.log(rho))) if 0 < rho < 1 else None
    print(
        "A",
        i,
        "строгое преобладание",
        dominant,
        "ρ",
        round(rho, 6),
        "оценка шагов",
        estimate,
    )
    for seidel, name in [(False, "Якоби"), (True, "Зейдель")]:
        x, h = iterate(A, b, seidel)
        print(name, len(h), x, "невязка", h[-1])
        assert np.allclose(x, np.linalg.solve(A, b))
        plt.semilogy(
            range(1, len(h) + 1),
            h,
            "--" if seidel else "-",
            label=f"A{i} {name}",
            color=f"C{i-1}",
        )
plt.xlabel("Итерация")
plt.ylabel("Максимальная невязка")
plt.title("Сходимость на трёх системах")
plt.grid(alpha=0.2)
plt.legend()
plt.savefig(Path(__file__).with_name("graph.png"), bbox_inches="tight")
