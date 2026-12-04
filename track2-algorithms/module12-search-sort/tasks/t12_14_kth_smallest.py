"""
Задача 12-14. K-й по величине

Напишите функцию kth_smallest(items, k), которая возвращает k-й наименьший
элемент списка (k от 1). Список целиком не сортируйте и sorted не вызывайте:
k раз извлекайте минимум из копии списка.

Примеры
--------
kth_smallest([7, 1, 5, 3], 2)  → 3
kth_smallest([9, 2], 1)        → 2
"""


def kth_smallest(items, k):
    # TODO: k раз: найти минимум, удалить его
    pass
def kth_smallest(items, k):
    a = list(items)          # копия, чтобы не менять исходный
    for _ in range(k):
        idx = 0
        for i in range(1, len(a)):
            if a[i] < a[idx]:
                idx = i
        value = a[idx]
        del a[idx]           # удаляем минимум
    return value