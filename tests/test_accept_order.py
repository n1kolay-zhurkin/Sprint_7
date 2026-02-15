import allure
from helpers.courier import create_courier, login_courier, delete_courier
from helpers.order import create_order, accept_order, get_order_by_track


class TestAcceptOrder:

    @allure.title("Успешное принятие заказа курьером")
    def test_accept_order_success(self):
        payload, _ = create_courier()

        login_response = login_courier(payload["login"], payload["password"])
        courier_id = login_response.json()["id"]

        order_response = create_order()
        track = order_response.json()["track"]

        order_info = get_order_by_track(track)
        order_id = order_info.json()["order"]["id"]

        accept_response = accept_order(order_id, courier_id)

        assert accept_response.status_code == 200
        assert accept_response.json()["ok"] is True

        delete_courier(courier_id)