"""calc.selection — поиск k-й порядковой статистики.

Разбиение Ломуто со случайным опорным элементом и алгоритм quickselect.
Функция statistic изменяет переданный список, но не сортирует его целиком.
"""

import random


def partition(values, left, right, rng):
    """Разбиение Ломуто: значения не больше опорного собираются слева.

    Возвращает окончательную позицию опорного элемента.
    """
    q = rng.randint(left, right)
    values[q], values[right] = values[right], values[q]
    pivot = values[right]
    i = left
    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]
    return i


def statistic(values, k, seed=None):
    """Значение k-й порядковой статистики (k начинается с 1).

    Возвращает значение, которое стояло бы на месте k после сортировки
    по возрастанию. Полная сортировка не выполняется.
    """
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("номер статистики должен быть целым числом")
    if not values:
        raise ValueError("массив пуст")
    if not 1 <= k <= len(values):
        raise ValueError(f"номер статистики вне диапазона 1..{len(values)}")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        position = partition(values, left, right, rng)
        if target == position:
            return values[position]
        if target < position:
            right = position - 1
        else:
            left = position + 1
    return values[left]
