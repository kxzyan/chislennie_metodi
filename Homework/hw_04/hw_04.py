from timeit import repeat
import numpy as np


def loops(a):
    indices = [0] * a.shape[1]
    totals = []
    for i, row in enumerate(a):
        totals.append(sum(row))
        for j, value in enumerate(row):
            if value > a[indices[j], j]:
                indices[j] = i
    return totals, [a[i, j] for j, i in enumerate(indices)], indices


def vector(a):
    return a.sum(1), a.max(0), a.argmax(0)


data = np.random.default_rng(42).normal(size=(200000, 5))
for sample in (data, np.array([[-1, -5], [-2, -3], [-1, -4]])):
    for first, second in zip(loops(sample), vector(sample)):
        np.testing.assert_allclose(first, second, atol=1e-12)
print("Суммы первых строк, максимумы и индексы")
for part in vector(data):
    print(part[:5])
slow, fast = [min(repeat(lambda: f(data), number=1, repeat=3)) for f in (loops, vector)]
print(f"Циклы {slow:.5f} с, NumPy {fast:.5f} с, ускорение {slow/fast:.2f} раза")
