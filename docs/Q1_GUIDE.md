# Воспроизведение вычислительного эксперимента

[Выполненный блокнот](../notebooks/q1_experiment.ipynb) и
[отчёт](Q1_EXPERIMENT.md) содержат результаты расчётов. Для проверки
основных чисел достаточно сохранённых массивов. Внешние данные нужны
для отдельных опытов и полного повторного выполнения блокнота.

## Окружения

Команды выполняются из корня проекта в оболочке Bash или Zsh.
Расчёты выполнены с Python 3.13.9, NumPy 2.5.5 и SciPy 1.18.1.
Версии NumPy и SciPy входят в контрольную сумму конфигурации.
Для рисунков использован Matplotlib 3.11.2.

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -e '.[lab]' numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
```

Для независимого опыта с двумя узлами и построения сводного рисунка
из сохранённых результатов выполните

```bash
.venv/bin/python -m dagselect.batch_slopes
.venv/bin/python scripts/make_q1_figures.py --only highlight
```

Первая команда печатает [таблицу наклонов](../results/q1/batch_slopes.md),
вторая записывает `highlight.png` и `highlight.pdf` в `results/q1/figures/`.

Для запуска алгоритмов из литературы (PC, GES, GIES, GnIES, IGSP, UT-IGSP,
NOTEARS, SINDy) требуется отдельное окружение `.venv-baselines`.
Для установки NOTEARS нужен Git.

```bash
python3.13 -m venv .venv-baselines
.venv-baselines/bin/python -m pip install -r environment-q1-baselines.txt
```

Запускайте `scripts/run_q1_baselines.py` из этого окружения с ключом `-I`.
Для выполнения блокнота достаточно основного окружения.

## Проверка результата

В разделе 7.4 [отчёта](Q1_EXPERIMENT.md) постановка 3 соответствует одной
шумовой интервенции в известный узел. Параметры 100 выборок и четырёх
независимых цепей записаны в [конфигурации](../results/q1/e3p_n10_single.json).
В таблице результатов `MH uniform` обозначает эти четыре цепи.
Сравним потери лучшего проверенного графа и порождающего графа с точным
минимумом по всем графам. Используем тот же допуск на округление, что
и в [расчёте](../src/dagselect/experiment_metrics.py).

```bash
.venv/bin/python - <<'PY'
import json
from pathlib import Path

import numpy as np
from dagselect.experiment_search import MEASURES

base = Path("results/q1/e3p_n10_single")
config = json.loads(base.with_suffix(".json").read_text())["configuration"]
j = [method["name"] for method in config["methods"]].index("MH uniform")
with np.load(base.with_suffix(".npz")) as data:
    m = dict(zip(MEASURES, data["measures"][:, j, :].T))
    minimum = data["reference"]
    tolerance = 1e-9 * np.maximum(1, np.abs(minimum))
    hit = np.abs(m["best_loss"] - minimum) <= tolerance
    correct = (m["exact"] == 1) & (m["chosen_ties"] == 1)
    optimal = np.abs(data["truth_loss"] - minimum) <= tolerance
    unique = optimal & (data["exact_minimisers"] == 1)
    print(hit.sum(), correct.sum(), (hit & correct).sum())
    print(unique.sum(), (optimal & ~unique).sum(), (~optimal).sum())
