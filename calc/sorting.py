"""calc.sorting — сортировки массива целых чисел.

Каждая сортировка оформлена отдельной функцией: она изменяет переданный
список и возвращает None. Направление задаётся параметром descending.
"""

from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(left, right, descending):
    """Проверка, что пара значений стоит не в нужном порядке."""
    if descending:
        return left < right
    return left > right


def earlier(left, right, descending):
    """Проверка, что left должно стоять раньше right."""
    if descending:
        return left > right
    return left < right


def bubble(values, descending=False):
    """Сортировка пузырьком."""
    n = len(values)
    for i in range(n - 1):
        swapped = False
        # После прохода i наибольшие (наименьшие) элементы уже на месте
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """Сортировка выбором."""
    n = len(values)
    for i in range(n - 1):
        best = i
        # Поиск места для очередного элемента среди оставшихся
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортировка вставками."""
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        # Сдвиг больших (меньших) элементов вправо
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values, descending=False):
    """Сортировка подсчётом."""
    counters = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counters[value - MIN_VALUE] += 1
    position = 0
    indexes = range(len(counters))
    if descending:
        indexes = range(len(counters) - 1, -1, -1)
    for number in indexes:
        for _ in range(counters[number]):
            values[position] = number + MIN_VALUE
            position += 1


def quick(values, descending=False):
    """Быстрая сортировка Хоара."""
    quick_range(values, 0, len(values) - 1, descending)


def quick_range(values, left, right, descending):
    """Быстрая сортировка части массива с границами left и right."""
    while left < right:
        pivot = values[(left + right) // 2]
        i = left
        j = right
        while i <= j:
            while earlier(values[i], pivot, descending):
                i += 1
            while earlier(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1
        # Рекурсия только для меньшей части: глубина стека O(log n)
        if j - left < right - i:
            if left < j:
                quick_range(values, left, j, descending)
            left = i
        else:
            if i < right:
                quick_range(values, i, right, descending)
            right = j


def merge(values, descending=False):
    """Сортировка слиянием."""
    merge_range(values, 0, len(values) - 1, descending)


def merge_range(values, left, right, descending):
    """Сортировка слиянием части массива с границами left и right."""
    if left >= right:
        return
    middle = (left + right) // 2
    merge_range(values, left, middle, descending)
    merge_range(values, middle + 1, right, descending)
    merge_parts(values, left, middle, right, descending)


def merge_parts(values, left, middle, right, descending):
    """Слияние двух упорядоченных частей массива."""
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if earlier(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    result.extend(values[i:middle + 1])
    result.extend(values[j:right + 1])
    values[left:right + 1] = result


def heap(values, descending=False):
    """Пирамидальная сортировка."""
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(values, i, n, descending)
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        sift_down(values, 0, end, descending)


def sift_down(values, index, size, descending):
    """Просеивание элемента index в куче размера size."""
    while True:
        selected = index
        for child in (2 * index + 1, 2 * index + 2):
            if child < size and earlier(values[selected], values[child], descending):
                selected = child
        if selected == index:
            return
        values[index], values[selected] = values[selected], values[index]
        index = selected


# Таблица сортировок: имя из командной строки — функция сортировки.
# Добавление сортировки — новая функция и строка таблицы.
METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
    "merge": merge,
    "heap": heap,
}
