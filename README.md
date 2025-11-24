# Ray-Test

QA-система на основе Retrieval-Augmented Generation (RAG) для поиска ответов по загруженным документам.

## Архитектура

Проект реализован с использованием **Clean Architecture** (https://blog.cleancoders.com/uncle-bob/2012/08/13/the-clean-architecture.html), разделенной на следующие слои:

- **Domain** (`src/domain/`): бизнес-логика, DTO и исключения.
- **Application** (`src/application/`): интерфейсы для interactors и repositories.
- **Infrastructure** (`src/infrastructure/`): адаптеры для контроллеров и репозиториев, драйверы для баз данных.
- **IOC** (`src/ioc/`): dependency injection с использованием библиотеки `dishka`.

Используемые технологии:

- **FastAPI** - веб-фреймворк для API.
- **ChromaDB** - векторная база данных для хранения эмбеддингов документов.
- **OpenAI API** - генерация ответов на вопросы.
- **PostgreSQL** - реляционная база для хранения метаданных.
- **Redis** - кэширование.
- **Alembic** - миграции базы данных.
- **Docker** - контейнеризация.

Проект поддерживает RAG: загруженные документы индексируются в ChromaDB, вопросы обрабатываются через эмбеддинги для поиска релевантных фрагментов, затем генерируется ответ с помощью модели OpenAI.

## Запуск

1. Склонируйте репозиторий.
2. Скопируйте `.env.example` в `.env` и настройте переменные окружения (см. Примечания ниже).
3. Запустите через Docker Compose:

   ```bash
   docker-compose up -d --build
   ```

Приложение будет доступно по адресу: `http://localhost:8080`.

Главная страница: `http://localhost:8080/static/index.html` или `http://localhost:8080/` (проксируется).

## API Документация

Все endpoints доступны с префиксом `/api`, настроенным в FastAPI.

### Health Check

- **GET** `/api/health`
  - Возвращает статус здоровья приложения.

### Загрузка Документов

- **POST** `/api/document`
  - Загружает документ для индексации.
  - Параметры: файл (multipart/form-data).
  - Возвращает статус загрузки.

### Вопросы

- **POST** `/api/questions`
  - Принимает вопрос и возвращает ответ на основе индексированных документов.
  - Тело запроса (JSON):
    ```json
    {
      "question": "Ваш вопрос здесь"
    }
    ```
  - Возвращает ответ от модели.

### Статические Файлы

- **GET** `/api/`
  - Возвращает HTML главной страницы.

Полную документацию API можно просмотреть в Swagger UI: `http://localhost:8080/api/docs`.

## Конфигурация

Переменные окружения определяются в файле `.env`, пример в `.env.example`:

- **App настройки**: ENVIRONMENT, LOG_LEVEL, PORT.
- **CORS**: ALLOW_ORIGINS, ALLOW_METHODS, ALLOW_HEADERS, ALLOW_CREDENTIALS.
- **PostgreSQL**: HOST, PORT, DB, USER, PASSWORD, DEBUG.
- **Redis**: HOST, PORT, PASSWORD, DB.
- **ChromaDB**: HOST, PORT.
- **OpenAI**: API_KEY, API_URL (опционально), MAX_TOKENS.

## Тесты

Запуск тестов производится командой:

```bash
docker-compose exec backend python -m pytest /server/tests/ -v
```

Реализованы модульные и интеграционные тесты с использованием `pytest`.

## Примечания

При первом запуске первый запрос может выполняется дольше, так как происходит скачивание модели для эмбедингов для работы ChromaDB.

В .env файле есть поля

OPENAI_API_KEY=sk-AB123...

API_URL=https://neuroapi.host/v1

API_URL можно оставить пустым и в OPENAI_API_KEY указать свой ключ, либо взять ключ с сайта https://neuroapi.host/dashboard/tokens (как это сделал я).

## Будущие улучшения

- Суммаризаторы для промтов.
- Celery для асинхронности: Перевести генерацию ответов в фоновые задачи
- Локальные LLM: Интеграция Hugging Face/Llama вместо OpenAI API
- GPU кластер: Kubernetes с vLLM для масштабирования инференса
- Потоковые ответы (streaming): WebSockets/SSE для постепенного вывода, улучшает UX для длинных ответов
- Оптимизация поиска документов:
  - Chunking документов на меньшие фрагменты
  - Hybrid search (BM25 + embeddings)
  - MMR (diversity в релевантных результатах)
- Мониторинг и метрики: Prometheus + Grafana для tracking latency, токенов, ошибок
- Кэширование на разных уровнях: In-memory кэш для embeddings, CDN для статических ресурсов
- Rate limiting + токен квоты: Защита от злоупотреблений, лимиты на запросы/токены на пользователя
- Версионирование моделей: A/B testing разных LLM, rollback возможности
- Обработка PDF/других форматов: Расширение поддержки файлов (pdf, docx, html)
- Fine-tuning моделей: Fine-tune на доменных данных для лучших ответов
- Prompt engineering: Few-shot examples, dynamic prompts в зависимости от типа вопроса
- Автоматическое индексирование: Фоновое обновление векторной БД при загрузке документов
