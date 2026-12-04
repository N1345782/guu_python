"""
Задача 12-08 ★. Сортировка слиянием

Напишите функцию merge_sort(items), которая сортирует список рекурсивной
сортировкой слиянием: список делится пополам, части сортируются рекурсивно
и сливаются (слияние — как в задаче 12-07). Базовый случай: список длины
0–1 уже отсортирован. Встроенные sort/sorted запрещены.

Примеры
--------
merge_sort([5, 2, 9, 1]) → [1, 2, 5, 9]
"""


def merge_sort(items):
    # TODO: база случая; деление пополам; рекурсия; слияние
    pass
def merge_sorted(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def merge_sort(items):
    if len(items) <= 1:              # база: 0 или 1 элемент уже отсортирован
        return list(items)           # копия, чтобы не вернуть тот же объект
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return merge_sorted(left, right)