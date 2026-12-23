import numpy as np

a = np.arange(1, 13, dtype=np.float64)
m = a.reshape(3, 4)
for data in [a, m]:
    print(data.shape, data.ndim, data.size, data.dtype)
    print(data)
assert np.array_equal(a, m.ravel())
print("Чётные", m[m % 2 == 0], "суммы строк", m.sum(axis=1))
part = m[:, 1:3]
backup = part.copy()
part[0, 0] = 20
print("Исходный массив после записи в срез", m)
print("Копия", backup)
assert m[0, 1] == 20 and backup[0, 0] == 2
centered = m - m.mean(0, keepdims=True)
print("После центрирования", centered.round(3))
print("Средние", centered.mean(0).round(10))
assert np.allclose(centered.mean(0), 0)
