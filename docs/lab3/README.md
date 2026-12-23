# Лабораторная работа № 3 — Обработка массивов

**Тема:** случайные числа, чтение и запись массивов, сортировки пузырьком,
выбором, вставками и подсчётом, двоичный поиск, измерение времени.

**Что это:** продолжение `mathtool`. Добавлены команды для работы с массивами
целых чисел из диапазона `-100..100`.

**Тег в Git:** `lab3`

**Задание:** [Лабораторная_работа_3_Обработка_массивов.docx](Лабораторная_работа_3_Обработка_массивов.docx)

## Что появилось в работе

| Команда | Назначение |
| --- | --- |
| `fill` | генерация массива случайных целых чисел |
| `sort` | сортировка массива (в этой работе — `bubble`, `selection`, `insertion`, `counting`) |
| `search` | двоичный поиск значения в массиве, упорядоченном по возрастанию |

Появились файлы:

- `calc/arrays.py` — константы, генерация, проверки, двоичный поиск;
- `calc/sorting.py` — первые четыре сортировки и таблица `METHODS`;
- `example.txt`, `example_sorted.txt`, `small.txt`, `sorted.txt` — примеры
  массивов;
- `data_*.txt` — данные для замеров времени (в истории работы сначала
  назывались `array_*.txt`, затем переименованы в `data_*.txt`).

## Команды и примеры

### fill

```bash
python mathtool.py fill -c 5 --seed 42
python mathtool.py fill -c 20 --min -10 --max 10 --seed 1 -o small.txt
```

Ограничения: количество `1..1 000 000`, значения `-100..100`, `--min <= --max`.
При записи в файл выводится число записанных элементов и имя файла.
С одинаковым `--seed` результат воспроизводится.

### sort

```bash
python mathtool.py sort -m counting -i example.txt
python mathtool.py sort -m bubble -i example.txt --order desc
python mathtool.py sort -m insertion -i small.txt -o sorted.txt
```

Методы этой лабораторной: `bubble`, `selection`, `insertion`, `counting`.
Направление: `asc` (по умолчанию) или `desc`. После вывода массива печатается
«Массив отсортирован.». В `stderr` выводится время сортировки, например:

```text
Время операции sort (counting): 0.000012 с
```

Встроенные `sort` и `sorted` для реализации сортировок не используются.

### search

```bash
python mathtool.py search -v 5 -i sorted.txt
```

Массив должен быть упорядочен по возрастанию; иначе выводится ошибка.
Искомое значение по модулю не больше 1000. Выводится номер элемента с
единицы, при отсутствии значения код возврата — `1`.

## Формат массива

От 1 до 1 000 000 целых чисел в диапазоне `-100..100`. Разделители —
пробелы, переводы строк и запятые. Файл читается в UTF-8 (с BOM), результат
записывается в UTF-8 одной строкой. При вводе с клавиатуры конец ввода —
пустая строка, строка из пробелов или EOF.

## Где смотреть код

- `calc/arrays.py` — `MIN_VALUE`, `MAX_VALUE`, `MAX_COUNT`, `MAX_SEARCH`,
  `fill`, `validate_values`, `validate_bounds`, `is_sorted_ascending`,
  `binary_search`;
- `calc/sorting.py` — `out_of_order`, `bubble`, `selection`, `insertion`,
  `counting`, `METHODS`;
- `mathtool.py` — `read_array`, `write_array`, `measure`, `handle_fill`,
  `handle_sort`, `handle_search`.

## Как посмотреть лабораторную № 3 в Git

```bash
git ls-tree -r --name-only lab3
git show lab3:calc/sorting.py
git diff --stat lab2 lab3
```

На теге `lab3` есть только четыре метода сортировки. `quick`, `merge`,
`heap` и команды `select`, `shuffle` появятся в лабораторных № 4 и № 5.
