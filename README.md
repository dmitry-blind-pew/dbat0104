# Инструкция по запуску

Проект рассчитан на запуск в Ubuntu 22.04+

## 1) Перейти в папку проекта

```bash
cd /path/to/project
```

## 2) Проверить версию Python

```bash
python3 --version
```

Ожидается Python `3.10.12`.

## 3) Создать и активировать виртуальное окружение

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4) Установить зависимости

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 5) Подготовить переменные окружения

Скопировать пример:

```bash
cp .env.example .env
```

Параметры БД в `.env`:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=flask_db
DB_USER=admin
DB_PASSWORD=1234
```

## 6) Убедиться, что PostgreSQL запущен

Пример проверки:

```bash
sudo systemctl status postgresql
```

Если база `flask_db` еще не создана, создать ее:

```bash
sudo -u postgres psql -c "CREATE DATABASE flask_db;"
```

## 7) Запуск приложения через flask run

```bash
export FLASK_APP=main.py
export FLASK_ENV=development
flask run
```

После запуска:

- форма: `http://127.0.0.1:5000/`
- результаты: `http://127.0.0.1:5000/results`

## Альтернативный запуск через Docker Compose

Можно поднять приложение и PostgreSQL в контейнерах.

### 1) Перейти в папку проекта

```bash
cd /path/to/project
```

### 2) Собрать и запустить сервисы

```bash
docker compose up --build
```

После запуска:

- Flask: `http://127.0.0.1:5000/`
- Результаты: `http://127.0.0.1:5000/results`
- PostgreSQL (с хоста): `127.0.0.1:5433`

### 3) Остановить контейнеры

```bash
docker compose down
```

Если нужно удалить и том с данными PostgreSQL:

```bash
docker compose down -v
```

## Что реализовано

- Динамическая форма с добавлением и удалением полей на jQuery.
- Сохранение сабмита в PostgreSQL в поле типа `JSONB`.
- Отдельный вью для отображения сохраненных JSON-данных.

## Для ревью

Для прода еще как минимум нужно сделать миграции с версионированием БД вместо [db.create_all()](app/__init__.py#L25) и добавить а также более строгую типизацию и статический анализ, я это понимаю, но не стал реализовывать, чтобы избыточно не усложнять тестовый проект.