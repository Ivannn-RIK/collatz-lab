import sys
from typing import List


def syracuse_sequence(n: int) -> List[int]:
    """Возвращает сиракузскую последовательность для заданного N."""
    if n <= 0:
        raise ValueError("N должно быть положительным целым числом")
    seq = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        seq.append(n)
    return seq


def syracuse_max(n: int) -> int:
    """Находит максимум в сиракузской последовательности без max()."""
    seq = syracuse_sequence(n)
    current_max = seq[0]
    for x in seq[1:]:
        if x > current_max:
            current_max = x
    return current_max


def get_positive_int(prompt: str) -> int:
    """Запрашивает положительное целое число с проверкой."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть положительным.")
            continue
        return value


def task_run() -> None:
    """Пункт меню 1 — сиракузская последовательность и максимум."""
    print("\n--- Гипотеза Коллатца ---")
    n = get_positive_int("Введите натуральное число N: ")
    seq = syracuse_sequence(n)
    mx = syracuse_max(n)
    print(f"Последовательность: {seq}")
    print(f"Максимум: {mx}")


def task_info() -> None:
    """Пункт меню 2 — информация о программе."""
    print("\n--- О программе ---")
    print("Вариант 8: гипотеза Коллатца.")
    print("Функции: syracuse_sequence, syracuse_max.")


def self_test() -> None:
    """Самопроверка корректности функций."""
    assert syracuse_sequence(3) == [3, 10, 5, 16, 8, 4, 2, 1]
    assert syracuse_max(3) == 16
    assert syracuse_sequence(1) == [1]
    assert syracuse_max(1) == 1
    print("Самопроверка пройдена успешно!")


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        self_test()
        sys.exit(0)

    while True:
        print("\n=== МЕНЮ ===")
        print("1. Сиракузская последовательность и максимум")
        print("2. О программе")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            task_run()
        elif choice == "2":
            task_info()
        elif choice == "0":
            print("Выход.")
            sys.exit(0)
        else:
            print("Ошибка: неверный пункт меню.")


if __name__ == "__main__":
    main()
