"""
Задача 12-06. Сортировка выбором

Напишите функцию selection_sort(items), которая возвращает НОВЫЙ
отсортированный список: на каждом шаге ищите минимум в неотсортированном
остатке и ставьте его на место. Встроенные sort/sorted запрещены.

Примеры
--------
selection_sort([3, 1, 2]) → [1, 2, 3]
"""


def selection_sort(items):
    # TODO: копия; поиск минимума в остатке + обмен
    pass
def selection_sort(items):
    result = list(items)              # копия — исходный не трогаем
    n = len(result)
    for i in range(n - 1):
        # ищем индекс минимума в result[i..n-1]
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        # ставим минимум на позицию i
        if min_idx != i:
            result[i], result[min_idx] = result[min_idx], result[i]
    return result