import matplotlib.pyplot as plt

def calculate_sums(x, y, degree):
    sums_x = []
    sums_xy = []

    for power in range(2 * degree + 1):
        total = 0.0

        for value in x:
            total += value ** power

        sums_x.append(total)

    for power in range(degree + 1):
        total = 0.0

        for i in range(len(x)):
            total += (x[i] ** power) * y[i]

        sums_xy.append(total)

    return sums_x, sums_xy


def build_normal_system(sums_x, sums_xy, degree):
    size = degree + 1
    matrix = []
    vector = []

    for i in range(size):
        row = []

        for j in range(size):
            row.append(sums_x[i + j])

        matrix.append(row)
        vector.append(sums_xy[i])

    return matrix, vector


def gaussian_elimination(matrix, vector):
    size = len(vector)
    matrix = [row[:] for row in matrix]
    vector = vector[:]

    for i in range(size):
        max_row = i

        for j in range(i + 1, size):
            if abs(matrix[j][i]) > abs(matrix[max_row][i]):
                max_row = j

        matrix[i], matrix[max_row] = matrix[max_row], matrix[i]
        vector[i], vector[max_row] = vector[max_row], vector[i]

        if abs(matrix[i][i]) < 1e-12:
            raise ValueError("Система не имеет единственного решения")

        for j in range(i + 1, size):
            factor = matrix[j][i] / matrix[i][i]

            for k in range(i, size):
                matrix[j][k] -= factor * matrix[i][k]

            vector[j] -= factor * vector[i]

    solution = [0.0] * size

    for i in range(size - 1, -1, -1):
        value = vector[i]

        for j in range(i + 1, size):
            value -= matrix[i][j] * solution[j]

        solution[i] = value / matrix[i][i]

    return solution


def evaluate_polynomial(coefficients, x):
    result = 0.0

    for i in range(len(coefficients)):
        result += coefficients[i] * x ** i

    return result


def calculate_approximation(x, y, coefficients):
    values = []
    residuals = []
    squared_residuals = []
    error_sum = 0.0

    for i in range(len(x)):
        value = evaluate_polynomial(coefficients, x[i])
        residual = y[i] - value
        squared_residual = residual ** 2

        values.append(value)
        residuals.append(residual)
        squared_residuals.append(squared_residual)

        error_sum += squared_residual

    return values, residuals, squared_residuals, error_sum


def print_polynomial(coefficients):
    terms = []

    for i in range(len(coefficients)):
        coefficient = coefficients[i]

        if i == 0:
            terms.append(f"{coefficient:.8f}")
        elif i == 1:
            terms.append(f"{coefficient:.8f} * x")
        else:
            terms.append(f"{coefficient:.8f} * x^{i}")

    print("P(x) =", " + ".join(terms))


def print_normal_system(matrix, vector):
    print("Нормальная система")

    for i in range(len(matrix)):
        equation = []

        for j in range(len(matrix)):
            equation.append(f"({matrix[i][j]:.6f}) * a{j}")

        print(" + ".join(equation), f"= {vector[i]:.6f}")


def print_calculation_table(x, y, values, residuals, squared_residuals):
    print(
        f"{'i':>3} {'x[i]':>10} {'y[i]':>12} "
        f"{'P(x[i])':>14} {'Остаток':>14} {'Квадрат':>14}"
    )

    for i in range(len(x)):
        print(
            f"{i:>3} "
            f"{x[i]:>10.4f} "
            f"{y[i]:>12.6f} "
            f"{values[i]:>14.8f} "
            f"{residuals[i]:>14.8f} "
            f"{squared_residuals[i]:>14.8f}"
        )


def run_approximation(x, y, degree):
    print()
    print(f"МНК. Многочлен степени {degree}")
    sums_x, sums_xy = calculate_sums(x, y, degree)
    for i in range(len(sums_x)):
        print(f"Сумма x в степени {i} = {sums_x[i]:.8f}")

    for i in range(len(sums_xy)):
        print(f"Сумма x в степени {i} * y = {sums_xy[i]:.8f}")

    matrix, vector = build_normal_system(sums_x, sums_xy, degree)

    print()
    print_normal_system(matrix, vector)

    coefficients = gaussian_elimination(matrix, vector)

    print()
    print("Найденные коэффициенты")

    for i in range(len(coefficients)):
        print(f"a{i} = {coefficients[i]:.10f}")

    print()
    print("Приближающий многочлен")
    print_polynomial(coefficients)

    values, residuals, squared_residuals, error_sum = (
        calculate_approximation(x, y, coefficients)
    )

    print()
    print("Таблица расчётов")

    print_calculation_table(
        x,
        y,
        values,
        residuals,
        squared_residuals
    )

    print()
    print(f"Сумма квадратов ошибок = {error_sum:.10f}")

    return coefficients, error_sum


def build_graph(x, y, coefficients_linear, coefficients_quadratic):
    x_plot = []
    y_linear = []
    y_quadratic = []

    steps = 500

    for i in range(steps + 1):
        value = x[0] + (x[-1] - x[0]) * i / steps

        x_plot.append(value)
        y_linear.append(
            evaluate_polynomial(coefficients_linear, value)
        )
        y_quadratic.append(
            evaluate_polynomial(coefficients_quadratic, value)
        )

    plt.figure(figsize=(11, 7))

    plt.scatter(
        x,
        y,
        color="black",
        s=65,
        label="Исходные данные",
        zorder=3
    )

    plt.plot(
        x_plot,
        y_linear,
        linewidth=2,
        label="Многочлен первой степени"
    )

    plt.plot(
        x_plot,
        y_quadratic,
        linewidth=2,
        label="Многочлен второй степени"
    )

    plt.title("Аппроксимация методом наименьших квадратов")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def main():
    x = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    y = [1.0, 1.0032, 1.0512, 1.2592, 1.8192, 3.0]

    print("Исходная таблица")
    print(f"{'i':>3} {'x[i]':>10} {'y[i]':>12}")

    for i in range(len(x)):
        print(f"{i:>3} {x[i]:>10.4f} {y[i]:>12.6f}")

    coefficients_linear, error_linear = run_approximation(
        x,
        y,
        1
    )

    coefficients_quadratic, error_quadratic = run_approximation(
        x,
        y,
        2
    )

    print()
    print("Сравнение результатов")

    print(f"Сумма квадратов ошибок для P1 = {error_linear:.10f}")
    print(f"Сумма квадратов ошибок для P2 = {error_quadratic:.10f}")

    if error_linear > error_quadratic:
        improvement = error_linear - error_quadratic

        print("Лучшее приближение получено многочленом второй степени")
        print(f"Уменьшение суммы квадратов ошибок = {improvement:.10f}")
    else:
        print("Лучшее приближение получено многочленом первой степени")

    build_graph(
        x,
        y,
        coefficients_linear,
        coefficients_quadratic
    )


if __name__ == "__main__":
    main()
