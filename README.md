# Дипломный проект: Автоматизация тестирования YouGile

Проект содержит набор автоматизированных UI- и API-тестов для проверки ключевого функционала веб-приложения и REST API сервиса **YouGile** (авторизация, управление проектами, навигация в рабочей области).

* **Тест-план и тестовая документация (Yonote):** https://nyork.yonote.ru/share/0d184981-6d12-45cd-b0d0-86c552a69b4d

## Структура проекта
* `pages/` — описание страниц веб-приложения по паттерну Page Object (`login_page.py`, `workspace_page.py`).
* `tests/` — UI- и API-тесты (`test_ui_yougile.py`, `test_api_yougile.py`).
* `conftest.py` — общие фикстуры `pytest` (инициализация и закрытие WebDriver).
* `config.py` — загрузка переменных окружения и базовых URL.
* `pytest.ini` — конфигурация маркеров (`ui`, `api`).
* `.env.example` — шаблон файла переменных окружения.

## Подготовка и настройка окружения

1. Клонируйте репозиторий и установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Создайте в корне проекта файл `.env` по шаблону `.env.example` и заполните свои данные:
   * `YOUGILE_LOGIN` — логин (email) от аккаунта
   * `YOUGILE_PASSWORD` — пароль от аккаунта
   * `BASE_UI_URL` — адрес страницы входа в YouGile
   * `BASE_API_URL` — базовый URL методов API проектов
   * `YOUGILE_TOKEN` —Токен для авторизации в REST API


## Запуск автотестов

* Запуск всех тестов с формированием результатов для Allure:
  ```bash
  pytest --alluredir=allure-results
  ```
* Запуск только UI-тестов:
  ```bash
  pytest -m "ui"
  ```
* Запуск только API-тестов:
  ```bash
  pytest -m "api"
  ```
* Просмотр отчёта Allure:
  ```bash
  allure serve allure-results
  ```
