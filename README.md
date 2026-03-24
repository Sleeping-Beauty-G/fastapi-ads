# 📝 Advertisement Service API

FastAPI сервис для управления объявлениями купли/продажи с использованием SQLAlchemy и SQLite базы данных.

## 📌 Описание

Сервис предоставляет REST API для создания, обновления, удаления и поиска объявлений. Данные хранятся в базе данных SQLite через SQLAlchemy ORM.

Поля объявления:

| Поле          | Тип      | Описание                                 |
| ------------- | -------- | ---------------------------------------- |
| `id`          | int      | Уникальный идентификатор (автоинкремент) |
| `title`       | str      | Заголовок объявления                     |
| `description` | str      | Описание объявления                      |
| `chat`        | str      | Контакт/чат для связи                    |
| `author`      | str      | Автор объявления                         |
| `is_cash`     | bool     | Кассовый (True/False)                    |
| `created_at`  | datetime | Дата создания (автоматически)            |

## ⚡ Эндпоинты API
### ➕ Создание объявления

POST /advertisement

Тело запроса:
```
{
  "title": "Продам ноутбук",
  "description": "Почти новый, в идеальном состоянии",
  "chat": "@telegram",
  "author": "Аня",
  "is_cash": true
}
```
Ответ:
```
{
  "id": 1,
  "title": "Продам ноутбук",
  "description": "Почти новый, в идеальном состоянии",
  "chat": "@telegram",
  "author": "Аня",
  "is_cash": true,
  "created_at": "2026-03-23T15:00:00.000000"
}
```
### 🔍 Получение объявления по ID

GET /advertisement/{advertisement_id}

### ✏️ Обновление объявления
```
PATCH /advertisement/{advertisement_id}
```
Пример тела запроса (только поля для обновления):
```
{
  "price": 450000.0,
  "description": "Новый текст описания"
}
```
### ❌ Удаление объявления
```
DELETE /advertisement/{advertisement_id}
```
Ответ:
```
{
  "status": "deleted"
}
```
### 🔎 Поиск объявлений
```
GET /advertisement?title=ноутбук&author=Аня&is_cash=true&created_after=2026-01-01T00:00:00
```
Параметры:

- title — частичное совпадение заголовка (нечувствительно к регистру)
- description — частичное совпадение описания
- author — фильтр по автору
- is_cash — True/False
- created_after — объявления, созданные после указанной даты
- created_before — объявления, созданные до указанной даты

### 🏗️ Структура проекта
```
advertisement_service/
├── main.py          # Эндпоинты FastAPI
├── database.py      # Модель SQLAlchemy и подключение к БД
├── schemas.py       # Pydantic модели
├── requirements.txt # Зависимости проекта
├── Dockerfile       # Docker образ
├── docker-compose.yml # Docker-compose (опционально)
└── README.md        # Документация
```
## ⚙️ Запуск проекта
### Локально
1. Установить зависимости:
```
pip install -r requirements.txt
```
2. Запустить сервис:
```
python main.py
```
### Через Docker
1. Сборка и запуск образа:
```
docker build -t advertisement-service .
docker run -p 9999:9999 advertisement-service
```
### Через Docker Compose (опционально)
```
docker-compose up --build
```
## 📄 Документация API

После запуска сервиса доступна:

- Swagger UI: http://localhost:9999/docs
- ReDoc: http://localhost:9999/redoc
- Главная страница: http://localhost:9999/
### 🛠️ Технологический стек
- FastAPI — веб-фреймворк
- SQLAlchemy — ORM для работы с базой данных
- SQLite — база данных
- Pydantic v2 — валидация данных
- Uvicorn — ASGI сервер
### 🔧 Примеры использования (curl)
Создание объявления
```
curl -X POST "http://localhost:9999/advertisement" \
-H "Content-Type: application/json" \
-d '{
  "title": "iPhone 15 Pro",
  "description": "Новый iPhone 15 Pro в отличном состоянии",
  "chat": "@telegram",
  "author": "Аня",
  "is_cash": true
}'
```
Поиск по описанию
```
curl "http://localhost:9999/advertisement?description=iphone&is_cash=true"
```
Обновление объявления
```
curl -X PATCH "http://localhost:9999/advertisement/1" \
-H "Content-Type: application/json" \
-d '{"description": "Более подробное описание"}'
```
Удаление объявления
```
curl -X DELETE "http://localhost:9999/advertisement/1"
```