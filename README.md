# Интернет-технологии

## ДЗ 1. Логирование игры

В корне репозитория находится игра на Python и Tkinter. Запуск из графической сессии с установленным Tkinter:

```bash
LOG_LEVEL=DEBUG python main.py
```

Стрелки ← и → перемещают фигуру, ↑ поворачивает, ↓ опускает. Сообщения пишутся в консоль и в `tetris.log`. Переменная `LOG_LEVEL` задаёт минимальный уровень.

| Уровень | Событие |
| --- | --- |
| `DEBUG` | Появление, поворот или фиксация фигуры |
| `INFO` | Открытие окна, очистка линии или завершение игры пользователем |
| `WARNING` | Заблокированное перемещение или поворот |
| `ERROR` | Демонстрационное сообщение по клавише E в английской раскладке |
| `CRITICAL` | Переполнение игрового поля или сбой запуска Tkinter |

## ДЗ 2. CI и настройка логов через окружение

GitHub Actions запускает три независимых задания при push и pull request:

- `style` проверяет код и форматирование через Ruff.
- `analyzer` проверяет типы игры и API через mypy.
- `tests` запускает pytest с PostgreSQL 16.

За уровень логирования игры и API отвечает `LOG_LEVEL`. По умолчанию у игры `DEBUG`, у API `INFO`. API пишет отладочную информацию о запросах, сообщения об изменении записей, предупреждения о конфликтах и пропущенных ресурсах, ошибки операций с БД и критический сбой проверки подключения.

Локальные проверки из корня репозитория:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r taskflow-api/requirements-dev.txt
ruff check .
ruff format --check .
mypy main.py taskflow-api/app
cd taskflow-api
python -m pytest
```

Локальные тесты используют временную SQLite. Чтобы повторить проверку CI, укажите в `TEST_DATABASE_URL` URL отдельной тестовой PostgreSQL.

## ДЗ 3. TaskFlow API

Проект использует FastAPI, Pydantic, синхронный SQLAlchemy 2, PostgreSQL и Alembic.

```bash
cd taskflow-api
cp .env.example .env
docker compose up --build -d --wait
```

Swagger UI доступен по адресу [http://localhost:8000/docs](http://localhost:8000/docs). Маршрут [GET /health](http://localhost:8000/health) проверяет соединение с базой и возвращает `503`, когда оно недоступно. Docker Compose ждёт готовности PostgreSQL, применяет миграции Alembic и запускает API. Команда `docker compose down` останавливает сервисы, сохраняя записи в томе `pgdata`.

У каждого ресурса есть `GET` списка и записи, `POST`, `PATCH` и `DELETE`.

| Ресурс | Путь | Фильтры списка |
| --- | --- | --- |
| Пользователи | `/v1/users` | |
| Проекты | `/v1/projects` | |
| Метки | `/v1/labels` | |
| Задачи | `/v1/tasks` | `project_id`, `status`, `priority`, `assignee_id`, `label_id` |
| Комментарии | `/v1/comments` | `task_id`, `author_id` |

```bash
curl -X POST http://localhost:8000/v1/projects \
  -H 'Content-Type: application/json' -d '{"name":"Учебный проект"}'
curl 'http://localhost:8000/v1/tasks?status=open'
docker compose exec api alembic current
docker compose logs api
```

Адрес БД, уровень логов и реквизиты локальной PostgreSQL можно изменить в `.env`. При смене реквизитов обновите и `DATABASE_URL`. Специальные символы в логине и пароле для URL нужно закодировать. `API_PORT` позволяет изменить внешний порт API.
