from timeit import repeat
import tracemalloc
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def by_loop(n):
    out = []
    for i in range(n):
        out.append(i * i)
    return out


fig, ax = plt.subplots(1, 3, figsize=(13, 4), layout="constrained")
sizes = [100, 1000, 10000]
for kind in [list, set]:
    times = []
    for n in sizes:
        data = kind(range(n))
        t = min(repeat(lambda: -1 in data, number=2000, repeat=5)) * 1e6 / 2000
        print(kind.__name__, n, f"{t:.4f} мкс")
        times.append(t)
    ax[0].loglog(sizes, times, "o-", label=kind.__name__)
ax[0].set_title("Поиск отсутствующего числа, мкс")
ax[0].set_xlabel("Длина")
sizes = [100000, 1000000]
methods = {
    "append": by_loop,
    "список": lambda n: [i * i for i in range(n)],
    "map": lambda n: list(map(lambda i: i * i, range(n))),
}
for j, (name, fn) in enumerate(methods.items()):
    times = []
    memory = []
    assert fn(20) == by_loop(20)
    for n in sizes:
        ms = min(repeat(lambda: fn(n), number=1, repeat=3)) * 1000
        tracemalloc.start()
        result = fn(n)
        peak = tracemalloc.get_traced_memory()[1] / 2**20
        tracemalloc.stop()
        assert len(result) == n and result[-1] == (n - 1) ** 2
        del result
        print(name, n, f"{ms:.2f} мс {peak:.2f} МиБ")
        times.append(ms)
        memory.append(peak)
    for panel, values in zip(ax[1:], [times, memory]):
        panel.bar(np.arange(2) + (j - 1) * 0.25, values, 0.24, label=name)
        panel.set_xticks([0, 1], ["100 тыс.", "1 млн"])
ax[1].set_title("Квадраты, мс")
ax[2].set_title("Пик памяти Python, МиБ")
for panel in ax:
    panel.legend()
    panel.grid(axis="y", alpha=0.2)
fig.savefig(Path(__file__).with_name("graph.png"))
