# Карта лабораторных работ

Все пять лабораторных работ — это один развивающийся проект `mathtool`.
В итоговом коде нет отдельных папок `lab1/…lab5/`: каждая следующая работа
дополняет предыдущую. Чтобы понять, где какая лабораторная, ориентируйтесь
на три вещи:

1. **Команда приложения** — какая команда появилась в работе.
2. **Модуль в `calc/`** — где лежит расчётная часть этой команды.
3. **Тег Git** — состояние проекта на момент сдачи работы.

## Быстрая таблица

| Лаба | Тема | Что появилось | Команды | Тег | Подробнее |
| --- | --- | --- | --- | --- | --- |
| № 1 | Решение уравнения | однокомандное приложение, ввод коэффициентов, ветвления, исключения | `solve` | `lab1` | [lab1/README.md](lab1/README.md) |
| № 2 | Обработка числовых рядов | модульная структура, `argparse`, показатели, ряды, интегралы | `solve`, `stats`, `series`, `integrate` | `lab2` | [lab2/README.md](lab2/README.md) |
| № 3 | Обработка массивов | чтение/запись массивов, генерация, 4 сортировки, двоичный поиск, замеры времени | `fill`, `sort`, `search` | `lab3` | [lab3/README.md](lab3/README.md) |
| № 4 | Оптимальные сортировки | быстрая сортировка, слияние, пирамида, сравнение всех 7 методов | `sort` | `lab4` | [lab4/README.md](lab4/README.md) |
| № 5 | Поиск, перемешивание, тесты | quickselect, перемешивание Фишера–Йетса, `unittest` | `select`, `shuffle` | `lab5` | [lab5/README.md](lab5/README.md) |

## Что где в коде

| Файл | Какая лаба | Назначение |
| --- | --- | --- |
| `mathtool.py` | все | точка входа, выбор обработчика, чтение/запись, вывод |
| `cli.py` | № 2 | разбор параметров командной строки через `argparse` |
| `calc/equation.py` | № 1 | `solve`, `validate_coefficients` — решение уравнения |
| `calc/stats.py` | № 2 | показатели последовательности и таблица `REPORT` |
| `calc/series.py` | № 2 | слагаемые рядов, `sum_by_terms`, `sum_by_eps`, `FORMULAS` |
| `calc/integration.py` | № 2 | подынтегральные функции, `left_rectangles`, `FUNCTIONS` |
| `calc/arrays.py` | № 3, № 5 | константы, `fill`, проверки, `binary_search`, `shuffle` |
| `calc/sorting.py` | № 3, № 4 | `bubble`, `selection`, `insertion`, `counting`, `quick`, `merge`, `heap` |
| `calc/selection.py` | № 5 | `partition` (Ломуто), `statistic` (quickselect) |
| `tests/` | № 5 | модульные тесты `unittest` |
| `tests.txt` | № 1–5 | командные тесты и таблица времени |

## Как посмотреть нужную лабораторную в Git

Не переключая ветку, можно посмотреть файлы и различия:

```bash
# какой файл был в лабораторной
git show lab1:mathtool.py
git show lab3:calc/sorting.py

# список файлов на момент лабораторной
git ls-tree -r --name-only lab2

# что именно добавила лабораторная
git diff --stat lab2 lab3
git diff lab3 lab4 -- calc/sorting.py

# коммиты лабораторной
git log --oneline lab3..lab4
```

Полное переключение на старую версию:

```bash
git switch --detach lab3   # открыть состояние после лабораторной № 3
git switch main            # вернуться к итоговому проекту
```

На старых тегах состав команд меньше: например, в `lab1` есть только
`solve`, а в `lab2` ещё нет `fill`, `sort`, `search`, `select`, `shuffle`.
Поэтому демонстрационные команды из карточек ниже выполняйте на `main`,
если явно не указано другое.

## Быстрая проверка: какая команда из какой лабораторной

| Команда | Лабораторная | Где реализована |
| --- | --- | --- |
| `solve` | № 1 | `calc/equation.py`, `handle_solve` |
| `stats` | № 2 | `calc/stats.py`, `handle_stats` |
| `series` | № 2 | `calc/series.py`, `handle_series` |
| `integrate` | № 2 | `calc/integration.py`, `handle_integrate` |
| `fill` | № 3 | `calc/arrays.py`, `handle_fill` |
| `sort -m bubble/selection/insertion/counting` | № 3 | `calc/sorting.py`, `handle_sort` |
| `sort -m quick/merge/heap` | № 4 | `calc/sorting.py`, `handle_sort` |
| `search` | № 3 | `calc/arrays.py`, `handle_search` |
| `select` | № 5 | `calc/selection.py`, `handle_select` |
| `shuffle` | № 5 | `calc/arrays.py`, `handle_shuffle` |

## Что показывать по каждой лабораторной

Выполняйте из корня репозитория:

```bash
# № 1 — решение уравнения
python mathtool.py solve -a 1 -b -3 -c 2

# № 2 — показатели, ряд, интеграл
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --terms 6
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000

# № 3 — генерация, базовая сортировка, поиск
python mathtool.py fill -c 5 --seed 42
python mathtool.py sort -m counting -i example.txt
python mathtool.py search -v 5 -i sorted.txt

# № 4 — оптимальные сортировки
python mathtool.py sort -m quick -i example.txt
python mathtool.py sort -m merge --order desc -i example.txt
python mathtool.py sort -m heap -i example.txt

# № 5 — порядковая статистика, перемешивание, модульные тесты
python mathtool.py select -k 4 -i selection.txt --seed 1
python mathtool.py shuffle -i selection.txt --seed 1
python -m unittest discover -s tests -v
```

Подробные карточки каждой работы со списком функций, параметров и команд —
в соседних каталогах: [`lab1`](lab1/README.md), [`lab2`](lab2/README.md),
[`lab3`](lab3/README.md), [`lab4`](lab4/README.md), [`lab5`](lab5/README.md).
