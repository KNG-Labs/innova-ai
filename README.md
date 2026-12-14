# Innova AI

Сервис отвечает на вопросы по базе знаний, уточняет условия покупки и
передаёт заявку в amoCRM или webhook. Сейчас одна установка обслуживает
одного дилера. Доступны веб-страница, HTTP API и Telegram-бот.

**Стек** — Python 3.13, FastAPI, Pydantic, SQLAlchemy asyncio, PostgreSQL
с pgvector, AG2/OpenRouter, Celery и Redis.

## Быстрый запуск

Нужны Docker Engine и Docker Compose. Команда создаст `.env` из шаблона, если файла ещё нет.

```bash
test -e .env || cp .env.example .env
```

По умолчанию модели работают в режиме заглушек, доставка отключена.
Запустите API и worker вместе с PostgreSQL, Redis и миграциями.

```bash
docker compose up --build api worker
```

- [Демонстрация INNOVA AI](http://localhost:8000/static/widget-demo.html)
- [Swagger / OpenAPI](http://localhost:8000/docs)

В API нет аутентификации. Не публикуйте административные маршруты.
Для [публичного демо](docs/operations/VERCEL_DEPLOY.md) задайте
`PUBLIC_DEMO=1` и `LEAD_DELIVERY_PROVIDER=disabled`.

## Документация

| Задача | Материалы |
|---|---|
| Запустить и проверить сервис | [Разработка и тесты](docs/DEVELOPMENT.md) · [API и чат](docs/API.md) |
| Разобраться в реализации | [Диалог и состояния](docs/ARCHITECTURE.md) · [Доставка заявок](docs/operations/CELERY.md) |
| Проверить качество | [База знаний](docs/RAG/Agent_memory.txt) · [Оценка RAG и диалогов](evals/README.md) · [Langfuse](docs/operations/LANGFUSE.md) |
| Выпустить версию | [CI/CD](docs/operations/CI_CD.md) · [Vercel](docs/operations/VERCEL_DEPLOY.md) · [Прежний VPS](docs/operations/VPS_DEPLOY.md) |
| Изучить планы | [Продуктовые требования](docs/PRD.md) · [Целевая архитектура и диаграммы](docs/System_Design.md) |
