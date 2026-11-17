import math
import matplotlib.pyplot as plt

def f(x):
    return math.sqrt(x)

def multiply_polynomials(p1, p2):
    result = [0.0] * (len(p1) + len(p2) - 1)

    for i in range(len(p1)):
        for j in range(len(p2)):
            result[i + j] += p1[i] * p2[j]

    return result

def evaluate_polynomial(coefficients, x):
    result = 0.0

    for coefficient in reversed(coefficients):
        result = result * x + coefficient

    return result

def polynomial_to_string(coefficients):
    terms = []

    for power, coefficient in enumerate(coefficients):
        if abs(coefficient) < 1e-10:
            continue

        if power == 0:
            term = f"{coefficient:.8f}"
        elif power == 1:
            term = f"{coefficient:.8f}*x"
        else:
            term = f"{coefficient:.8f}*x^{power}"

        terms.append(term)

    return " + ".join(terms).replace("+ -", "- ") if terms else "0"

def lagrange_polynomial(x, y):
    n = len(x)
    coefficients = [0.0] * n

    for i in range(n):
        basis = [1.0]
        denominator = 1.0

        for j in range(n):
            if i != j:
                basis = multiply_polynomials(basis, [-x[j], 1.0])
                denominator *= (x[i] - x[j])

        for k in range(len(basis)):
            coefficients[k] += y[i] * basis[k] / denominator

    return coefficients

def divided_differences(x, y):
    n = len(x)
    table = [[0.0] * n for _ in range(n)]

    for i in range(n):
        table[i][0] = y[i]

    for j in range(1, n):
        for i in range(n - j):
            table[i][j] = (table[i + 1][j - 1] - table[i][j - 1]) / (x[i + j] - x[i])

    return table


def newton_polynomial(x, table):
    n = len(x)
    coefficients = [table[0][0]]
    basis = [1.0]

    for i in range(1, n):
        basis = multiply_polynomials(basis, [-x[i - 1], 1.0])

        for j in range(len(basis)):
            if len(coefficients) <= j:
                coefficients.append(0.0)

            coefficients[j] += table[0][i] * basis[j]

    return coefficients


def newton_value(x, table, point):
    n = len(x)
    result = table[0][n - 1]

    for i in range(n - 2, -1, -1):
        result = result * (point - x[i]) + table[0][i]

    return result


def print_divided_differences(x, table):
    n = len(x)
    print(
        f"{'x_i':>12}",
        f"{'f(x_i)':>14}",
        f"{'1-я разность':>16}",
        f"{'2-я разность':>16}",
        f"{'3-я разность':>16}"
    )

    for i in range(n):
        values = [
            f"{table[i][j]:.8f}" if i + j < n else ""
            for j in range(n)
        ]

        print(
            f"{x[i]:>12.4f}",
            f"{values[0]:>14}",
            f"{values[1]:>16}",
            f"{values[2]:>16}",
            f"{values[3]:>16}"
        )


def run_variant(name, x, x_star):
    y = [f(xi) for xi in x]
    print("\n1. Узлы и значения функции")
    print(f"{'i':>5} {'x_i':>15} {'y_i':>20}")

    for i in range(len(x)):
        print(f"{i:>5} {x[i]:>15.6f} {y[i]:>20.10f}")

    lagrange_coefficients = lagrange_polynomial(x, y)

    print("\n2. Интерполяционный многочлен Лагранжа")
    print("L(x) =", polynomial_to_string(lagrange_coefficients))

    table = divided_differences(x, y)

    print("\n3. Таблица разделенных разностей")
    print_divided_differences(x, table)

    newton_coefficients = newton_polynomial(x, table)

    print("\n4. Ньютон:")
    print("N(x) =", polynomial_to_string(newton_coefficients))

    lagrange_result = evaluate_polynomial(lagrange_coefficients, x_star)
    newton_result = newton_value(x, table, x_star)
    exact_result = f(x_star)

    lagrange_error = abs(exact_result - lagrange_result)
    newton_error = abs(exact_result - newton_result)
    difference = abs(lagrange_result - newton_result)

    print(f"\nЗаданная точка: x* = {x_star}")
    print(f"Значение многочлена Лагранжа: {lagrange_result:.12f}")
    print(f"Значение многочлена Ньютона:  {newton_result:.12f}")
    print(f"Точное значение функции:      {exact_result:.12f}")
    print(f"Абсолютная погрешность Лагранжа: {lagrange_error:.12e}")
    print(f"Абсолютная погрешность Ньютона:  {newton_error:.12e}")
    print(f"Разность результатов методов:    {difference:.12e}")

    print("\nПроверка прохождения через узлы")

    for i in range(len(x)):
        value = evaluate_polynomial(lagrange_coefficients, x[i])

        print(
            f"x = {x[i]:.2f}, "
            f"L(x) = {value:.10f}, "
            f"f(x) = {y[i]:.10f}"
        )

    graph_x = [
        x[0] + (x[-1] - x[0]) * i / 500
        for i in range(501)
    ]

    function_y = [f(xi) for xi in graph_x]

    lagrange_y = [
        evaluate_polynomial(lagrange_coefficients, xi)
        for xi in graph_x
    ]

    newton_y = [
        newton_value(x, table, xi)
        for xi in graph_x
    ]

    plt.figure(figsize=(11, 7))

    plt.plot(
        graph_x,
        function_y,
        label="Исходная функция f(x) = sqrt(x)",
        linewidth=2
    )

    plt.plot(
        graph_x,
        lagrange_y,
        "--",
        label="Многочлен Лагранжа",
        linewidth=2
    )

    plt.plot(
        graph_x,
        newton_y,
        ":",
        label="Многочлен Ньютона",
        linewidth=2
    )

    plt.scatter(
        x,
        y,
        color="red",
        s=65,
        label="Узлы интерполяции",
        zorder=5
    )

    plt.scatter(
        [x_star],
        [lagrange_result],
        color="green",
        marker="*",
        s=180,
        label="Точка интерполяции x*",
        zorder=6
    )

    plt.axvline(x_star, color="gray", linestyle="--", alpha=0.5)

    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def main():
    variants = {
        "7а": [0.0, 1.7, 3.4, 5.1],
        "7б": [0.0, 1.7, 4.0, 5.1]
    }

    x_star = 3.0

    for variant_name, nodes in variants.items():
        run_variant(variant_name, nodes, x_star)


if __name__ == "__main__":
    main()
