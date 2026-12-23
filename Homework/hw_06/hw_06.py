from pathlib import Path
import matplotlib.pyplot as plt


def solve(f, df, method, a, b, tol=1e-10):
    history = []
    if method == "Бисекция" and f(a) * f(b) > 0:
        return None, history, "нет смены знака"
    for _ in range(100):
        if method == "Бисекция":
            x = (a + b) / 2
        elif method == "Ньютон":
            if abs(df(a)) < 1e-15:
                return None, history, "малая производная"
            x = a - f(a) / df(a)
        else:
            if abs(f(b) - f(a)) < 1e-15:
                return None, history, "малая разность"
            x = b - f(b) * (b - a) / (f(b) - f(a))
        value = f(x)
        history.append(abs(value))
        if abs(value) <= tol:
            return x, history, "корень"
        if method == "Бисекция":
            if f(a) * value <= 0:
                b = x
            else:
                a = x
        elif method == "Ньютон":
            a = x
        else:
            a, b = b, x
    return None, history, "лимит шагов"


f = lambda x: x**3 - 2 * x - 5
g = lambda x: x**4 - 2 * x + 2
for name in ["Бисекция", "Ньютон", "Секущие"]:
    x, h, status = solve(f, lambda t: 3 * t * t - 2, name, 1, 3)
    print(name, status, x, len(h), f"|f|={h[-1]:.3g}")
    assert x is not None and abs(f(x)) <= 1e-10
    plt.semilogy(range(1, len(h) + 1), [max(v, 1e-16) for v in h], ".-", label=name)
plt.xlabel("Шаг")
plt.ylabel("|f(x)|")
plt.title("Поиск нуля кубического многочлена")
plt.grid(alpha=0.25)
plt.legend()
plt.savefig(Path(__file__).with_name("graph.png"), bbox_inches="tight")
minimum = 2 ** (-1 / 3)
print("Минимум второй функции", minimum, g(minimum))
for m, a, b in [
    ("Ньютон", 0, 0),
    ("Ньютон", -2, 0),
    ("Секущие", 2, 1),
    ("Бисекция", 1, 2),
    ("Бисекция", -2, -1),
]:
    x, h, status = solve(g, lambda t: 4 * t**3 - 2, m, a, b)
    print(m, a, b, status, len(h), "min |f|", min(h, default=None))
    assert x is None
