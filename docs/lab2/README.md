# Лабораторная работа № 2 — Обработка числовых рядов

**Тема:** модульная структура приложения, разбор параметров через `argparse`,
показатели числовой последовательности, суммы рядов, численное
интегрирование.

**Что это:** продолжение проекта `mathtool`. Команда `solve` из работы № 1
сохранена, а приложение разделено на точку входа, разбор параметров и
расчётные модули.

**Тег в Git:** `lab2`

**Задание:** [Лабораторная_работа_2_Обработка_числовых_рядов.docx](Лабораторная_работа_2_Обработка_числовых_рядов.docx)

## Что появилось в работе

| Команда | Назначение | Модуль |
| --- | --- | --- |
| `solve` | решение уравнения (из работы № 1) | `calc/equation.py` |
| `stats` | показатели числовой последовательности | `calc/stats.py` |
| `series` | сумма числового ряда | `calc/series.py` |
| `integrate` | численное интегрирование | `calc/integration.py` |

Также появились:

- `cli.py` — построение разборщика команд `build_parser()`;
- `calc/__init__.py` — файл, отмечающий `calc` пакетом;
- общий принцип: расчётные функции не печатают и не читают ввод, а
  возвращают результат; ввод-вывод остаётся в `mathtool.py`;
- таблицы вариантов `stats.REPORT`, `series.FORMULAS`,
  `integration.FUNCTIONS`;
- `numbers.txt` — пример входных данных для `stats`.

## Команды и примеры

### solve

```bash
python mathtool.py solve -a 1 -b -3 -c 2
```

### stats — показатели последовательности

```bash
python mathtool.py stats --input numbers.txt
echo "4 1 5" | python mathtool.py stats
python mathtool.py stats
```

Чисел не более 20, значения конечные, по модулю не более 10000.
Показатель, который невозможно вычислить (например, стандартное отклонение
для одного числа), выводится как `НЕ СУЩЕСТВУЕТ`.

### series — сумма ряда

```bash
python mathtool.py series --func sqplus --terms 6
python mathtool.py series --func sqplus --eps 0.0001
```

Доступные ряды: `sqplus`, `third`, `triplus`, `halfsq`, `nsqplus`,
`nnext`, `ncube`. Указывается ровно один параметр: `--terms` или `--eps`.

### integrate — численное интегрирование

```bash
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

Метод левых прямоугольников. Доступные функции: `ratio`, `root`, `exp`,
`logsq`, `invroot`, `logcube`. Пределы должны входить в допустимый
промежуток функции.

## Где смотреть код

- `cli.py` — параметры всех четырёх команд;
- `mathtool.py` — `handle_solve`, `handle_stats`, `handle_series`,
  `handle_integrate`, чтение чисел `read_numbers`;
- `calc/equation.py` — `solve`, `validate_coefficients`;
- `calc/stats.py` — `total`, `mean`, `variance`, `standard_deviation`,
  `REPORT` и другие показатели;
- `calc/series.py` — `term_sqplus`, `sum_by_terms`, `sum_by_eps`,
  `FORMULAS`;
- `calc/integration.py` — `f_ratio`, `left_rectangles`, `FUNCTIONS`.

## Как посмотреть лабораторную № 2 в Git

```bash
git ls-tree -r --name-only lab2
git show lab2:README.md
git diff --stat lab1 lab2
```

На теге `lab2` ещё нет команд работы с массивами (`fill`, `sort`, `search`)
и команд `select`, `shuffle` — они добавлены в лабораторных № 3 и № 5.
