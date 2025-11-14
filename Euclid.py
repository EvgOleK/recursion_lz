import random

def gcd(num1: int, num2: int) -> int:
    return gcd(num2, num1 % num2)


def main() -> None:


    print("Введите числа: ")
    rawN1 = input()
    rawN2 = input()

    if not rawN1.isdigit() or not rawN2.isdigit() or int(rawN1) < 1 or int(rawN2) < 1:
        print("Ошибка: нужно ввести натуральные числа.")
        return 0;
        
    num1 = int(rawN1)
    num2 = int(rawN2)
    
    if num1 < num2:
        num1, num2 = num2, num1

    result: int = gcd(num1, num2)

    print("НОД этих чисел:")
    print(result)


if __name__ == "__main__":
    main()
