from math import fsum, pi


def relative_error(estimate, actual):
    if actual == 0:
        return None
    return abs(estimate - actual) / abs(actual)


for estimate, actual in [(3.14, pi), (22 / 7, pi), (0.1 + 0.2, 0.3), (1e-10, 0)]:
    print(
        "Оценка",
        estimate,
        "абсолютная ошибка",
        abs(estimate - actual),
        "относительная",
        relative_error(estimate, actual),
    )
for n in [10, 1000, 1000000]:
    values = [0.1] * n
    total = 0.0
    for value in values:
        total += value
    exact = n / 10
    print(
        n, "ошибка цикла", abs(total - exact), "ошибка fsum", abs(fsum(values) - exact)
    )
    assert fsum(values) == exact
