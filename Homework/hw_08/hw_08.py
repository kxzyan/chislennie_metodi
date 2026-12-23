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


check([[2, 4, -2], [1, 3, 1], [3, 5, -3]], [2, 7, 1])
for A in [[[10, 2, 1], [1, 8, 2], [2, 1, 12]], [[1, 2, 10], [2, 8, 1], [12, 1, 2]]]:
    check(A, [13, 11, 15], True)
print("Малый первый элемент | ошибка без выбора | с выбором")
for e in [1e-3, 1e-8, 1e-12, 1e-16, 0]:
    A = np.array([[e, 1], [1, 1]])
    b = A @ np.ones(2)
    errors = []
    for mode in [False, True]:
        try:
            x, n = gauss(A, b, mode)
            errors.append(f"{np.max(abs(x-1)):.2e}")
        except ArithmeticError:
            errors.append("остановка")
    print(e, *errors)
    assert np.allclose(gauss(A, b)[0], 1)
