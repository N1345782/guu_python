"""
Задача 12-09 ★. Быстрая сортировка

Напишите функцию quick_sort(items), которая сортирует список быстрой
сортировкой: выберите опорный элемент (например, первый), разложите
остальные на «меньшие», «равные», «большие» и рекурсивно отсортируйте
крайние части. Встроенные sort/sorted запрещены.

Примеры
--------
quick_sort([5, 2, 9, 1]) → [1, 2, 5, 9]
"""


def quick_sort(items):
    # TODO: опорный элемент + три списка + рекурсия
    pass
def quick_sort(items):
    if len(items) <= 1:              # база: 0 или 1 элемент уже отсортирован
        return list(items)           # копия
    pivot = items[0]                 # опорный — первый элемент
    less, equal, greater = [], [], []
    for x in items:
        if x < pivot:
            less.append(x)
        elif x > pivot:
            greater.append(x)
        else:
            equal.append(x)
    return quick_sort(less) + equal + quick_sort(greater)