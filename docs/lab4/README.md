# Лабораторная работа № 4 — Оптимальные сортировки

**Тема:** быстрая сортировка Хоара, сортировка слиянием, пирамидальная
сортировка; сложность алгоритмов и сравнение времени выполнения.

**Что это:** продолжение `mathtool`. Команда `sort` из работы № 3 получила
ещё три метода, а в набор тестов добавлено сравнение времени всех семи
сортировок.

**Тег в Git:** `lab4`

**Задание:** [Лабораторная_работа_4_Оптимальные_сортировки.docx](Лабораторная_работа_4_Оптимальные_сортировки.docx)

## Что появилось в работе

В `calc/sorting.py` добавлены:

- `quick(values, descending=False)` и вспомогательная `quick_range(...)` —
  быстрая сортировка Хоара; рекурсивно обрабатывается только меньшая часть,
  поэтому глубина стека остаётся `O(log n)`;
- `merge(values, descending=False)`, `merge_range(...)`,
  `merge_parts(...)` — сортировка слиянием;
- `heap(values, descending=False)` и `sift_down(...)` — пирамидальная
  сортировка;
- функция `earlier(left, right, descending)` для сравнения элементов.

Теперь `METHODS` содержит все семь методов:

```text
bubble, selection, insertion, counting, quick, merge, heap
```

## Команды и примеры

```bash
python mathtool.py sort -m quick -i example.txt
python mathtool.py sort -m merge --order desc -i example.txt
python mathtool.py sort -m heap -i example.txt -o sorted.txt
```

Параметры и формат вывода те же, что в работе № 3: `--order asc|desc`,
`-i/--input`, `-o/--output`. После сортировки печатается «Массив
отсортирован.», а в `stderr` — строка вида:

```text
Время операции sort (heap): 0.000123 с
```

## Сравнение времени

Для замеров созданы файлы:

- `data_1000.txt` — 1000 элементов;
- `data_3000.txt` — 3000 элементов;
- `data_10000.txt` — 10000 элементов.

Каждый файл создан командой `fill` с `--seed 1` и отсортирован всеми семью
методами по три раза. Результаты сохранены в таблице в конце `tests.txt`.
Измеряется только время сортировки с помощью `time.perf_counter()`.

## Где смотреть код

- `calc/sorting.py` — все семь сортировок и `METHODS`;
- `mathtool.py` — `handle_sort` и `measure` (замер времени);
- `tests.txt` — тесты всех методов и таблица времени;
- `data_*.txt` — данные для сравнения времени.

## Как посмотреть лабораторную № 4 в Git

```bash
git log --oneline lab3..lab4
git diff --stat lab3 lab4
git diff lab3 lab4 -- calc/sorting.py
git show lab4:tests.txt | tail -120
```

На теге `lab4` ещё нет команд `select` и `shuffle` и каталога `tests/` —
они относятся к лабораторной № 5.
