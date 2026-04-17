# Placeholder ETL Pipeline

Тестовый проект по созданию ETL-процесса для получения данных из API и сохранения их в реляционную базу данных SQLite

## Функционал

- **Extract**: Сбор данных (users, posts, comments) из API [jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com/)
- **Transform**: Очистка данных и нормализация вложенных JSON-структур (адреса и компании) с помощью Pandas
- **Load**: Создание схемы БД и загрузка данных в SQLite с сохранением связей

## Как запустить

1. Установите зависимости: `pip install -r requirements.txt`
2. Запустите основной скрипт: `python main.py`
3. Для проверки связей в БД: `python test_db.py`

## Структура проекта

- `main.py` **–** основная логика ETL
- `schemas.py` **–** SQL-схемы таблиц
- `data/` **–** папка с CSV-файлами и базой данных (создаётся автоматически)
