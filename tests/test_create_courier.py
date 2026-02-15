import pytest
import allure
import requests
from helpers.courier import create_courier, login_courier, delete_courier
from config import BASE_URL
from data.messages import (
    COURIER_DUPLICATE_MESSAGE,
    COURIER_CREATE_ERROR_MESSAGE
)


class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        payload, response = create_courier()

        assert response.status_code == 201
        assert response.json()["ok"] is True

        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)

    @allure.title("Нельзя создать курьера с существующим логином")
    def test_create_courier_duplicate(self):
        payload, response = create_courier()
        assert response.status_code == 201

        response_duplicate = requests.post(
            f"{BASE_URL}/api/v1/courier",
            json=payload
        )

        assert response_duplicate.status_code == 409
        assert response_duplicate.json()["message"] == COURIER_DUPLICATE_MESSAGE

        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)

    @allure.title("Нельзя создать курьера без обязательных полей")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_without_required_field(self, field):
        payload, response = create_courier()

        data = payload.copy()
        data.pop(field)

        response_missing = requests.post(
            f"{BASE_URL}/api/v1/courier",
            json=data
        )

        assert response_missing.status_code == 400
        assert response_missing.json()["message"] == COURIER_CREATE_ERROR_MESSAGE

        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]
        delete_courier(courier_id)