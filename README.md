# API Autotests — Stellar Burgers

Проект содержит автоматизированные API-тесты для сервиса Stellar Burgers:  
- **[SUT]('https://stellarburgers.education-services.ru')**
- **[Документация к API]('https://code.s3.yandex.net/qa-automation-engineer/python-full/diploma/Api-Stellar_Burgers.pdf)**

Тесты написаны для проверки основных пользовательских и бизнес-сценариев сервиса.

---

## Структура проекта

```
diplom2/
├── helpers/
├── tests/
│   ├── test_create_user.py
│   ├── test_login_user.py
│   └── test_create_order.py
├── http_client.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```
---

## Запуск тестов
```
pip install -r requirements.txt
pytest
```

---

## Покрываемые сценарии

Пользователи:
- регистрация пользователя
- регистрация существующего пользователя
- регистрация без обязательных полей
- авторизация пользователя
- ошибки авторизации

Заказы:
- создание заказа с авторизацией
- создание заказа без ингредиентов
- создание заказа без авторизации

---

## Используемые технологии

- Python
- Pytest
- Requests
- Allure

---

## Примечания

- для каждого теста создаётся уникальный пользователь
- после выполнения тестов пользователь удаляется
- авторизация выполняется с использованием Bearer-токена