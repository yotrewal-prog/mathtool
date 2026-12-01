"""calc.arrays — массив целых чисел: константы, генерация, проверки, поиск.

Расчётная часть приложения: функции ничего не печатают и не запрашивают
ввод, исходные данные получают параметрами, результат возвращают значением.
"""

import random

# Допустимые значения элементов массива
MIN_VALUE = -100
MAX_VALUE = 100
# Предельное количество элементов массива
MAX_COUNT = 1_000_000
# Предельный модуль искомого значения
MAX_SEARCH = 1000


def validate_count(count):
    """Проверка количества элементов."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


def validate_bounds(low, high):
    """Проверка границ генерации значений."""
    if not MIN_VALUE <= low <= MAX_VALUE or not MIN_VALUE <= high <= MAX_VALUE:
        raise ValueError(f"границы значений вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if low > high:
        raise ValueError("минимум больше максимума")


def validate_values(values):
    """Проверка количества и диапазона значений прочитанного массива."""
    if not values or len(values) > MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def validate_search_value(value):
    """Проверка модуля искомого значения."""
    if abs(value) > MAX_SEARCH:
        raise ValueError(f"модуль искомого значения больше {MAX_SEARCH}")


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создание списка из count случайных целых чисел от low до high."""
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def shuffle(values, seed=None):
    """Перемешивание Фишера–Йетса; список изменяется на месте."""
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]


def is_sorted_ascending(values):
    """Проверка, что массив упорядочен по возрастанию."""
    for index in range(len(values) - 1):
        if values[index] > values[index + 1]:
            return False
    return True


def binary_search(values, target):
    """Двоичный поиск в упорядоченном по возрастанию массиве.

    Возвращает индекс найденного элемента с нуля или None.
    """
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None
