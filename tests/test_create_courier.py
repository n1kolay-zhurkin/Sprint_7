import pytest
from helpers.courier import create_courier, login_courier, delete_courier


class TestCreateCourier:

    def test_create_courier_success(self):
        payload, response = create_courier()

        assert response.status_code == 201
        assert response.json()["ok"] is True

        # получаем id через логин
        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]

        delete_courier(courier_id)

    def test_create_courier_duplicate(self):
        payload, response = create_courier()
        assert response.status_code == 201

        import requests
        response_duplicate = requests.post(
            "https://qa-scooter.praktikum-services.ru/api/v1/courier",
            json=payload
        )

        assert response_duplicate.status_code == 409
        assert response_duplicate.json()["message"] == \
               "Этот логин уже используется. Попробуйте другой."

        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]

        delete_courier(courier_id)

    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_without_required_field(self, field):
        payload, response = create_courier()

        data = payload.copy()
        data.pop(field)

        import requests
        response_missing = requests.post(
            "https://qa-scooter.praktikum-services.ru/api/v1/courier",
            json=data
        )

        assert response_missing.status_code == 400
        assert response_missing.json()["message"] == \
               "Недостаточно данных для создания учетной записи"

        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]

        delete_courier(courier_id)