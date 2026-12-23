import math
from timeit import repeat
import numpy as np


def variance(a):
    mean = sum(a) / len(a)
    return sum((x - mean) ** 2 for x in a) / len(a)


def center(a):
    means = [sum(col) / len(a) for col in zip(*a)]
    return [[x - m for x, m in zip(row, means)] for row in a]


def maximum(a):
    i = max(range(len(a)), key=a.__getitem__)
    return a[i], i


rng = np.random.default_rng(42)
a = rng.normal(size=1000000)
m = rng.normal(size=(100000, 10))
cases = [
    ("Сумма", a, sum, np.sum),
    ("Дисперсия", a, variance, np.var),
    (
        "sin(x)+x²",
        a,
        lambda v: [math.sin(x) + x * x for x in v],
        lambda v: np.sin(v) + v * v,
    ),
    (
        "Ограничение",
        a,
        lambda v: [max(0, min(1, x)) for x in v],
        lambda v: np.clip(v, 0, 1),
    ),
    ("Суммы строк", m, lambda v: [sum(row) for row in v], lambda v: v.sum(1)),
    ("Центрирование", m, center, lambda v: v - v.mean(0)),
    ("Максимум", a, maximum, lambda v: (v.max(), v.argmax())),
    ("Положительные", a, lambda v: [x for x in v if x > 0], lambda v: v[v > 0]),
    ("Модуль", a, lambda v: [abs(x) for x in v], np.abs),
    ("Интервал", a, lambda v: [x for x in v if -1 < x < 1], lambda v: v[abs(v) < 1]),
]
print("Задача           Python, мс   NumPy, мс   ускорение")
for name, data, slow, fast in cases:
    values = data.tolist()
    assert np.allclose(slow(values), fast(data), atol=1e-10)
    t = min(repeat(lambda: slow(values), number=1, repeat=3))
    u = min(repeat(lambda: fast(data), number=1, repeat=3))
    print(f"{name:16} {1000*t:10.3f} {1000*u:10.3f} {t/u:8.2f}")
