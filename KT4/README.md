# КТ4: API-тестирование Petstore

Тестируемый API: https://petstore.swagger.io/v2
Базовый класс по образцу репозитория с примерами:
https://github.com/sadboy2001/api_testing (файл base_request)

## Структура проекта

- `base_request_extended.py` — базовый класс `ExtendedBaseRequest`:
  методы GET/POST/PUT/DELETE, логирование метода/URL/статуса,
  параметр `expected_error` для ожидаемых ошибок.
- `test_user_entity.py` — 4 запроса к сущности User:
  POST (создание) → GET (получение) → PUT (обновление) → DELETE (удаление, + проверка 404).
- `test_store_entity.py` — 4 запроса к сущности Store:
  POST заказа → GET по ID → DELETE (+ проверка 404) → GET /store/inventory.
- `run_all.py` — запуск обоих сценариев одной командой.
- `requirements.txt` — зависимости (requests).

## Запуск

```
pip install -r requirements.txt
python run_all.py
```

Ожидаемый итог: оба сценария завершаются строкой
«все 4 запроса выполнены успешно» и «ИТОГ: OK».

## Примечания

- Petstore — общий песочный стенд: имена пользователей и ID заказов
  генерируются с меткой времени, чтобы не конфликтовать с чужими данными.
- Стенд нестабилен: при сетевых ошибках (5xx, таймаут) просто перезапустите.
- Для сравнения с примером из задания можно склонировать репозиторий:
  `git clone https://github.com/sadboy2001/api_testing.git`
