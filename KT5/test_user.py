"""КТ5: User — четыре запроса (POST, GET, PUT, DELETE с проверкой 404)."""
import time

import allure
import pytest

from models import ApiResponse, User
from petstore_client import PetstoreClient

USER_TEMPLATE = {
    "id": 101,
    "firstName": "Test",
    "lastName": "User",
    "email": "test@example.com",
    "password": "password123",
    "phone": "1234567890",
    "userStatus": 1,
}


@pytest.fixture(scope="module")
def client():
    return PetstoreClient()


def new_username() -> str:
    # Petstore общий для всех: уникальное имя из метки времени
    return f"test_user_qa_{int(time.time() * 1000)}"


def create_user(client: PetstoreClient, username: str) -> dict:
    """Создаёт пользователя и валидирует ответ моделью ApiResponse."""
    user_data = dict(USER_TEMPLATE, username=username)
    response = client.post("user", user_data)
    assert response.status_code == 200
    ApiResponse.model_validate(response.json())
    return user_data


@allure.parent_suite("Petstore API")
@allure.suite("User")
class TestUser:
    @allure.title("POST /user: создание пользователя")
    def test_create_user(self, client):
        username = new_username()
        with allure.step("Создаём пользователя"):
            user_data = create_user(client, username)
        assert user_data["username"] == username

    @allure.title("GET /user/{username}: получение пользователя")
    def test_get_user(self, client):
        username = new_username()
        user_data = create_user(client, username)
        with allure.step("Получаем пользователя"):
            response = client.get(f"user/{username}")
        assert response.status_code == 200
        with allure.step("Валидируем ответ моделью User"):
            user = User.model_validate(response.json())
            assert user.username == username
            assert user.email == user_data["email"]

    @allure.title("PUT /user/{username}: обновление пользователя")
    def test_update_user(self, client):
        username = new_username()
        create_user(client, username)
        updated = dict(
            USER_TEMPLATE,
            username=username,
            firstName="Updated",
            email="updated@example.com",
        )
        with allure.step("Обновляем пользователя"):
            assert client.put(f"user/{username}", updated).status_code == 200
        with allure.step("Проверяем, что изменения применились"):
            user = User.model_validate(client.get(f"user/{username}").json())
            assert user.firstName == "Updated"
            assert user.email == "updated@example.com"

    @allure.title("DELETE /user/{username}: удаление пользователя")
    def test_delete_user(self, client):
        username = new_username()
        create_user(client, username)
        with allure.step("Удаляем пользователя"):
            assert client.delete(f"user/{username}").status_code == 200
        with allure.step("Контрольный GET: ожидаем 404"):
            response = client.get(f"user/{username}", expected_error=True)
            assert response.status_code == 404
