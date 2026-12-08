# BERT на IMDB

Решение находится в `bert-imdb.ipynb`. Для повторного запуска откройте терминал в папке `homework-1`. Команды ниже рассчитаны на Python 3.12 и Windows с видеокартой NVIDIA и драйвером, поддерживающим CUDA 12.8. С готовым `.venv` выполните последние две команды.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch==2.8.0 --index-url https://download.pytorch.org/whl/cu128
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:HF_HOME = Join-Path (Get-Location) '.cache/huggingface'
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 bert-imdb.ipynb
```

Для CPU-версии PyTorch используйте индекс `https://download.pytorch.org/whl/cpu` в команде установки `torch`. Первый запуск загружает датасет, веса BERT и метрику из Hugging Face. Команда выполнения сохраняет выводы ячеек в ноутбуке. Чекпоинты, модель и тестовая метрика сохраняются в `bert-imdb/`. Чтобы продолжить прерванное обучение, задайте `IMDB_RESUME_CHECKPOINT` со значением вида `bert-imdb/checkpoint-704` перед запуском ноутбука.
