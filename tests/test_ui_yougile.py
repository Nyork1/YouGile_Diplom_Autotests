import allure
import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from config import YOUGILE_LOGIN, YOUGILE_PASSWORD
from pages.login_page import LoginPage
from pages.workspace_page import WorkspacePage


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.mark.ui
@allure.feature("UI: Авторизация")
@allure.story("Негативные сценарии входа")
@allure.title("UI-01: Негативный — вход с неверным паролем")
@allure.severity(allure.severity_level.CRITICAL)
def test_ui_login_invalid_password(driver: WebDriver) -> None:
    login_page = LoginPage(driver)
    with allure.step("Открыть страницу авторизации"):
        login_page.open()
    with allure.step("Ввести корректный email и неверный пароль"):
        login_page.login(YOUGILE_LOGIN, "WrongPassword999!")
    with allure.step("Проверить появление сообщения об ошибке"):
        assert login_page.is_error_displayed()


@pytest.mark.ui
@allure.feature("UI: Авторизация")
@allure.story("Негативные сценарии входа")
@allure.title("UI-02: Негативный — попытка входа с пустыми полями")
@allure.severity(allure.severity_level.NORMAL)
def test_ui_login_empty_fields(driver: WebDriver) -> None:
    login_page = LoginPage(driver)
    with allure.step("Открыть страницу авторизации"):
        login_page.open()
    with allure.step("Нажать кнопку входа без заполнения полей"):
        login_page.click_submit()
    with allure.step("Проверить, что форма входа осталась на экране"):
        assert login_page.is_login_form_displayed()


@pytest.mark.ui
@allure.feature("UI: Авторизация")
@allure.story("Успешная авторизация пользователя")
@allure.title("UI-03: Позитивный — успешный вход в систему")
@allure.severity(allure.severity_level.BLOCKER)
def test_ui_login_success(driver: WebDriver) -> None:
    login_page = LoginPage(driver)
    workspace_page = WorkspacePage(driver)
    with allure.step("Открыть страницу авторизации и войти в аккаунт"):
        login_page.open()
        login_page.login(YOUGILE_LOGIN, YOUGILE_PASSWORD)
    with allure.step("Проверить загрузку рабочей области компании"):
        assert workspace_page.is_workspace_loaded()


@pytest.mark.ui
@allure.feature("UI: Управление проектами")
@allure.story("Отображение проектов в рабочей области")
@allure.title("UI-04: Позитивный — отображение созданного проекта")
@allure.severity(allure.severity_level.CRITICAL)
def test_ui_add_project_button_visible(driver: WebDriver) -> None:
    login_page = LoginPage(driver)
    workspace_page = WorkspacePage(driver)
    with allure.step("Авторизоваться в системе"):
        login_page.open()
        login_page.login(YOUGILE_LOGIN, YOUGILE_PASSWORD)
        assert workspace_page.is_workspace_loaded()
    with allure.step("Проверить наличие созданного проекта в рабочей области"):
        assert workspace_page.is_project_visible("Дипломный проект")


@pytest.mark.ui
@allure.feature("UI: Навигация и профиль")
@allure.story("Загрузка рабочей области компании")
@allure.title("UI-05: Позитивный — отображение раздела проектов в меню")
@allure.severity(allure.severity_level.NORMAL)
def test_ui_projects_section_visible(driver: WebDriver) -> None:
    login_page = LoginPage(driver)
    workspace_page = WorkspacePage(driver)
    with allure.step("Авторизоваться в системе"):
        login_page.open()
        login_page.login(YOUGILE_LOGIN, YOUGILE_PASSWORD)
    with allure.step("Проверить отображение заголовка раздела проектов"):
        assert workspace_page.is_workspace_loaded()
