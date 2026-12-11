# Articles Mini-Service

Мини-сервис для отображения, создания и редактирования публикаций (статей).

## Требования выполнены

| Маршрут | Описание |
|---------|----------|
| `GET /articles` | Список всех статей |
| `GET/POST /articles/create` | Создание статьи |
| `GET/POST /articles/<id>/edit` | Редактирование статьи |

Дополнительно:
- Просмотр одной статьи: `/articles/<id>`
- Удаление статьи
- **REST API** (бонус)

## Технологии

- **Python 3** + **Flask**
- **SQLite** + Flask-SQLAlchemy
- Bootstrap 5 (CDN)

## Быстрый старт

```bash
# 1. Создать виртуальное окружение (рекомендуется)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Установить зависимости
pip install -r requirements.txt

# 3. Запустить
python app.py
```

Откройте в браузере: http://127.0.0.1:5000

База данных `articles.db` создаётся автоматически при первом запуске (с демо-данными).

## REST API (бонус)

Все эндпоинты возвращают JSON.

| Метод | URL | Описание |
|-------|-----|----------|
| `GET` | `/api/articles` | Список всех статей |
| `POST` | `/api/articles` | Создать статью |
| `GET` | `/api/articles/<id>` | Получить статью |
| `PUT`/`PATCH` | `/api/articles/<id>` | Обновить статью |
| `DELETE` | `/api/articles/<id>` | Удалить статью |

### Примеры

**Создать:**
```bash
curl -X POST http://127.0.0.1:5000/api/articles \
  -H "Content-Type: application/json" \
  -d '{"title": "Новая статья", "content": "Текст...", "author": "Иван"}'
```

**Обновить:**
```bash
curl -X PUT http://127.0.0.1:5000/api/articles/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Обновлённый заголовок"}'
```

**Удалить:**
```bash
curl -X DELETE http://127.0.0.1:5000/api/articles/1
```

## Структура проекта

```
articles_service/
├── app.py              # Основное приложение + API
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── articles.html   # /articles
│   ├── create.html     # /articles/create
│   ├── edit.html       # /articles/<id>/edit
│   └── view.html       # /articles/<id>
└── static/             # (пусто, можно добавить CSS/JS)
```

## Автор

Учебный проект — мини-сервис публикаций.
