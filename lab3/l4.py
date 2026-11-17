
def calculate_first_derivative(y, h):
    result = (y[0] - 8 * y[1] + 8 * y[3] - y[4]) / (12 * h)
    return result


def calculate_second_derivative(y, h):
    result = (-y[0]+ 16 * y[1] - 30 * y[2] + 16 * y[3] - y[4]) / (12 * h ** 2)
    return result


def calculate_forward_differences(y):
    differences = [y[:]]

    while len(differences[-1]) > 1:
        current = differences[-1]
        next_row = []

        for i in range(len(current) - 1):
            next_row.append(current[i + 1] - current[i])

        differences.append(next_row)

    return differences


def print_difference_table(differences):
    headers = ["y", "Δy", "Δ²y", "Δ³y", "Δ⁴y"]
    print(" ".join(f"{header:>14}" for header in headers))

    for i in range(len(differences[0])):
        row = []

        for j in range(len(differences)):
            if i < len(differences[j]):
                row.append(f"{differences[j][i]:14.7f}")
            else:
                row.append(" " * 14)

        print(" ".join(row))


def main():
    x = [-0.2, 0.0, 0.2, 0.4, 0.6]
    y = [1.7722, 1.5708, 1.3694, 1.1593, 0.9273]
    x_star = 0.2
    h = 0.2
    print("Исходные данные")
    print(f"{'i':>5} {'x[i]':>12} {'y[i]':>12}")

    for i in range(len(x)):
        print(f"{i:5d} {x[i]:12.4f} {y[i]:12.5f}")

    print()
    print(f"Заданная точка X* = {x_star:.4f}")
    print(f"Шаг таблицы h = {h:.4f}")

    differences = calculate_forward_differences(y)

    print()
    print_difference_table(differences)

    first_derivative = calculate_first_derivative(y, h)
    second_derivative = calculate_second_derivative(y, h)

    print()
    print(f"Первая производная = {first_derivative:.8f}")
    print()
    print(f"Вторая производная = {second_derivative:.8f}")


if __name__ == "__main__":
    main()
