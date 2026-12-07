"""КТ5: Store — четыре запроса (POST, GET, DELETE с 404, инвентарь)."""
import time

import allure
import pytest

from models import Inventory, Order
from petstore_client import PetstoreClient


@pytest.fixture(scope="module")
def client():
    return PetstoreClient()


def make_order() -> dict:
    order_id = int(time.time() * 1000)
    return {
        "id": order_id,
        "petId": 1,
        "quantity": 2,
        "shipDate": "2026-12-02T00:00:00.000Z",
        "status": "placed",
        "complete": False,
    }


@allure.parent_suite("Petstore API")
@allure.suite("Store")
class TestStore:
    @allure.title("POST /store/order: создание заказа")
    def test_create_order(self, client):
        order_data = make_order()
        with allure.step("Создаём заказ"):
            response = client.post("store/order", order_data)
            assert response.status_code == 200
            created = Order.model_validate(response.json())
        with allure.step("Проверяем данные заказа"):
            assert created.petId == order_data["petId"]
            assert created.quantity == order_data["quantity"]
            assert created.status == order_data["status"]

    @allure.title("GET /store/order/{id}: получение заказа")
    def test_get_order(self, client):
        order_data = make_order()
        order_id = order_data["id"]
        client.post("store/order", order_data)
        with allure.step("Получаем заказ по ID"):
            response = client.get(f"store/order/{order_id}")
        assert response.status_code == 200
        order = Order.model_validate(response.json())
        assert order.petId == order_data["petId"]

    @allure.title("DELETE /store/order/{id}: удаление заказа")
    def test_delete_order(self, client):
        order_data = make_order()
        order_id = order_data["id"]
        client.post("store/order", order_data)
        with allure.step("Удаляем заказ"):
            assert client.delete(f"store/order/{order_id}").status_code == 200
        with allure.step("Контрольный GET: ожидаем 404"):
            response = client.get(f"store/order/{order_id}", expected_error=True)
            assert response.status_code == 404

    @allure.title("GET /store/inventory: инвентарь")
    def test_inventory(self, client):
        with allure.step("Получаем инвентарь"):
            response = client.get("store/inventory")
        assert response.status_code == 200
        inventory = Inventory.model_validate(response.json())
        with allure.step("Проверяем, что статусы вернулись"):
            assert len(inventory.root) > 0
