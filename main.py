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


if __name__ == "__main__":
    print(syracuse_sequence(3))