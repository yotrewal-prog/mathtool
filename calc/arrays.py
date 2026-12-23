import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def validate_count(count):
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


def validate_bounds(low, high):
    if not MIN_VALUE <= low <= MAX_VALUE or not MIN_VALUE <= high <= MAX_VALUE:
        raise ValueError(f"границы значений вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if low > high:
        raise ValueError("минимум больше максимума")


def validate_values(values):
    if not values or len(values) > MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def validate_search_value(value):
    if abs(value) > MAX_SEARCH:
        raise ValueError(f"модуль искомого значения больше {MAX_SEARCH}")


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def shuffle(values, seed=None):
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]


def is_sorted_ascending(values):
    for index in range(len(values) - 1):
        if values[index] > values[index + 1]:
            return False
    return True


def binary_search(values, target):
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
