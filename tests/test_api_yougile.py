import uuid
import allure
import pytest
import requests
from config import BASE_API_URL, YOUGILE_TOKEN

HEADERS = {
    "Authorization": f"Bearer {YOUGILE_TOKEN}",
    "Content-Type": "application/json",
}


@pytest.mark.api
@allure.feature("API: Управление проектами")
@allure.story("CRUD операции с проектами")
@allure.title("API-01: Создание нового проекта")
@allure.severity(allure.severity_level.CRITICAL)
def test_api_create_project() -> None:
    title = f"Diplom API Project {uuid.uuid4().hex[:6]}"
    with allure.step("Отправить POST-запрос на создание проекта"):
        response = requests.post(
            BASE_API_URL,
            json={"title": title},
            headers=HEADERS,
        )
    with allure.step("Проверить статус-код 201 и наличие id в ответе"):
        assert response.status_code == 201
        assert "id" in response.json()


@pytest.mark.api
@allure.feature("API: Управление проектами")
@allure.story("CRUD операции с проектами")
@allure.title("API-02: Получение проекта по ID")
@allure.severity(allure.severity_level.NORMAL)
def test_api_get_project_by_id() -> None:
    title = f"Project For Get {uuid.uuid4().hex[:6]}"
    with allure.step("Создать проект для проверки получения"):
        create_resp = requests.post(
            BASE_API_URL,
            json={"title": title},
            headers=HEADERS,
        )
        project_id: str = create_resp.json()["id"]

    with allure.step("Запросить проект по его ID"):
        response = requests.get(f"{BASE_API_URL}/{project_id}", headers=HEADERS)    # noqa: E501

    with allure.step("Проверить статус-код 200 и название проекта"):
        assert response.status_code == 200
        assert response.json()["id"] == project_id
        assert response.json()["title"] == title


@pytest.mark.api
@allure.feature("API: Управление проектами")
@allure.story("CRUD операции с проектами")
@allure.title("API-03: Изменение названия проекта")
@allure.severity(allure.severity_level.NORMAL)
def test_api_update_project() -> None:
    old_title = f"Old API Title {uuid.uuid4().hex[:6]}"
    new_title = f"New API Title {uuid.uuid4().hex[:6]}"
    with allure.step("Создать проект для последующего редактирования"):
        create_resp = requests.post(
            BASE_API_URL,
            json={"title": old_title},
            headers=HEADERS,
        )
        project_id: str = create_resp.json()["id"]

    with allure.step("Отправить PUT-запрос с новым названием"):
        response = requests.put(
            f"{BASE_API_URL}/{project_id}",
            json={"title": new_title},
            headers=HEADERS,
        )

    with allure.step("Проверить статус-код 200 и обновлённое название"):
        assert response.status_code == 200
        get_resp = requests.get(f"{BASE_API_URL}/{project_id}", headers=HEADERS)    # noqa: E501

        assert get_resp.json()["title"] == new_title


@pytest.mark.api
@allure.feature("API: Управление проектами")
@allure.story("Валидация и обработка ошибок API")
@allure.title("API-04: Негативный — создание проекта с пустым названием")
@allure.severity(allure.severity_level.NORMAL)
def test_api_create_empty_title() -> None:
    with allure.step("Отправить POST-запрос с пустым полем title"):
        response = requests.post(
            BASE_API_URL,
            json={"title": ""},
            headers=HEADERS,
        )
    with allure.step("Проверить статус-код 400 и сообщение об ошибке"):
        assert response.status_code == 400
        assert "error" in response.json()


@pytest.mark.api
@allure.feature("API: Управление проектами")
@allure.story("Авторизация и безопасность API")
@allure.title("API-05: Негативный — запрос проекта без токена")
@allure.severity(allure.severity_level.CRITICAL)
def test_api_get_without_token() -> None:
    with allure.step("Отправить GET-запрос без заголовка Authorization"):
        response = requests.get(BASE_API_URL)
    with allure.step("Проверить статус-код 401 Unauthorized"):
        assert response.status_code == 401
