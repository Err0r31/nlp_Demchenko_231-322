# Прокси для LLM

`POST /ask` принимает JSON с полем `query`, отправляет его как сообщение пользователя в `/v1/chat/completions` и возвращает текст модели в поле `answer`.

Если файла `.env` ещё нет, скопируйте `.env.example` в `.env`. Укажите адрес OpenAI-совместимого API (с суффиксом `/v1`), его ключ и имя модели. В примере указан адрес vLLM на хосте Docker Desktop. Для такого подключения запустите vLLM на интерфейсе, доступном контейнеру.

## Docker

Выполните из папки `homework-2`.

```console
docker build -t llm-proxy .
docker run --rm --name llm-proxy -p 5555:5555 --env-file .env llm-proxy
```

### Локальная модель в Docker Desktop

При включённом Docker Model Runner загрузите модель командой `docker model pull ai/qwen2.5:0.5B-F16`. Для запуска контейнера с этой моделью используйте следующие значения в `.env`.

```dotenv
OPENAI_BASE_URL=http://model-runner.docker.internal/engines/v1
OPENAI_API_KEY=local-model-runner
OPENAI_MODEL=ai/qwen2.5:0.5B-F16
```

## Запуск в виртуальном окружении на Windows

С готовым `.venv` выполните последнюю команду. Для создания окружения используйте Python 3.12.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app:app --port 5555
```

При локальном запуске с vLLM на той же машине задайте `OPENAI_BASE_URL=http://127.0.0.1:8000/v1`.

## Проверка

```powershell
$body = @{query = 'почему трава зелёная'} | ConvertTo-Json -Compress
Invoke-RestMethod -Uri http://localhost:5555/ask -Method Post -ContentType 'application/json; charset=utf-8' -Body $body | ConvertTo-Json -Compress
```

При успешном запросе сервис возвращает HTTP 200 и JSON вида `{"answer":"текст ответа модели"}`. Для пустого запроса возвращается HTTP 422, для ошибки подключения к модели или ответа без текста возвращается HTTP 502, при тайм-ауте возвращается HTTP 504.
