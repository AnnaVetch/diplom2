from dataclasses import dataclass

from helpers.faker_helpers import fake_en, fake_ru


class User:
    def __init__(self, email: str, password: str, name: str):
        self.email = email.lower()
        self.password = password
        self.name = name.lower()

    @classmethod
    def random(cls) -> "User":
        return cls(
            email=create_random_email(),
            password=create_random_password(),
            name=create_random_name(),
        )

    def to_json(self):
        return {
            "email": self.email,
            "password": self.password,
            "name": self.name,
        }

@dataclass
class AuthUser:
    user: User
    access_token: str

def create_random_email():
    login = fake_en.text(max_nb_chars=7) + str(fake_en.random_int(0, 999)) + "@yandex.ru"
    return login


def create_random_password():
    password = fake_en.password(length=10, special_chars=True, digits=True, upper_case=True, lower_case=True)
    return password


def create_random_name():
    first_name = fake_ru.first_name()
    return first_name
