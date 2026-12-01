"""cli.py — разбор параметров командной строки.

Разбор выполняется в два этапа: сначала определяется имя команды,
затем разбираются её собственные параметры. Разбор по количеству
параметров не применяется: команд несколько, а количество параметров
их не различает.
"""

import argparse

from calc import arrays, integration, series, sorting


def build_parser():

    parser = argparse.ArgumentParser(
        prog="mathtool",
        description=(
            "mathtool — расчёты над уравнениями, числовыми последовательностями "
            "и массивами"
        ),
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command")


    solve_parser = subparsers.add_parser(
        "solve",
        help="решение уравнения A*x^2 + B*x + C = 0",
        description=(
            "Решение уравнения A*x^2 + B*x + C = 0. Коэффициенты задаются "
            "параметрами -a, -b, -c либо, если они не указаны, "
            "запрашиваются с клавиатуры."
        ),
        allow_abbrev=False,
    )
    solve_parser.add_argument(
        "-a", type=int, help="коэффициент A: целое число по модулю не более 10000"
    )
    solve_parser.add_argument(
        "-b", type=int, help="коэффициент B: целое число по модулю не более 10000"
    )
    solve_parser.add_argument(
        "-c", type=int, help="коэффициент C: целое число по модулю не более 10000"
    )

    # Команда stats: числа читаются из файла или со стандартного ввода
    stats_parser = subparsers.add_parser(
        "stats",
        help="показатели числовой последовательности",
        description=(
            "Вычисление показателей числовой последовательности. Числа "
            "читаются из файла --input либо, если он не задан, "
            "со стандартного ввода."
        ),
        allow_abbrev=False,
    )
    stats_parser.add_argument(
        "--input", help="имя файла с числами; без параметра числа читаются со стандартного ввода"
    )

    # Команда series: сумма числового ряда
    series_parser = subparsers.add_parser(
        "series",
        help="сумма числового ряда",
        description=(
            "Вычисление суммы числового ряда. Указывается ровно один из "
            "параметров --terms и --eps: остановка по количеству слагаемых "
            "либо по достигнутой точности."
        ),
        allow_abbrev=False,
    )
    series_parser.add_argument(
        "--func",
        choices=sorted(series.FORMULAS),
        required=True,
        help="имя суммируемого ряда: " + ", ".join(sorted(series.FORMULAS)),
    )
    series_group = series_parser.add_mutually_exclusive_group(required=True)
    series_group.add_argument("--terms", type=int, help="число слагаемых: от 1 до 10000")
    series_group.add_argument("--eps", type=float, help="точность: больше нуля и не грубее 0.0001")

    # Команда integrate: численное интегрирование
    integrate_parser = subparsers.add_parser(
        "integrate",
        help="численное интегрирование",
        description=(
            "Численное интегрирование методом левых прямоугольников. "
            "Оба предела интегрирования должны лежать в промежутке функции."
        ),
        allow_abbrev=False,
    )
    integrate_parser.add_argument(
        "--func",
        choices=sorted(integration.FUNCTIONS),
        required=True,
        help="имя подынтегральной функции: " + ", ".join(sorted(integration.FUNCTIONS)),
    )
    integrate_parser.add_argument(
        "--from", dest="start", type=float, required=True, help="нижний предел интегрирования"
    )
    integrate_parser.add_argument(
        "--to", dest="stop", type=float, required=True, help="верхний предел интегрирования"
    )
    integrate_parser.add_argument(
        "--steps", type=int, required=True, help="число прямоугольников: от 1 до 100000"
    )

    # Команда fill: генерация массива случайных целых чисел
    fill_parser = subparsers.add_parser(
        "fill",
        help="генерация массива случайных целых чисел",
        description=(
            "Создание массива случайных целых чисел. Результат выводится "
            "на экран либо записывается в файл --output."
        ),
        allow_abbrev=False,
    )
    fill_parser.add_argument(
        "-c", "--count", type=int, required=True,
        help=f"количество элементов: от 1 до {arrays.MAX_COUNT}",
    )
    fill_parser.add_argument(
        "--min", dest="low", type=int, default=arrays.MIN_VALUE,
        help=f"наименьшее значение: от {arrays.MIN_VALUE} до {arrays.MAX_VALUE}",
    )
    fill_parser.add_argument(
        "--max", dest="high", type=int, default=arrays.MAX_VALUE,
        help=f"наибольшее значение: от {arrays.MIN_VALUE} до {arrays.MAX_VALUE}",
    )
    fill_parser.add_argument(
        "--seed", type=int, help="начальное значение генератора"
    )
    fill_parser.add_argument(
        "-o", "--output", help="имя файла для созданного массива"
    )

    # Команда sort: сортировка массива
    sort_parser = subparsers.add_parser(
        "sort",
        help="сортировка массива",
        description=(
            "Сортировка массива. Массив читается из файла --input либо, "
            "если он не задан, со стандартного ввода."
        ),
        allow_abbrev=False,
    )
    sort_parser.add_argument(
        "-m", "--method", choices=sorted(sorting.METHODS), required=True,
        help="метод сортировки: " + ", ".join(sorted(sorting.METHODS)),
    )
    sort_parser.add_argument(
        "--order", choices=("asc", "desc"), default="asc",
        help="направление сортировки: asc — по возрастанию, desc — по убыванию",
    )
    sort_parser.add_argument(
        "-i", "--input", help="имя файла с исходным массивом"
    )
    sort_parser.add_argument(
        "-o", "--output", help="имя файла для отсортированного массива"
    )

    # Команда search: двоичный поиск в упорядоченном массиве
    search_parser = subparsers.add_parser(
        "search",
        help="двоичный поиск значения в упорядоченном массиве",
        description=(
            "Двоичный поиск значения в массиве, упорядоченном по возрастанию. "
            "Массив читается из файла --input либо, если он не задан, "
            "со стандартного ввода."
        ),
        allow_abbrev=False,
    )
    search_parser.add_argument(
        "-v", "--value", type=int, required=True,
        help=f"искомое число: по модулю не более {arrays.MAX_SEARCH}",
    )
    search_parser.add_argument(
        "-i", "--input", help="имя файла с упорядоченным массивом"
    )

    # Команда select: k-я порядковая статистика
    select_parser = subparsers.add_parser(
        "select",
        help="поиск k-й порядковой статистики",
        description=(
            "Поиск значения, которое стояло бы на месте k после сортировки "
            "массива по возрастанию. Массив читается из файла --input либо, "
            "если он не задан, со стандартного ввода."
        ),
        allow_abbrev=False,
    )
    select_parser.add_argument(
        "-k", "--rank", type=int, required=True,
        help="номер статистики: от 1 до длины массива",
    )
    select_parser.add_argument(
        "-i", "--input", help="имя файла с исходным массивом"
    )
    select_parser.add_argument(
        "--seed", type=int, help="начальное значение генератора"
    )

    # Команда shuffle: перемешивание массива
    shuffle_parser = subparsers.add_parser(
        "shuffle",
        help="перемешивание массива",
        description=(
            "Перемешивание массива алгоритмом Фишера–Йетса. Массив читается "
            "из файла --input либо, если он не задан, со стандартного ввода."
        ),
        allow_abbrev=False,
    )
    shuffle_parser.add_argument(
        "-i", "--input", help="имя файла с исходным массивом"
    )
    shuffle_parser.add_argument(
        "--seed", type=int, help="начальное значение генератора"
    )
    shuffle_parser.add_argument(
        "-o", "--output", help="имя файла для перемешанного массива"
    )

    return parser
