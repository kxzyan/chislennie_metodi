from math import exp, ceil, log2


def bisect(f, left, right, tol, trace=False):
    if left >= right or tol <= 0:
        raise ValueError("Проверьте границы и точность")
    a = f(left)
    b = f(right)
    if a == 0 or b == 0:
        return (left if a == 0 else right), 0
    if a * b > 0:
        raise ValueError("Нет смены знака")
    for step in range(1, 201):
        x = (left + right) / 2
        y = f(x)
        if trace:
            print(f"{step:2}  {left:.8f}  {right:.8f}  {x:.8f}  {y:+.3e}")
        if y == 0 or (right - left) / 2 <= tol:
            return x, step
        if a * y < 0:
            right = x
        else:
            left, a = x, y
    raise ArithmeticError("Не достигнута точность")


print("№   слева      справа      середина    f(x)")
root, n = bisect(lambda x: x**3 - 2 * x - 5, 2, 3, 1e-6, True)
assert abs(root - 2.094551481542327) < 1e-6
for k in [-2, 0, 2]:
    x, n = bisect(lambda t: t**3 - 4 * t, k - 1, k + 1, 1e-8)
    print("Корень, шаги, ошибка", x, n, abs(x - k))
    assert x == k
print("Весь отрезок", bisect(lambda x: x**3 - 4 * x, -3, 3, 1e-8))
for p in (2, 4, 6, 8, 10, 12):
    eps = 10 ** (-p)
    x, n = bisect(lambda x: exp(x) - 3 * x, 0, 1, eps)
    print(f"ε={eps:g} x={x:.12f} вычислений середины {n}, оценка {ceil(log2(1/eps))}")
    assert abs(x - 0.619061286735945) < eps
