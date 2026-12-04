"""
Задача 12-12. Сколько обменов сделает пузырёк

Напишите функцию swap_count(items), которая возвращает, сколько обменов
соседних элементов выполнит пузырьковая сортировка данного списка.
Это число инверсий: пар (i, j), где i < j, а items[i] > items[j].

Примеры
--------
swap_count([1, 2, 3]) → 0
swap_count([3, 2, 1]) → 3
swap_count([3, 1, 2]) → 2
"""


def swap_count(items):
    # TODO: честный пузырёк со счётчиком обменов (или подсчёт инверсий)
    pass
def swap_count(items):
    a = list(items)          # копия, чтобы не менять исходный
    swaps = 0
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return swaps