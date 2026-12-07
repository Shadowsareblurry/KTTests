# КТ5: Allure + Pydantic для тестов Petstore

Тестируемый API: https://petstore.swagger.io/v2
Проект развивает работу КТ4 (базовый класс + 4 запроса User и Store).

## Структура

- `petstore_client.py` — клиент Petstore: GET/POST/PUT/DELETE;
  каждый запрос — шаг Allure, запрос и ответ прикрепляются к отчёту.
- `models.py` — Pydantic-модели `User`, `Order`, `ApiResponse`, `Inventory`
  и функция `dump_schemas()` для автогенерации JSON-схем в папку `schemas/`.
- `tests/test_user.py` — 4 запроса User: POST, GET, PUT, DELETE (+404).
- `tests/test_store.py` — 4 запроса Store: POST, GET, DELETE (+404), GET /store/inventory.
- `tests/test_pydantic.py` — 5 проверок валидации и автогенерации схем.
- `tests/conftest.py` — пути импортов.
- `requirements.txt` — зависимости.

## Запуск

```
py -3 -m pip install -r requirements.txt
py -3 -m pytest -v
```

Ожидание: 13 passed (4 user + 4 store + 5 pydantic).

Отчёт Allure:

```
py -3 -m pytest --alluredir=allure-results
allure serve allure-results
```

`allure serve` — отдельная Java-утилита (не pip-пакет); если её нет,
результаты всё равно пишутся в `allure-results/`, а просмотреть отчёт
можно в PyCharm с плагином Allure или через `npx allure-commandline serve allure-results`.

## Примечания

- Petstore — общий песочный стенд: при сетевых сбоях (5xx, таймаут)
  просто перезапустите прогон.
- Имена пользователей и ID заказов генерируются с меткой времени,
  чтобы не конфликтовать с чужими данными.
- Схемы из `dump_schemas()` — это автогенерация из Pydantic-моделей:
  при изменении модели схема обновляется автоматически (требование задания).
