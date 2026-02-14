import requests
import random
import string

BASE_URL = "https://qa-scooter.praktikum-services.ru"


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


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


def login_courier(login, password):
    return requests.post(
        f"{BASE_URL}/api/v1/courier/login",
        json={
            "login": login,
            "password": password
        }
    )


def delete_courier(courier_id):
    return requests.delete(
        f"{BASE_URL}/api/v1/courier/{courier_id}"
    )


def get_orders_count(courier_id):
    return requests.get(
        f"{BASE_URL}/api/v1/courier/{courier_id}/ordersCount"
    )