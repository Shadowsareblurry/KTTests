"""КТ4: четыре запроса к сущности Store (petstore.swagger.io)."""
import time

from base_request_extended import api


def main():
    # Уникальный ID заказа на основе метки времени
    order_id = int(time.time())
    order_data = {
        "id": order_id,
        "petId": 1,
        "quantity": 2,
        "shipDate": "2026-12-02T00:00:00.000Z",
        "status": "placed",
        "complete": False,
    }

    # 1. POST /store/order — создание заказа
    print("1. PLACE ORDER")
    created_order = api.post("store/order", order_data)
    assert created_order is not None
    # Petstore иногда возвращает id=0 в ответе — берём из отправленных данных
    actual_id = created_order.get("id") or order_data["id"]
    assert created_order.get("status") == order_data["status"]
    print(f"OK: order placed with ID: {actual_id}")

    # 2. GET /store/order/{orderId} — получение заказа по ID
    print("2. GET ORDER BY ID")
    fetched_order = api.get("store/order", actual_id)
    assert fetched_order is not None
    assert fetched_order["petId"] == order_data["petId"]
    print(f"OK: order {actual_id} fetched")

    # 3. DELETE /store/order/{orderId} — удаление и проверка, что заказа нет
    print("3. DELETE ORDER")
    api.delete("store/order", actual_id, expected_error=True)
    after_delete = api.get("store/order", actual_id, expected_error=True)
    assert after_delete is None or (
        isinstance(after_delete, dict) and "message" in after_delete
    ), "Order was not deleted"
    print("OK: order deleted")

    # 4. GET /store/inventory — инвентарь (запрос без ID)
    print("4. GET INVENTORY")
    inventory = api.get("store/inventory")
    assert isinstance(inventory, dict)
    assert len(inventory) > 0
    print(f"OK: inventory fetched ({len(inventory)} statuses)")


if __name__ == "__main__":
    main()
