import random

def generatePermutations(elements: list[int]) -> list[list[int]]:
    if len(elements) == 0:
        return [[]]

    result: list[list[int]] = []
    for i in range(len(elements)):
        current = elements[i]
        remaining = elements[:i] + elements[i+1:]
        for perm in generatePermutations(remaining):
            result.append([current] + perm)

    return result


def main() -> None:
    print("Введите количество элементов списка:")
    rawN = input()

    if not rawN.isdigit():
        print("Ошибка: нужно ввести натуральное число.")
        return 0;

    number = int(rawN)
    elements: list[int] = [random.randint(1, 9) for _ in range(number)]

    print("Сгенерированный список:")
    print(elements)

    perms = generatePermutations(elements)

    print("Все перестановки:")
    for p in perms:
        print(p)


if __name__ == "__main__":
    main()