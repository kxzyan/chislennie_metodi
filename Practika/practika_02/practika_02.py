from math import sqrt
from mpmath import mp

mp.dps = 80
print("x      прямой способ   через сумму   две относительные ошибки")
for power in range(0, 21, 2):
    x = 10**power
    ref = mp.sqrt(x + 1) - mp.sqrt(x)
    a = sqrt(x + 1) - sqrt(x)
    b = 1 / (sqrt(x + 1) + sqrt(x))
    ea, eb = [float(abs(v - ref) / ref) for v in [a, b]]
    print(f"1e{power:<3} {a:14.7g} {b:14.7g} {ea:.3e} {eb:.3e}")
    assert eb < 1e-14
