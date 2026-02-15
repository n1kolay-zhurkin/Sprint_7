import requests
import allure
from config import BASE_URL
from data.order_data import ORDER_DATA


@allure.step("Создание заказа")
def create_order(color=None):
    payload = ORDER_DATA.copy()
    payload["color"] = color

    return requests.post(
        f"{BASE_URL}/api/v1/orders",
        json=payload
    )


@allure.step("Получение списка заказов")
def get_orders(params=None):
    return requests.get(
        f"{BASE_URL}/api/v1/orders",
        params=params
    )


@allure.step("Получение заказа по треку")
def get_order_by_track(track):
    return requests.get(
        f"{BASE_URL}/api/v1/orders/track",
        params={"t": track}
    )


@allure.step("Принятие заказа курьером")
def accept_order(order_id, courier_id):
    return requests.put(
        f"{BASE_URL}/api/v1/orders/accept/{order_id}",
        params={"courierId": courier_id}
    )