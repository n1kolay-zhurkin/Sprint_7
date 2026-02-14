import requests

BASE_URL = "https://qa-scooter.praktikum-services.ru"


def create_order(color=None):
    payload = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha",
        "metroStation": 4,
        "phone": "+79999999999",
        "rentTime": 5,
        "deliveryDate": "2026-06-06",
        "comment": "Test order",
        "color": color
    }

    return requests.post(
        f"{BASE_URL}/api/v1/orders",
        json=payload
    )


def get_orders(params=None):
    return requests.get(
        f"{BASE_URL}/api/v1/orders",
        params=params
    )


def get_order_by_track(track):
    return requests.get(
        f"{BASE_URL}/api/v1/orders/track",
        params={"t": track}
    )


def accept_order(order_id, courier_id):
    return requests.put(
        f"{BASE_URL}/api/v1/orders/accept/{order_id}",
        params={"courierId": courier_id}
    )


def finish_order(order_id):
    return requests.put(
        f"{BASE_URL}/api/v1/orders/finish/{order_id}"
    )


def cancel_order(track):
    return requests.put(
        f"{BASE_URL}/api/v1/orders/cancel",
        params={"track": track}
    )