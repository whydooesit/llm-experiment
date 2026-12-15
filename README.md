# llm-experiment

Небольшие опыты, чтобы понять, как работают большие языковые модели.

## Запуск

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python experiment_01_tokenization.py
```

## Опыты

1. `experiment_01_tokenization.py`: одна и та же фраза на русском и английском через токенизаторы `cl100k_base` и `o200k_base`. Результаты пишутся в `results/experiment_01.md` и `results/experiment_01.json`.
