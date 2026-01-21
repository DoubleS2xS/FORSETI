# FORSETI

Система управления компьютерным клубом (аналог Senet, Langame, SmartShell).

## Технологии

- **Backend**: Python 3.11+, FastAPI
- **Database**: PostgreSQL + SQLAlchemy 2.0
- **Migrations**: Alembic

## Быстрый старт

### 1. Клонировать репозиторий

```bash
git clone https://github.com/YOUR_ORG/FORSETI-1.git
cd FORSETI-1
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Настроить переменные окружения

```bash
cp .env.example .env
# Отредактировать .env с вашими настройками БД
```

### 5. Применить миграции

```bash
alembic upgrade head
```

### 6. Запустить сервер

```bash
uvicorn app.main:app --reload
```

## Структура проекта

```
FORSETI-1/
├── app/
│   ├── __init__.py
│   ├── main.py              # Точка входа FastAPI
│   ├── config.py            # Конфигурация приложения
│   ├── database.py          # Подключение к БД
│   └── models/
│       ├── __init__.py
│       └── check.py         # Модель Check
├── alembic/
│   ├── env.py
│   └── versions/            # Миграции
├── tests/
├── requirements.txt
├── alembic.ini
└── .env.example
```

## Команда

- 4 разработчика

## Roadmap - Месяц 1

- [x] Настройка репозитория
- [ ] Авторизация и БД
- [ ] Учет времени
- [ ] Shell v0.1
