import math as m
import sys
import random
from mpmath import mp

mp.dps = 80


def compare(title, direct, stable, ref):
    print(title, *(f"{float(abs((mp.mpf(v)-ref)/ref)):.2e}" for v in (direct, stable)))


print(
    "1. Обусловленность sin, sqrt, ln, x−1", 0, 0.5, 1 / m.log(1.001), 1.000001 / 1e-6
)
print("2. Изменение разности", f"{1e-9/1e-8:.0%}")
for e in [1e-4, 1e-8, 1e-12]:
    print("3. (x−1)² = ε, сдвиг", e, m.sqrt(e))
print("Относительные ошибки прямой и преобразованной формул")
x = 1 + 1e-8
compare("4. x²−1", x * x - 1, (x - 1) * (x + 1), mp.mpf(x) ** 2 - 1)
for b in (100, 10**6, 10**9):
    d = m.sqrt(b * b - 4)
    compare(f"5. x²+{b}x+1", (-b + d) / 2, -2 / (b + d), -2 / (b + mp.sqrt(b * b - 4)))
for x in [1e-4, 1e-8, 1e-12, 1e-16]:
    u = mp.mpf(x)
    compare(
        f"6. cos {x}",
        (1 - m.cos(x)) / x**2,
        2 * (m.sin(x / 2) / x) ** 2,
        (1 - mp.cos(u)) / u**2,
    )
    compare(f"8. log {x}", m.log(1 + x), m.log1p(x), mp.log1p(u))
    compare(f"8. exp {x}", m.exp(x) - 1, m.expm1(x), mp.expm1(u))
for x in [1e4, 1e8, 1e16]:
    compare(
        f"7. Корни {x}",
        m.sqrt(x + 1) - m.sqrt(x),
        1 / (m.sqrt(x + 1) + m.sqrt(x)),
        mp.sqrt(mp.mpf(x) + 1) - mp.sqrt(x),
    )
for n in [100, 10000, 100000]:
    terms = [1 / i for i in range(1, n + 1)]
    s = 0.0
    for a in terms:
        s += a
    ref = mp.harmonic(n)
    compare(f"9. Сумма {n}", s, m.fsum(terms), ref)
    print("Ошибка sum", float(abs(sum(terms) - ref)))
print("10. Ошибка ввода 0.1", mp.nstr(mp.mpf(0.1) - mp.mpf("0.1"), 6))
print("11. Эталон 1/3", mp.nstr(mp.mpf(1) / 3, 40))
print("12. Сетка по порядкам величины от 10⁻¹ до 10⁻¹⁷")
print("13. Фиксированный seed")
rng = random.Random(42)
print([rng.randrange(10) for _ in range(5)])
print(
    "14. Шаг у единицы, минимум нормальных, максимум",
    sys.float_info.epsilon,
    sys.float_info.min,
    sys.float_info.max,
)
print("15. Эксперимент для ln(1+x), x и две ошибки")
for k in range(1, 18):
    x = 10.0 ** (-k)
    compare(str(x), m.log(1 + x), m.log1p(x), mp.log1p(mp.mpf(x)))
assert m.log(1 + 1e-17) == 0 and m.log1p(1e-17) > 0
