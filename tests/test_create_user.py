import allure
import pytest

from helpers.user_helpers import *


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_user_success(self, api_client, user):
        # Arrange

        # Act
        response = api_client.auth_register(user.email, user.password, user.name)
        # Assert
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "user" in body
        assert body["user"]["email"] == user.email
        assert body["user"]["name"] == user.name
        assert "accessToken" in body
        assert body["accessToken"].startswith("Bearer ")
        assert "refreshToken" in body
        assert isinstance(body["refreshToken"], str)
        assert body["refreshToken"] != ""

        # Очистка
        login_response = api_client.auth_login(user.email, user.password)
        access_token = login_response.json()["accessToken"]
        api_client.delete_user(access_token)



    @allure.title("Ошибка при попытке создать пользователя, который уже зарегистрирован")
    def test_create_identical_user_error(self,api_client, user):
        # Arrange
        response1 = api_client.auth_register(user.email, user.password, user.name)

        # Act
        response2 = api_client.auth_register(user.email, user.password, user.name)

        # Assert
        assert response1.status_code == 200
        assert response2.status_code == 403
        body = response2.json()
        assert body["success"] is False
        assert body["message"] == "User already exists"

    @pytest.mark.parametrize("email, password, name", [
        ("", create_random_password(), create_random_name()),
        (create_random_email(), "", create_random_name()),
        (create_random_email(), create_random_password(), ""),
    ])
    @allure.title("Ошибка при попытке создать пользователя, если одного из обязательных полей не передано")
    def test_create_user_missing_field_error(self, api_client, email, password, name):
        # Arrange

        # Act
        response = api_client.auth_register(email, password, name)

        # Assert
        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "Email, password and name are required fields"