import numpy as np

np.set_printoptions(precision=7, suppress=True)


def gauss(A, b, pivot=True, trace=False):
    m = np.column_stack((A, b)).astype(float)
    swaps = 0
    n = len(m)
    for k in range(n):
        pos = k + np.argmax(abs(m[k:, k])) if pivot else k
        if abs(m[pos, k]) < 1e-14:
            raise ArithmeticError("Нулевой ведущий элемент")
        if pos != k:
            m[[k, pos]] = m[[pos, k]]
            swaps += 1
        for i in range(k + 1, n):
            m[i, k:] -= (m[i, k] / m[k, k]) * m[k, k:]
        if trace:
            print("Столбец", k + 1, "ведущая строка", pos + 1)
            print(m)
    x = np.zeros(n)
    for k in reversed(range(n)):
        x[k] = (m[k, -1] - m[k, k + 1 : n] @ x[k + 1 :]) / m[k, k]
    return x, swaps


def check(A, b, trace=False):
    A = np.asarray(A, dtype=float)
    ref = np.linalg.solve(A, b)
    diag = abs(A.diagonal())
    print("Расширенная матрица")
    print(np.column_stack((A, b)))
    print("Запасы по диагонали", 2 * diag - abs(A).sum(1))
    print("det, cond₂", np.linalg.det(A), np.linalg.cond(A))
    print("NumPy", ref)
    for mode in [False, True]:
        x, n = gauss(A, b, mode, trace)
        print(
            "Выбор",
            mode,
            "обменов",
            n,
            "x",
            x,
            "||Ax−b||∞",
            np.linalg.norm(A @ x - b, np.inf),
        )
        assert np.allclose(x, ref)


check([[1, 2, 3, 4], [2, 3, 4, 1], [3, 4, 1, 2], [4, 1, 2, 3]], [30, 25, 24, 27], True)
A = [[1, 2], [2, 4]]
for b in [[3, 6], [3, 7]]:
    r = np.linalg.matrix_rank(A)
    s = np.linalg.matrix_rank(np.column_stack((A, b)))
    print(b, "ранги", r, s, "нет решений" if r != s else "бесконечно много")
A = np.array([[1, 1], [1, 1.000001]])
print("Ранг", np.linalg.matrix_rank(A), "cond", np.linalg.cond(A))
for b in ([2, 2.000001], [2, 2]):
    print(b, gauss(A, b)[0])
