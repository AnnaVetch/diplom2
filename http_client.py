import allure
import requests

class HttpClient:
    def __init__(self, host):
        self.host = host

    def _headers(self, token=None):
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = token
        return headers

    def auth_register(self, email, password, name):
        url_auth_register = f'{self.host}/api/auth/register'
        with allure.step('Метод регистрация пользователя'):
            data = {
                'email': email,
                'password': password,
                'name': name
            }
            response = requests.post(url_auth_register, json=data, headers=self._headers())
            return response

    def auth_login(self, email,password):
        url_auth_login = f'{self.host}/api/auth/login'
        with allure.step('Метод авторизации пользователя'):
            data = {
                'email': email,
                'password': password,
            }
            response = requests.post(url_auth_login, json=data, headers=self._headers())
            return response

    def auth_logout(self, refresh_token):
        url_auth_logout = f'{self.host}/api/auth/logout'
        with allure.step('Метод выхода пользователя из системы'):
            data = {
                'token': refresh_token
            }
            response = requests.post(url_auth_logout, json=data, headers=self._headers())
            return response

    def delete_user(self, access_token):
        url_delete_auth_user = f'{self.host}/api/auth/user'
        with allure.step("Метод удаления пользователя"):
            response = requests.delete(
                url_delete_auth_user,
                headers=self._headers(access_token)
            )
            return response

    def create_order(self, access_token, order):
        url_orders = f'{self.host}/api/orders'
        with allure.step("#Метод создания заказа"):
            response = requests.post(
                url_orders,
                json=order.to_json(),
                headers=self._headers(access_token)
            )
            return response

    def get_list_orders(self):
        url_orders_all = f'{self.host}/api/orders/all'
        with allure.step('Получение списка заказов'):
            response = requests.get(url_orders_all, headers=self._headers())
        return response
