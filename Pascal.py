import random

def pascalTriangle(number: int) -> list[list[int]]:
    if number == 1:
        return [[1]]

    triangle: list[list[int]] = pascalTriangle(number - 1)
    prevRow: list[int] = triangle[-1]

    newRow: list[int] = [1]
    for i in range(1, len(prevRow)):
        newRow.append(prevRow[i - 1] + prevRow[i])
    newRow.append(1)

    triangle.append(newRow)
    return triangle


def main() -> None:

    print("Введите число: ")
    rawN = input();

    if not rawN.isdigit() or int(rawN) < 1:
        print("Ошибка: размеры должны быть натуральными числами.")
        return 0;

    number = int(rawN)

    triangle = pascalTriangle(number)

    print("Треугольник Паскаля:")
    for row in triangle:
        print(row)


if __name__ == "__main__":
    main()
