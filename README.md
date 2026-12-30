# Дипломный проект: Автоматизация тестирования YouGile

Ссылка на страницу проекта и тестовую документацию в Yonote: https://nyork.yonote.ru/share/0d184981-6d12-45cd-b0d0-86c552a69b4d

## Запуск автотестов

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Запустите все тесты с формированием данных для Allure:
   ```bash
   pytest --alluredir=allure-results
   ```

3. Запуск только UI-тестов:
   ```bash
   pytest -m "ui"
   ```

4. Запуск только API-тестов:
   ```bash
   pytest -m "api"
   ```

5. Откройте отчёт Allure в браузере:
   ```bash
   allure serve allure-results
   ```
