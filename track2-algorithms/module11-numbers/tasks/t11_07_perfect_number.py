"""
Задача 11-07. Совершенное число

Напишите функцию perfect_number(n), которая возвращает True, если n равно
сумме своих делителей, меньших n (например, 6 = 1 + 2 + 3).

Примеры
--------
perfect_number(6)  → True
perfect_number(28) → True
perfect_number(12) → False
"""


def perfect_number(n):
    # TODO: сумма делителей из задачи 11-06 без самого числа
    pass
def divisors(n):
    result = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            result.append(d)
            if d != n // d:
                result.append(n // d)
        d += 1
    return sorted(result)


def perfect_number(n):
    if n < 2:
        return False
    own = [d for d in divisors(n) if d < n]
    return sum(own) == n