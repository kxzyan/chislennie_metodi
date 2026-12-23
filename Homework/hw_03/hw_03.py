import numpy as np
from decimal import Decimal

a = np.arange(60).reshape(3, 4, 5)
print(1, a.ndim, a.size, a.shape, a.dtype, a.strides)
print(2, np.arange(1, 5) / 2, np.array([1, 2, 3], dtype="int8") + 127)
for dtype in (np.float32, np.float64):
    print(3, dtype.__name__, Decimal.from_float(float(dtype(0.1))) - Decimal("0.1"))
for m in (
    np.zeros((2, 3)),
    np.ones((2, 3), dtype="int16"),
    np.full((2, 3), 7, dtype="uint8"),
):
    print(4, m.dtype, m.nbytes, m.tolist())
print(
    "Байт на миллион чисел",
    [10**6 * np.dtype(t).itemsize for t in ("float32", "float64")],
)
v = np.arange(24)
for shape in [(2, 12), (3, 2, -1), (6, 4)]:
    print(5, v.reshape(shape).shape, np.shares_memory(v, v.reshape(shape)))
m = v.reshape(4, 6)
print(
    6,
    "flatten и ravel",
    np.shares_memory(m, m.flatten()),
    np.shares_memory(m, m.ravel()),
)
u = np.arange(5)
print(7, u[:, None] + u[None, :], u[:, None].squeeze().shape)
print(8, m.strides, m.T.strides, np.shares_memory(m, m.T))
a = np.arange(6).reshape(2, 3)
print(9, "поэлементно", a * a, "матрично", a @ a.T)
print(10, m.sum(0), m.mean(1), m.max(0))
rng = np.random.default_rng(42)
x = rng.normal(size=(5, 3))
z = (x - x.mean(1, keepdims=True)) / x.std(1, keepdims=True)
print(11, z.mean(1).round(8), z.std(1))
part = v[2:5]
saved = part.copy()
part[0] = -1
print(12, v[:5], saved)
print(13, v[v < 4], v[[1, 4, 5]])
try:
    np.broadcast_shapes((2, 3), (2,))
except ValueError:
    print(
        14,
        "Несовместимые оси. Добавляю размерность",
        np.broadcast_shapes((2, 3), (2, 1)),
    )
raw = rng.normal(20, 2, (30, 4))
raw[7, 2] = 100
bad = np.abs(raw - raw.mean(0)) > 3 * raw.std(0)
clean = raw.copy()
clean[bad] = np.nan
clean = np.where(bad, np.nanmean(clean, axis=0), clean)
norm = (clean - clean.mean(0)) / clean.std(0)
print(15, "Индексы и замена", np.argwhere(bad), clean[7, 2])
print("До нормировки", clean.mean(0), clean.std(0))
print("После", norm.mean(0).round(8), norm.std(0))
assert np.array_equal(raw.T.T, raw) and np.array_equal(
    raw.ravel().reshape(raw.shape), raw
)
assert raw[7, 2] == 100 and np.allclose(norm.std(0), 1) and np.allclose(norm.mean(0), 0)
