# Лийваку
# Билет 4. СЛАУ и метод Гаусса

from decimal import Decimal as D, getcontext

print("Лийваку, Билет 4")

getcontext().prec = 3

A = [[D("0.0001"), D("1")], [D("1"), D("1")]]
b = [D("1"), D("2")]


def gauss(A, b, pivot):
    A = [r[:] for r in A]
    b = b[:]
    if pivot and abs(A[1][0]) > abs(A[0][0]):
        A[0], A[1] = A[1], A[0]
        b[0], b[1] = b[1], b[0]
    m = A[1][0] / A[0][0]
    a22 = A[1][1] - m * A[0][1]
    b2 = b[1] - m * b[0]
    y = b2 / a22
    x = (b[0] - A[0][1] * y) / A[0][0]
    return x, y


def residual(x, y):
    getcontext().prec = 50
    r = [b[0] - (A[0][0] * x + A[0][1] * y), b[1] - (A[1][0] * x + A[1][1] * y)]
    getcontext().prec = 3
    return r


getcontext().prec = 50
x_t = D(1) / D("0.9999")
y_t = 2 - x_t
getcontext().prec = 3

x1, y1 = gauss(A, b, False)
x2, y2 = gauss(A, b, True)

print("1) Без выбора главного элемента: x = %s, y = %s" % (x1, y1))
print("2) С выбором главного элемента:  x = %s, y = %s" % (x2, y2))

print("3)")
for name, x, y in (("без выбора", x1, y1), ("с выбором", x2, y2)):
    r = residual(x, y)
    print(name)
    print("  r = (%s, %s)" % (r[0], r[1]))
    print("  abs x = %s, отн x = %s %%" % (abs(x - x_t), abs(x - x_t) / x_t * 100))
    print("  abs y = %s, отн y = %s %%" % (abs(y - y_t), abs(y - y_t) / y_t * 100))
