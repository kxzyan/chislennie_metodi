import math
from decimal import Decimal as D
from random import Random
import numpy as np


def relative_error(value, exact):
    return abs(value - exact) / abs(exact) if exact else None


def accumulate(values):
    total = 0.0
    for value in values:
        total += value
    return total


print("1. Приближение | абсолютная ошибка | относительная ошибка")
for x, ref in [(3.14, math.pi), (2.718, math.e), (9.8, 9.81), (0.333, 1 / 3)]:
    print(x, f"{abs(x-ref):.7g}", f"{relative_error(x,ref):.5%}")
print(
    "2. Мост и болт",
    f"{relative_error(1247,1250):.2%}",
    f"{relative_error(9.7,10):.2%}",
)
print("3. При нулевом эталоне", relative_error(0.01, 0))
print(
    "4. Границы для 47.3 при ошибке относительно истинного значения",
    47.3 / 1.001,
    47.3 / 0.999,
)
print("5. Равенство допусков при |T| =", 0.3 / 0.005)
print("6. Число значащих цифр")
for s in ["0.004520", "1.2e3", "1.200", "10.03", "0.03050", "2.50e5"]:
    print(s, len(D(s).as_tuple().digits))
print("7.", round(4.738291, 2), "± 0.02")
print("8. Округление половин", [(x, round(x)) for x in [1.5, 2.5, 3.5, 4.5, -2.5]])
terms = [1 / i for i in range(1, 1001)]
print(
    "9. Округление слагаемых и итога",
    sum(round(v, 3) for v in terms),
    round(math.fsum(terms), 3),
)
print("10.", repr(0.1 + 0.2), 0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3))
print("11. Восстановление малого слагаемого", (1 - (1 - 1e-15)) / 1e-15)
values = [0.1] * 10**6
print(
    "12. Ошибки цикла, sum и fsum",
    [f"{fn(values)-100000:.3e}" for fn in (accumulate, sum, math.fsum)],
)
print("13. Разный порядок", accumulate([1e16, 1, -1e16]), accumulate([1e16, -1e16, 1]))
product = 1.0
for _ in range(10000):
    product *= 1.0001
print("14. Ошибка произведения", D.from_float(product) - D("1.0001") ** 10000)
money = D(0)
cent = D("0.01")
for _ in range(10**6):
    money += cent
print("15. Миллион копеек", accumulate([0.01] * 10**6), money)
rng = Random(42)
data = [rng.random() for _ in range(100000)]
print("16. Отклонения от fsum для одной выборки")
for f in (accumulate, sum, np.sum, math.fsum):
    print("np.sum" if f is np.sum else f.__name__, float(f(data)) - math.fsum(data))
assert money == 10000 and relative_error(1, 0) is None
