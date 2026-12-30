from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import BASE_UI_URL


class LoginPage:
    def __init__(self, driver: WebDriver) -> None:
        """Создаёт объект страницы авторизации YouGile."""
        self.driver = driver
        self.url = BASE_UI_URL

    def open(self) -> None:
        """Открывает страницу входа в систему."""
        self.driver.get(self.url)
        wait = WebDriverWait(self.driver, 15)
        wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "form.login-form"))  # noqa: E501
        )

    def enter_email(self, email: str) -> None:
        """Вводит email в поле логина."""
        wait = WebDriverWait(self.driver, 15)
        email_input = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "form.login-form input[type='email'], form.login-form input[type='text']")  # noqa: E501
            )
        )
        email_input.clear()
        email_input.send_keys(email)

    def enter_password(self, password: str) -> None:
        """Вводит пароль в поле пароля."""
        wait = WebDriverWait(self.driver, 15)
        pass_input = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "form.login-form input[type='password']")
            )
        )
        pass_input.clear()
        pass_input.send_keys(password)

    def click_submit(self) -> None:
        """Нажимает кнопку входа в систему."""
        wait = WebDriverWait(self.driver, 15)
        btn = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "form.login-form div[role='button']")
            )
        )
        btn.click()

    def login(self, email: str, password: str) -> None:
        """Выполняет полный цикл авторизации по email и паролю."""
        self.enter_email(email)
        self.enter_password(password)
        self.click_submit()

    def is_error_displayed(self) -> bool:
        """Проверяет отображение сообщения об ошибке входа."""
        wait = WebDriverWait(self.driver, 10)
        error_el = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(text(), 'Неверный') or "
                    "contains(text(), 'ошибка') or "
                    "contains(text(), 'не найден') or "
                    "contains(text(), 'Invalid') or "
                    "contains(text(), 'пароль')]",
                )
            )
        )
        return error_el.is_displayed()

    def is_login_form_displayed(self) -> bool:
        """Проверяет, что форма авторизации остаётся на экране."""
        wait = WebDriverWait(self.driver, 10)
        form_el = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "form.login-form")
            )
        )
        return form_el.is_displayed()
