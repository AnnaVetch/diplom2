import allure
import pytest

@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_user_success(self, api_client, not_authorized_user):
        # Arrange

        # Act
        response = api_client.auth_login(not_authorized_user.email, not_authorized_user.password)

        # Assert
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "user" in body
        assert body["user"]["email"] == not_authorized_user.email
        assert body["user"]["name"] == not_authorized_user.name
        assert "accessToken" in body
        assert body["accessToken"].startswith("Bearer ")
        assert "refreshToken" in body
        assert isinstance(body["refreshToken"], str)
        assert body["refreshToken"] != ""

    @pytest.mark.parametrize(
        "field, invalid_value",
        [
            ("email", ""),
            ("password", ""),
        ],
    )
    @allure.title("Ошибка при входе пользователя, если отсутствует одно из обязательных полей")
    def test_login_user_missing_field_error(self,api_client,not_authorized_user,field,invalid_value):
        # Arrange
        valid_email = not_authorized_user.email
        valid_password = not_authorized_user.password

        if field == "email":
            email = invalid_value
            password = valid_password
        else:
            email = valid_email
            password = invalid_value

        # Act
        response = api_client.auth_login(email, password)

        # Assert
        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "email or password are incorrect"
