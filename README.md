# Дипломный проект: Автоматизация тестирования YouGile

## Запуск автотестов

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Запустите все тесты с формированием данных для Allure:
   ```bash
   pytest --alluredir=allure-results
   ```

3. Откройте отчёт Allure в браузере:
   ```bash
   allure serve allure-results
   ```
