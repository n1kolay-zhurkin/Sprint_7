import allure
from helpers.courier import create_courier, login_courier, delete_courier
from data.messages import LOGIN_ERROR_MESSAGE, LOGIN_REQUIRED_FIELDS_MESSAGE


class TestLoginCourier:

    @allure.title("Успешный логин курьера")
    def test_login_success(self):
        payload, _ = create_courier()

        login_response = login_courier(payload["login"], payload["password"])

        assert login_response.status_code == 200
        assert "id" in login_response.json()

        courier_id = login_response.json()["id"]
        delete_courier(courier_id)

    @allure.title("Ошибка при неверном пароле")
    def test_login_wrong_password(self):
        payload, _ = create_courier()

        login_response = login_courier(payload["login"], "wrongpassword")

        assert login_response.status_code == 404
        assert login_response.json()["message"] == LOGIN_ERROR_MESSAGE

        login_ok = login_courier(payload["login"], payload["password"])
        courier_id = login_ok.json()["id"]
        delete_courier(courier_id)

    @allure.title("Ошибка при отсутствии логина")
    def test_login_without_login(self):
        response = login_courier("", "1234")

        assert response.status_code == 400
        assert response.json()["message"] == LOGIN_REQUIRED_FIELDS_MESSAGE