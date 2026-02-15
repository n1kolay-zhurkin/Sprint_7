import pytest
import allure
from helpers.order import create_order


class TestCreateOrder:

    @allure.title("Создание заказа с разными параметрами цвета")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        None
    ])
    def test_create_order(self, color):
        response = create_order(color)

        assert response.status_code == 201
        assert "track" in response.json()