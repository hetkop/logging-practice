# Интернет технологии — домашние задания

## 1. Тетрис + логирование
Готовый проект в корне (`main.py`).  
Используются все уровни логов (DEBUG, INFO, WARNING, ERROR, CRITICAL).  
Запуск: `python main.py`

## 2. TaskFlow API
Папка `taskflow-api/` — REST API на FastAPI + SQLAlchemy 2 + Alembic + Docker.

### Запуск
```bash
cd taskflow-api
docker compose up --build
```
API: http://localhost:8000/docs  
Health: http://localhost:8000/health

Логирование настраивается через переменную `LOG_LEVEL` (DEBUG, INFO, WARNING, ERROR, CRITICAL).

## 3. CI
GitHub Actions (`.github/workflows/ci.yml`) с тремя job'ами:
- style (ruff)
- analyzer (ruff + mypy)
- tests (pytest)
