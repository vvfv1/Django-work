# Интернет-магазин компьютерной периферии

Курсовой проект по дисциплине «Серверная веб-разработка». Разработан на Django и Django REST Framework.

## Описание проекта

Проект представляет собой серверную часть интернет-магазина компьютерной периферии. Пользователи могут просматривать каталог товаров и создавать собственные заказы.

## Используемые технологии

- Python 3.13
- Django 6.1.4
- Django REST Framework 3.18.3
- django-filter
- django-simple-history
- django-import-export
- SQLite
- Pylint
- pylint-django

## Реализованные возможности

### Каталог товаров

- Просмотр списка товаров без авторизации.
- Просмотр отдельного товара по идентификатору.
- Получение информации о категории товара.
- Пагинация каталога.
- Фильтрация товаров по категории, цене, беспроводному подключению, наличию и лимиту заказа.
- Поиск товаров по названию.
- Получение списка беспроводных товаров.

### Заказы

- Создание заказа авторизованным пользователем.
- Просмотр собственных заказов.
- Удаление собственных заказов.
- Автоматическое определение владельца заказа через текущего пользователя.
- Запрет доступа к заказам других пользователей.
- Проверка количества заказываемых товаров.

### Административная панель

- Управление категориями, товарами и заказами.
- Поиск и фильтрация товаров.
- Отображение дополнительных вычисляемых данных.
- Просмотр истории изменений товаров и заказов.
- Экспорт товаров и заказов в Excel.

## API

| Метод | URL | Описание | Доступ |
|---|---|---|---|
| GET | `/api/products/` | Список товаров | Публичный |
| GET | `/api/products/{id}/` | Карточка товара | Публичный |
| GET | `/api/products/wireless/` | Список беспроводных товаров | Публичный |
| GET | `/api/orders/` | Список собственных заказов | Авторизация |
| POST | `/api/orders/` | Создание заказа | Авторизация |
| DELETE | `/api/orders/{id}/` | Удаление собственного заказа | Авторизация |
| POST | `/api/products/{id}/create-orders/` | Создание заказа выбранного товара | Авторизация |
| POST | `/api/manage/products/` | Добавление товара | Администратор |

## Установка и запуск

1. Клонировать репозиторий:

```bash
git clone https://github.com/vvfv1/Django-work.git
cd Django-work
```

2. Создать виртуальное окружение:

```bash
python -m venv .venv
```

3. Активировать окружение в Windows:

```powershell
.venv\Scripts\Activate.ps1
```

4. Установить зависимости:

```bash
python -m pip install django djangorestframework django-filter django-simple-history "django-import-export[excel]" pylint pylint-django
```

5. Применить миграции:

```bash
python manage.py migrate
```

6. Создать администратора:

```bash
python manage.py createsuperuser
```

7. Запустить сервер:

```bash
python manage.py runserver
```

Сервер будет доступен по адресу `http://127.0.0.1:8000/`.

Панель администратора: `http://127.0.0.1:8000/admin/`.

## Проверка качества кода

Для статического анализа используется Pylint с плагином pylint-django.

Установка инструментов:

```bash
python -m pip install pylint pylint-django
```

Запуск проверки всего приложения:

```bash
pylint shop
```

Настройки проверки находятся в файле `.pylintrc`. В нём подключён плагин `pylint_django`, настроены параметры анализа и установлен минимальный порог оценки **9.0/10**.

Проверяются файлы приложения `shop/`, в том числе:

- `shop/admin.py`
- `shop/apps.py`
- `shop/filters.py`
- `shop/models.py`
- `shop/resources.py`
- `shop/serializers.py`
- `shop/tests.py`
- `shop/urls.py`
- `shop/views.py`

Автоматически создаваемые миграции в `shop/migrations/` и служебный файл `manage.py` исключены из проверки. Остальной код приложения проверяется без массового отключения правил Pylint.

## Тестирование

Проверка конфигурации Django:

```bash
python manage.py check
```

Запуск тестов приложения:

```bash
python manage.py test shop
```

## Структура проекта

- `config/` — настройки проекта Django.
- `shop/` — приложение интернет-магазина.
- `shop/models.py` — модели базы данных.
- `shop/serializers.py` — сериализаторы API.
- `shop/views.py` — представления API.
- `shop/urls.py` — маршруты API.
- `shop/admin.py` — настройка административной панели.
- `shop/filters.py` — фильтрация товаров.
- `shop/resources.py` — настройка экспорта данных в Excel.
- `.pylintrc` — настройки статического анализа кода.

## Установка и запуск проекта

### Локальный запуск

1. Создать виртуальное окружение:

```powershell
python -m venv .venv
```

2. Активировать его:

```powershell
.venv\Scripts\Activate.ps1
```

3. Установить зависимости:

```powershell
pip install -r requirements.txt
```

4. Применить миграции:

```powershell
python manage.py migrate
```

5. При необходимости создать администратора:

```powershell
python manage.py createsuperuser
```

6. Запустить сервер:

```powershell
python manage.py runserver
```

Проект будет доступен по адресу http://127.0.0.1:8000/.

### Запуск в Docker

Для запуска Docker Desktop должен быть запущен.

1. Собрать Docker-образ:

```powershell
docker compose build
```

2. Применить миграции:

```powershell
docker compose run --rm web python manage.py migrate
```

3. При необходимости создать администратора:

```powershell
docker compose run --rm web python manage.py createsuperuser
```

4. Запустить контейнеры:

```powershell
docker compose up -d
```

5. Проверить состояние контейнеров:

```powershell
docker compose ps
```

Проект будет доступен по адресу http://127.0.0.1:8000/.

Для остановки контейнеров выполнить:

```powershell
docker compose down
```

### Особенности хранения данных

При локальном запуске SQLite использует файл `db.sqlite3` в корне проекта.

При запуске в Docker база данных хранится в отдельном именованном томе `sqlite_data`. Локальная база данных и база Docker не связаны между собой.

## Автор

GitHub: [vvfv1](https://github.com/vvfv1)