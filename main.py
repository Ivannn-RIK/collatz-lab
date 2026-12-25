from typing import List


def syracuse_sequence(n: int) -> List[int]:
    """Возвращает сиракузскую последовательность для положительного целого N."""
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError("N должно быть целым положительным числом")

    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence


def syracuse_max(n: int) -> int:
    """Возвращает максимальное значение в сиракузской последовательности для N (без max())."""
    sequence = syracuse_sequence(n)
    current_max = sequence[0]
    for value in sequence[1:]:
        if value > current_max:
            current_max = value
    return current_max
