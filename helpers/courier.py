import requests
import random
import string
import allure
from config import BASE_URL


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


@allure.step("Создание курьера")
def create_courier():
    payload = {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }

    response = requests.post(
        f"{BASE_URL}/api/v1/courier",
        json=payload
    )

    return payload, response


@allure.step("Логин курьера")
def login_courier(login, password):
    return requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": login,
            "password": password
        }
    )


@allure.step("Удаление курьера")
def delete_courier(courier_id):
    return requests.delete(
        f"{BASE_URL}/api/v1/courier/{courier_id}"
    )