import allure
from helpers.order import create_order, get_order_by_track


class TestGetOrderByTrack:

    @allure.title("Получение заказа по треку")
    def test_get_order_by_track_success(self):
        response = create_order()
        track = response.json()["track"]

        order_response = get_order_by_track(track)

        assert order_response.status_code == 200
        assert "order" in order_response.json()