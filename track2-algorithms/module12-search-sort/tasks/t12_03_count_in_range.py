"""
Задача 12-03. Сколько в диапазоне

Напишите функцию count_in_range(items, lo, hi), которая возвращает, сколько
элементов списка попадает в отрезок [lo, hi] включительно.

Примеры
--------
count_in_range([1, 5, 3, 8, 2], 2, 5) → 3   (5, 3, 2)
"""


def count_in_range(items, lo, hi):
    # TODO: включение с двумя условиями
    pass
def count_in_range(items, lo, hi):
    return sum(1 for x in items if lo <= x <= hi)