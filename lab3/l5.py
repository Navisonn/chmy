def function(x):
    return 1 / (3 * x ** 2 + 4 * x + 2)

def left_rectangle(a, b, h):
    n = round((b - a) / h)
    result = 0.0

    for i in range(n):
        x = a + i * h
        result += function(x)

    return result * h


def right_rectangle(a, b, h):
    n = round((b - a) / h)
    result = 0.0

    for i in range(1, n + 1):
        x = a + i * h
        result += function(x)

    return result * h


def middle_rectangle(a, b, h):
    n = round((b - a) / h)
    result = 0.0

    for i in range(n):
        x = a + (i + 0.5) * h
        result += function(x)

    return result * h


def trapezoid(a, b, h):
    n = round((b - a) / h)

    result = (function(a) + function(b)) / 2

    for i in range(1, n):
        x = a + i * h
        result += function(x)

    return result * h


def simpson(a, b, h):
    n = round((b - a) / h)

    if n % 2 != 0:
        raise ValueError("число интервалов должно быть чётным")

    result = function(a) + function(b)

    for i in range(1, n):
        x = a + i * h

        if i % 2 == 0:
            result += 2 * function(x)
        else:
            result += 4 * function(x)

    return result * h / 3


def runge_romberg(i_h1, i_h2, p):
    denominator = 2 ** p - 1
    error = abs(i_h2 - i_h1) / denominator
    refined_value = i_h2 + (i_h2 - i_h1) / denominator

    return error, refined_value


def calculate_method(name, method, a, b, h1, h2, order):
    result_h1 = method(a, b, h1)
    result_h2 = method(a, b, h2)

    error, refined_value = runge_romberg(
        result_h1,
        result_h2,
        order
    )

    print()
    print(name)
    print(f"Порядок точности p = {order}")
    print(f"Результат при h1 = {h1:.2f}: {result_h1:.10f}")
    print(f"Результат при h2 = {h2:.2f}: {result_h2:.10f}")
    print(f"Погрешность = {error:.10f}")
    print(f"Уточнённое значение = {refined_value:.10f}")

    return refined_value, error


def main():
    a = -2.0
    b = 2.0
    h1 = 1.0
    h2 = 0.5
    print(f"Функция: f(x) = 1 / (3*x^2 + 4*x + 2)")
    print(f"Нижний предел интегрирования: {a}")
    print(f"Верхний предел интегрирования: {b}")
    print(f"Первый шаг h1 = {h1}")
    print(f"Второй шаг h2 = {h2}")
    methods = [
        ("Левые прямоугольники", left_rectangle, 1),
        ("Правые прямоугольники", right_rectangle, 1),
        ("Средние прямоугольники", middle_rectangle, 2),
        ("Метод трапеций", trapezoid, 2),
        ("Метод Симпсона", simpson, 4)
    ]

    results = []

    for name, method, order in methods:
        refined_value, error = calculate_method(name, method, a, b, h1, h2, order)
        results.append((name, refined_value, error))

    print()
    print("Сравнение")
    print(
        f"{'Метод':<28}"
        f"{'Уточнённый интеграл':>22}"
        f"{'Погрешность':>18}"
    )

    for name, value, error in results:
        print(f"{name:<28}{value:>22.10f}{error:>18.10f}")

    best_result = min(results, key=lambda item: item[2])

    print(f"Наименьшая оценка погрешности у метода: {best_result[0]}")
    print(f"Уточнённое значение интеграла: {best_result[1]:.10f}")


if __name__ == "__main__":
    main()
