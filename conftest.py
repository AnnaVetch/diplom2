import os

import pytest
from dotenv import load_dotenv

import http_client
from helpers import user_helpers, order_helpers
from helpers.user_helpers import AuthUser

load_dotenv()

@pytest.fixture
def api_client():
    # фикстура для создания HttpClient
    host = os.getenv("HOST")
    api_client = http_client.HttpClient(host)
    return api_client

@pytest.fixture
def user():
    # фикстура для создания модели пользователя

    # setup
    return user_helpers.User.random()

@pytest.fixture
def order():
    # фикстура для создания модели заказа

    # setup
    return order_helpers.Order.random()

@pytest.fixture
def not_authorized_user(api_client):
    # фикстура для создания пользователя в системе

    # создали и вышли
    user = user_helpers.User.random()
    response = api_client.auth_register(user.email, user.password, user.name)
    refresh_token = response.json()["refreshToken"]
    api_client.auth_logout(refresh_token)

    # setup
    yield user

    # вошли и удалили
    response = api_client.auth_login(user.email, user.password)
    access_token = response.json()["accessToken"]
    api_client.delete_user(access_token)

@pytest.fixture
def authorized_user(api_client):
    # фикстура для создания авторизованного пользователя в системе

    # создали
    user = user_helpers.User.random()
    response = api_client.auth_register(user.email, user.password, user.name)
    access_token = response.json()["accessToken"]
    auth_user = AuthUser(user, access_token)

    # setup
    yield auth_user

    # удалили
    api_client.delete_user(access_token)
