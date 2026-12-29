from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WorkspacePage:
    def __init__(self, driver: WebDriver) -> None:
        """Создаёт объект рабочей области проектов и досок YouGile."""
        self.driver = driver

    def is_workspace_loaded(self) -> bool:
        """Проверяет загрузку рабочей области после авторизации."""
        wait = WebDriverWait(self.driver, 20)
        header = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//*[contains(text(), 'Проекты') or "
                    "contains(text(), 'Добавить проект') or "
                    "contains(text(), 'Моя компания')]",
                )
            )
        )
        return header.is_displayed()

    def create_project(self, project_name: str) -> None:
        """Создаёт новый проект с задачами в рабочей области."""
        wait = WebDriverWait(self.driver, 15)
        add_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(), 'Добавить проект')]")
            )
        )
        add_btn.click()

        task_proj_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(), 'Проект с задачами')]")
            )
        )
        task_proj_btn.click()

        name_input = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[placeholder='Введите название проекта...']")  # noqa: E501
            )
        )
        name_input.send_keys(project_name)

        submit_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Добавить проект с задачами')]")  # noqa: E501
            )
        )
        submit_btn.click()

    def is_project_visible(self, project_name: str) -> bool:
        """Проверяет наличие проекта с указанным именем на экране."""
        wait = WebDriverWait(self.driver, 15)
        project_el = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{project_name}')]")
            )
        )
        return project_el.is_displayed()
