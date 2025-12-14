import allure

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Успешное создание заказа с авторизацией и корректными ингредиентами")
    def test_create_order_when_auth_and_ingredients_success(self, api_client, authorized_user,order):
        # Arrange
        auth_user = authorized_user

        # Act
        response = api_client.create_order(auth_user.access_token,order)

        # Assert
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True

    @allure.title("Успешное создание заказа без авторизации (неверный токен)")
    def test_create_order_without_auth(self, api_client,order):
        # Arrange
        wrong_access_token = ""

        # Act
        response = api_client.create_order(wrong_access_token,order)

        # Assert
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["name"] is not None
        assert "order" in body
        assert "number" in body["order"]
        assert isinstance(body["order"]["number"], int)

    @allure.title("Без ингредиентов")
    def test_create_order_without_ingredients_error(self, api_client,authorized_user,order):
        # Arrange
        order.ingredients = []

        # Act
        response = api_client.create_order(authorized_user.access_token,order)

        # Assert
        assert response.status_code == 400
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "Ingredient ids must be provided"

    @allure.title("С неверным хешем игредиентов")
    def test_create_order_with_wrong_ingredient_hash_error(self, api_client,authorized_user,order):
        # Arrange
        order.ingredients = ["000000000000000000000000"] # wrong hash

        # Act
        response = api_client.create_order(authorized_user.access_token,order)

        # Assert
        assert response.status_code == 400
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "One or more ids provided are incorrect"