# Rescoring ASR-гіпотез класичною n-грамною мовною моделлю

**Віктор Димінський** · NLP, домашнє завдання

Для кожного з 500 українських речень ASR видає 8 варіантів. N-грамна модель (KenLM), навчена на UberText 2.0 (news), вибирає варіант з найменшою perplexity.

Звіт: [report/report.pdf](report/report.pdf)

## Результати

| Модель (корпус 8.15M речень) | Exact match |
|---|---|
| Випадковий вибір | 11.2% |
| 1-грам | 67.6% |
| 2-грам | 78.6% |
| **3-грам** | **79.6%** |

| Корпус | 10K | 100K | 1M | 3M | 8.15M |
|---|---|---|---|---|---|
| 3-грам, exact match | 54.8% | 69.0% | 77.2% | 78.2% | 79.6% |

## Структура

| Файл | Що робить |
|---|---|
| `00_setup.ipynb` | збирає KenLM, ставить бібліотеки, перевіряє на іграшковому корпусі |
| `01_corpus.ipynb` | завантажує UberText news, нормалізує, нарізає корпуси 10K–8M |
| `02_train_models.ipynb` | навчає 15 моделей (5 корпусів × n = 1, 2, 3) |
| `03_rescoring.ipynb` | вибір гіпотез, порівняння 1/2/3-грам |
| `04_corpus_size.ipynb` | вплив розміру корпусу, OOV |
| `05_error_analysis.ipynb` | аналіз помилок |
| `text_normalize.py` | нормалізація тексту (спільна для корпусу і гіпотез) |
| `ua_asr_hypotheses_500.jsonl` | тестові дані |
| `results_*.csv`, `errors_*.csv`, `fig_*.png` | результати і графіки |

## Запуск

Потрібно: macOS з Homebrew, Python 3.12, ~12 ГБ на диску.

```bash
python3.12 -m venv .venv
.venv/bin/pip install ipykernel
.venv/bin/python -m ipykernel install --user --name nlp-hw2 --display-name "Python (nlp-hw2)"
```

Далі запустити ноутбуки по черзі в ядрі **Python (nlp-hw2)**: `00` → `01` → `02` → `03` → `04` → `05`.

- `00` сам встановить системні залежності (`brew install cmake boost eigen ...`), збере KenLM у `tools/kenlm` і поставить Python-бібліотеки (kenlm, pandas, matplotlib, tqdm; перевірені версії — у `requirements.txt`).
- `01` завантажує ~1.7 ГБ тексту (кілька хвилин).
- `02` навчає моделі (~4 хв на CPU).

Папки `data/`, `models/`, `tools/` у репозиторій не входять — їх створюють ноутбуки.
