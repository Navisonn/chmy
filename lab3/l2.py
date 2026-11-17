
def solve_spline(x, y):
    n = len(x) - 1
    h = [x[i + 1] - x[i] for i in range(n)]

    alpha = [0.0] * (n + 1)

    for i in range(1, n):
        alpha[i] = (
            3 * (y[i + 1] - y[i]) / h[i]
            - 3 * (y[i] - y[i - 1]) / h[i - 1]
        )

    l = [0.0] * (n + 1)
    mu = [0.0] * (n + 1)
    z = [0.0] * (n + 1)

    l[0] = 1.0

    for i in range(1, n):
        l[i] = 2 * (x[i + 1] - x[i - 1]) - h[i - 1] * mu[i - 1]
        mu[i] = h[i] / l[i]
        z[i] = (alpha[i] - h[i - 1] * z[i - 1]) / l[i]

    l[n] = 1.0

    a = y[:-1]
    b = [0.0] * n
    c = [0.0] * (n + 1)
    d = [0.0] * n

    for j in range(n - 1, -1, -1):
        c[j] = z[j] - mu[j] * c[j + 1]
        b[j] = (
            (y[j + 1] - y[j]) / h[j]
            - h[j] * (c[j + 1] + 2 * c[j]) / 3
        )
        d[j] = (c[j + 1] - c[j]) / (3 * h[j])

    return a, b, c[:-1], d, c


def spline_value(x, coefficients, point):
    a, b, c, d, second = coefficients

    for i in range(len(a)):
        if x[i] <= point <= x[i + 1]:
            dx = point - x[i]
            return a[i] + b[i] * dx + c[i] * dx ** 2 + d[i] * dx ** 3

    raise ValueError("Точка находится вне интервала интерполяции")


def main():
    x = [0.0, 1.7, 3.4, 5.1, 6.8]
    y = [0.0, 1.3038, 1.8439, 2.2583, 2.6077]
    x_star = 3.0
    coefficients = solve_spline(x, y)
    a, b, c, d, second = coefficients

    print("Исходные узлы")

    for i in range(len(x)):
        print(f"x[{i}] = {x[i]:.4f}, f[{i}] = {y[i]:.5f}")

    print()
    print("Коэффициенты кубического сплайна")

    for i in range(len(a)):
        print(f"Интервал [{x[i]:.1f}; {x[i + 1]:.1f}]")
        print(f"a = {a[i]:.10f}")
        print(f"b = {b[i]:.10f}")
        print(f"c = {c[i]:.10f}")
        print(f"d = {d[i]:.10f}")
        print()

    print("Вторые производные в узлах")

    for i in range(len(second)):
        print(f"S''({x[i]:.1f}) = {2 * second[i]:.10f}")

    result = spline_value(x, coefficients, x_star)

    print()
    print(f"Заданная точка X* = {x_star:.4f}")
    print(f"Значение сплайна S({x_star}) = {result:.10f}")


if __name__ == "__main__":
    main()
