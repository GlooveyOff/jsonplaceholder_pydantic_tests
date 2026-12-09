# jsonplaceholder: контрактные тесты API на pytest и Pydantic

Автотесты, которые проверяют не только код ответа, но и **форму данных**:
ответ `jsonplaceholder.typicode.com/users/{id}` разбирается в Pydantic-модель,
и тест падает, если изменились типы, границы значений или структура вложенных объектов.

<img src="https://img.shields.io/badge/Python-16243A?style=flat-square&logo=python&logoColor=FF9F1C" alt="Python" /> <img src="https://img.shields.io/badge/pytest-16243A?style=flat-square&logo=pytest&logoColor=FF9F1C" alt="pytest" /> <img src="https://img.shields.io/badge/Pydantic-16243A?style=flat-square&logo=pydantic&logoColor=FF9F1C" alt="Pydantic" />

## Что проверяется

- `test_user_schema_validation` — параметризованно по всем 10 пользователям:
  - статус `200`
  - тело ответа валидно по `UserSchema` (`model_validate`)
  - `id` в ответе совпадает с запрошенным
- вложенные модели `AddressSchema`, `GeoSchema`, `CompanySchema`
- валидаторы: e-mail по регулярному выражению, координаты в диапазоне `[-180, 180]`
- ограничения полей: `min_length` / `max_length`, `ge=1, le=10` для `id`

## Структура

```
conftest.py     фикстура base_url — база API
test_name.py    Pydantic-модели и параметризованный тест
```

## Запуск

```bash
pip install pytest requests pydantic
pytest -v
```

Тесты ходят в живой публичный API, поэтому нужен интернет.