PY
```

Первая строка `72 3 2` даёт число попаданий в глобальный минимум,
однозначных восстановлений среди проверенных графов и совпадений
обоих событий. Во второй строке `5 61 34` посчитаны выборки, где
порождающий граф единственный достигает глобального минимума, делит его
с другими графами или имеет большие потери.

## Данные

**Световой туннель (IV).** Уже первый рисунок блокнота с примерами
графов использует записи стенда. Для повторного выполнения скачайте
[набор Causal Chambers](https://github.com/juangamella/causal-chamber/tree/main/datasets/lt_interventions_standard_v1)
(Gamella, Peters и Bühlmann, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))
в новый или пустой каталог. Сценарий проверяет контрольные суммы
архива и распаковывает записи.

```bash
.venv/bin/python -I scripts/fetch_q1_chambers.py ../causal-chambers
export DAGSELECT_CHAMBERS_DIR="$(cd ../causal-chambers/lt_interventions_standard_v1 && pwd)"
.venv/bin/python scripts/build_q1.py
```

При следующем запуске в новой оболочке повторите только `export`
и команду сборки. Можно указать путь к уже подготовленному каталогу
`lt_interventions_standard_v1` с файлом `manifest.json`. Сборка заменяет
`notebooks/q1_experiment.ipynb` выполненным блокнотом из
[исходного текста](../notebooks/q1_experiment_text.md).
Вариант `--no-execute` перезаписывает блокнот без вывода ячеек.

**Физические уравнения (I).** В статье и блокноте используется сохранённая
коллекция `results/lab4/collection.npz`. Сценарии сверяют её SHA-256
с записью соответствующего расчёта. Для пересчёта по исходным полям
потребуется около 197 МБ данных. Поместите файлы в `data/lab4/raw/`
по относительным путям из [списка источников](../data/lab4/manifest.json).
В списке указаны контрольные суммы и версии источников. Для
`turbine/measurement_crop.npz` приведена процедура подготовки среза
из измерений [DataverseNO](https://doi.org/10.18710/SX0ZQT).

Сборщик самой коллекции использует отдельную проверку актуальности.
Сохранённая коллекция её не проходит. Даже без `--rebuild` сценарий
`scripts/build_lab4_collection.py` может заменить файл, после чего
контрольные суммы зависимых расчётов изменятся. Для самостоятельной
пересборки коллекции работайте в отдельной копии проекта с исходными
полями и затем пересчитайте зависящие от неё результаты.

```bash
.venv/bin/python scripts/build_lab4_collection.py --rebuild
```

**Цепочки сосредоточенных элементов (II) и случайные линейные модели (III)**
генерируются по начальным числам из конфигураций.

## Состав

| Материалы | Где искать |
|---|---|
| Критерий и поиск | [Модули выбора графа](../src/dagselect/) и [семплер на двудольных графах](../src/graphmh/) |
| Сценарии | [Запуск расчётов, сборка рисунков и блокнота](../scripts/) |
| Сохранённые результаты | `results/q1/<часть>.npz` и `<часть>.json`, для семейства II — `results/q1/lumped/` |
| Таблицы | `results/q1/*_tables.md` и `*_tables.json` |
| Примеры | [Наклоны на мини-батчах](../results/q1/batch_slopes.md), [уравнения](../results/q1/equations_examples.md), [состояния четырёх цепей](../results/q1/chain_trace.md) |
| Рисунки | [Статистические графики](../results/q1/figures/) и [физические иллюстрации](../results/q1/physics/) |
| Приложение с анимациями | [Русская версия](../paper/q1_physics_ru.html) и [английская версия](../paper/q1_physics_en.html) открываются локально без сети |
| Статья | [Русская версия](../paper/q1_paper_ru.pdf) и [английская версия](../paper/q1_paper_en.pdf) |
| Таблица обозначений | Приложение A статьи и отдельные листы [по-русски](../paper/q1_notation_ru.pdf) и [по-английски](../paper/q1_notation_en.pdf) |
| Тесты | [Проверки алгоритмов, расчётов и сборки блокнота](../tests/) |

Для каждой части расчёта массивы хранятся в `.npz`, конфигурация,
версии NumPy и SciPy, список сбоев и контрольные суммы — в `.json`.
Сценарий пропускает уже выполненный расчёт при совпадении параметров
и исходных файлов. Попытка загрузить устаревшие результаты выводит
причину расхождения.

## Запуск

Вариант `--quick` запускает сокращённый опыт в `results/q1/quick/`
или `results/q1/lumped_quick/` для семейства II. Ключ `--workers N` задаёт
число процессов, `--rerun` повторяет расчёт, `--tables` пересобирает
таблицы. У `run_q1_experiment.py`, `run_q1_lumped.py`, `run_q1_chambers.py`
и `run_q1_baselines.py` можно выбрать часть ключом `--part ИМЯ`.
Для `run_q1_examples.py` ключи описаны отдельно ниже.

Время в таблице измерено на Apple M4 Pro с 14 ядрами.

| Раздел отчёта | Команда | Время |
|---|---|---|
| 5.5. Два узла, МНК и стохастический градиентный спуск | `.venv/bin/python -m dagselect.batch_slopes` | около 1 с |
| 7.1, 7.2. критерий, семейство III | `.venv/bin/python scripts/run_q1_experiment.py e1 --workers 6` | 6 мин |
| 7.1. цена ребра | `.venv/bin/python scripts/run_q1_experiment.py e4 --workers 6` | 1 ч 15 мин |
| 7.3. семплер и точное распределение | `.venv/bin/python scripts/run_q1_experiment.py e2 --workers 6` | 14 мин |
| 7.4. поиск при равном бюджете | `.venv/bin/python scripts/run_q1_experiment.py e3v2 --workers 6`, затем `.venv/bin/python scripts/run_q1_experiment.py e3p --workers 6` | 3 ч 10 мин и 4 ч 10 мин |
| 7.5. алгоритмы из литературы | `.venv-baselines/bin/python -I scripts/run_q1_baselines.py --workers 4` | 40 мин |
| 7.6. семейство I | `.venv/bin/python scripts/run_q1_equations.py --workers 3`, затем `.venv-baselines/bin/python -I scripts/run_q1_baselines.py --family equations --workers 3` | 10 мин |
| 7.7. семейство II | `.venv/bin/python scripts/run_q1_lumped.py --workers 6` | 6 ч 30 мин |
| 7.8. семейство IV | `.venv/bin/python -I scripts/run_q1_chambers.py --workers 3`, затем `.venv-baselines/bin/python -I scripts/run_q1_baselines.py --family chambers --workers 4` | 1 ч 35 мин и 25 мин |
| 10.1. примеры уравнений и ход четырёх цепей | `.venv/bin/python scripts/run_q1_examples.py` | 2 с |
| основные рисунки | `.venv/bin/python scripts/make_q1_figures.py` | 10 с |
| те же рисунки с английскими подписями (для статьи), в `results/q1/figures/en/` | `.venv/bin/python scripts/make_q1_figures.py --language en` | 10 с |
| четыре русских рисунка с обозначениями отчёта в `results/q1/report_figures/` | `.venv/bin/python scripts/make_q1_figures.py --report` | по сохранённым данным |
| физические иллюстрации для статьи и отчёта на двух языках | `.venv/bin/python scripts/make_q1_physics.py` | нужен каталог туннеля |
| блокнот | `.venv/bin/python scripts/build_q1.py` | 7 с |

Части настройки генетических алгоритмов
(`e3tune_*`, `e3ptune_*`) считаются тем же сценарием раньше оценочных.
Поиск в семействах II и IV берёт настройки из `e3tune_n8_*`
и `e3tune_n5_*`. Сравнение с алгоритмами из литературы на семействах I
и IV читает части критерия на тех же выборках, поэтому запускается
после них. Тяжёлые прогоны лучше запускать по одному.

Модуль `dagselect.batch_slopes` печатает таблицу в стандартный вывод.
Для её сохранения выполните
`.venv/bin/python -m dagselect.batch_slopes > results/q1/batch_slopes.md`.

`run_q1_examples.py` запускается после расчётов семейства I. Без ключей
он строит обе таблицы. Цепи запускаются, только если след отсутствует,
устарел или указан ключ `--rerun`.

| Ключи | Что строится |
|---|---|
| `--tables` | Только уравнения по частям `equations_criteria` и `baselines_equations`. След не читается. |
| `--trace-only` | Только след и его таблица. SINDy не нужен. |
| `--tables --trace-only` | Таблица следа по `chain_trace.npz` и `chain_trace.json`, без запуска цепей. |

`--examples МОДЕЛЬ …` задаёт список примеров для таблицы уравнений.
При отсутствии исходных данных `--skip-missing` разрешает пропустить
пример и указывает недостающий файл. В полной таблице девять уравнений
шести моделей, включая турбину.

Сценарий статистических рисунков и блокнот читают сохранённые результаты
без повторного запуска поиска. Ключ `--only ИМЯ` ограничивает построение
одним рисунком. Для `graph_examples`, `chambers_price` и `chambers_graph`
нужна переменная `DAGSELECT_CHAMBERS_DIR`.

Для сверки локальной оценки с пакетом GnIES (раздел 9.3) выполните

```bash
.venv-baselines/bin/python -I scripts/run_q1_baselines.py --score-check
```

## Проверки

```bash
.venv/bin/python -m pytest -q tests/test_dagselect_*.py tests/test_build_q1.py
.venv-baselines/bin/python -I -m pytest -q tests/test_dagselect_baselines*.py tests/test_run_q1_baselines_rows.py
.venv/bin/ruff check && .venv/bin/ruff format --check
```

Тесты, которым нужны записи стенда, пропускаются, если переменная
`DAGSELECT_CHAMBERS_DIR` не задана.

## Приложение с анимациями

После сборки рисунков установите Pandoc для преобразования Markdown
в автономные страницы. Все графики и анимации хранятся внутри HTML.
Из каталога `paper/` выполните команды

```bash
pandoc q1_physics_ru.md -f markdown-smart-implicit_figures -t html5 --standalone --self-contained -M lang=ru -M pagetitle="Что измеряет световой туннель" -o q1_physics_ru.html
pandoc q1_physics_en.md -f markdown-smart-implicit_figures -t html5 --standalone --self-contained -M lang=en -M pagetitle="What the light tunnel measures" -o q1_physics_en.html
```

Команды следующего раздела снова выполняются из корня репозитория.

## Статьи и обозначения

```bash
(cd paper && tectonic -X compile q1_paper_en.tex)
(cd paper && tectonic -X compile q1_paper_ru.tex)
(cd paper && tectonic -X compile q1_notation_en.tex && tectonic -X compile q1_notation_ru.tex)
```

Русская статья использует рисунки из `results/q1/figures/` и
`results/q1/physics/`, английская — из подкаталогов `en/`.
Пути к шрифтам DejaVu для русской версии заданы в
[настройках шрифтов](../slides/q1_fonts.tex) относительно каталога `paper/`.
Они рассчитаны на Matplotlib из окружения `.venv` с Python 3.13.
При другой структуре окружения укажите в `Path` фактический путь
к `matplotlib/mpl-data/fonts/ttf/`.

Обе статьи по умолчанию печатаются чёрным. Постановка задачи и раздел
о семплере начинаются с двух английских фрагментов из
`text_dag_likelihood.tex` репозитория
[Causal-Inference](https://github.com/vadim-vic/Causal-Inference).
Исходные фрагменты сохранены в [paper/base_text](../paper/base_text/).
В подключаемом файле `dag_likelihood_genetic_corrected.tex` исправлена
граница длины вектора допустимых направленных пар $d\le n(n-1)$.
В исходном тексте указано $n(n-1)/2$, что ограничивает число рёбер
одного ациклического графа. Обоснование приведено в статье после алгоритма.

## Воспроизводимость

На одной системе повторный расчёт давал те же численные массивы.
В использованном окружении NumPy связан с системной библиотекой Accelerate.
После обновления macOS поменялось округление в последних разрядах,
и повторно сгенерированные выборки получили другой отпечаток.
Сохранённые расчёты выполнялись на Darwin 24.3, семейство I пересчитано
на Darwin 27.2. В этом сравнении выбранные графы и исходы совпали.
Значения критерия отличались не больше чем на $8.6\cdot10^{-4}$ ната.

Пересчитывайте вместе на одной системе расчёты, сопоставляемые
по отпечатку выборки. Это относится к сравнению критерия с алгоритмами
из литературы и к опытам с ценой ребра и свободным членом в туннеле.
При несовпадении отпечатков сборка таблиц останавливается.
