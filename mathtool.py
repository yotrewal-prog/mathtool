"""mathtool.py — точка входа приложения mathtool.

Команды:
    python mathtool.py solve -a 1 -b -3 -c 2      решение уравнения
    python mathtool.py stats --input numbers.txt  показатели последовательности
    python mathtool.py series --func sqplus --eps 0.0001
    python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
    python mathtool.py fill -c 20 --seed 1 -o small.txt
    python mathtool.py sort -m quick -i small.txt
    python mathtool.py search -v 5 -i sorted.txt
    python mathtool.py select -k 4 -i selection.txt --seed 1
    python mathtool.py shuffle -i selection.txt --seed 1 -o shuffled.txt

Ввод-вывод сосредоточен здесь: расчётные модули пакета calc ничего не
печатают и не запрашивают ввод, а возвращают результат значением.
"""

import sys
import time

from calc import arrays, equation, integration, selection, series, sorting, stats
from cli import build_parser

def print_error(message):
    print(message, file=sys.stderr)

def read_coefficients_from_keyboard():
    coefficients = {}
    for name in ("A", "B", "C"):
        text = input(f"Введите {name}: ")
        try:
            coefficients[name] = int(text)
        except ValueError:
            raise ValueError("коэффициент не является целым числом") from None
    return coefficients


def get_coefficients(args):
    coefficients = {"A": args.a, "B": args.b, "C": args.c}
    if all(value is None for value in coefficients.values()):
        return read_coefficients_from_keyboard()
    if any(value is None for value in coefficients.values()):
        raise ValueError("укажите все три коэффициента либо ни одного")
    return coefficients


def print_solution(kind, discriminant, roots):
    print(f"Уравнение {kind}")
    if discriminant is not None:
        print(f"Дискриминант: {discriminant}")
    if not roots:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")


def handle_solve(args):
    coefficients = get_coefficients(args)
    equation.validate_coefficients(coefficients)
    kind, discriminant, roots = equation.solve(
        coefficients["A"], coefficients["B"], coefficients["C"]
    )
    print_solution(kind, discriminant, roots)
    return 0


def parse_numbers(source):
    values = []
    for line in source:
        for word in line.split():
            try:
                value = float(word)
            except ValueError:
                raise ValueError(f"{word} не является числом") from None
            values.append(value)
    return values


def read_numbers(path):
    if path is None:
        return parse_numbers(sys.stdin)
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return parse_numbers(handle)
    except OSError:
        raise ValueError("файл не открывается") from None


def parse_array_text(text):
    words = text.replace(",", " ").split()
    values = []
    for word in words:
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом") from None
    return values


def read_array(path):
    if path is not None:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except OSError:
            raise ValueError("файл не открывается") from None
        values = parse_array_text(text)
    else:
        print("Введите числа через пробел (пустая строка — конец):", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
        values = parse_array_text(" ".join(lines))
    arrays.validate_values(values)
    return values


def write_array(path, values):
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(" ".join(str(value) for value in values) + "\n")
    except OSError:
        raise ValueError("файл не записывается") from None
    print(f"Записано элементов: {len(values)} в файл {path}")


def print_array(values):
    print(" ".join(str(value) for value in values))


def measure(name, operation, parameters):
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_stats(args):
    values = read_numbers(args.input)
    stats.validate_values(values)

    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")
    return 0


def handle_series(args):
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        series.validate_terms(args.terms)
        total, count = series.sum_by_terms(term, args.terms)
    else:
        series.validate_eps(args.eps)
        total, count = series.sum_by_eps(term, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.{series.DIGITS}f}")
    return 0


def handle_integrate(args):
    function, formula, low, high, strict = integration.FUNCTIONS[args.func]
    integration.validate_limits(args.start, args.stop, low, high, strict)
    integration.validate_steps(args.steps)
    value = integration.left_rectangles(function, args.start, args.stop, args.steps)

    print(formula)
    print(f"Значение интеграла: {value:.{integration.DIGITS}f}")
    return 0



def handle_fill(args):
    arrays.validate_count(args.count)
    arrays.validate_bounds(args.low, args.high)
    values = arrays.fill(args.count, args.low, args.high, args.seed)

    if args.output is not None:
        write_array(args.output, values)
    else:
        print_array(values)
    return 0


def handle_sort(args):
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"

    measure(f"sort ({args.method})", method, [values, descending])

    if args.output is not None:
        write_array(args.output, values)
    else:
        print_array(values)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    arrays.validate_search_value(args.value)
    values = read_array(args.input)
    if not arrays.is_sorted_ascending(values):
        raise ValueError("массив не упорядочен по возрастанию")

    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def handle_select(args):
    values = read_array(args.input)
    result = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {result}")
    return 0


def handle_shuffle(args):
    values = read_array(args.input)
    arrays.shuffle(values, args.seed)

    if args.output is not None:
        write_array(args.output, values)
    else:
        print_array(values)
    print("Массив перемешан.")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}


def main(argv):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print_error(f"ОШИБКА: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
