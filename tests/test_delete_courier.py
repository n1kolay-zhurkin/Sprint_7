import allure
from helpers.courier import create_courier, login_courier, delete_courier


class TestDeleteCourier:

    @allure.title("Успешное удаление курьера")
    def test_delete_courier_success(self):
        payload, _ = create_courier()

        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]

        delete_response = delete_courier(courier_id)

        assert delete_response.status_code == 200
        assert delete_response.json()["ok"] is True