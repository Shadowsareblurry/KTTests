"""КТ5: проверка валидации Pydantic и автогенерации JSON-схем."""
import pytest
from pydantic import ValidationError

from models import ApiResponse, Inventory, Order, User, dump_schemas


def test_order_invalid_status_rejected():
    # «shipped» не входит в Literal["placed", "approved", "delivered"]
    with pytest.raises(ValidationError):
        Order.model_validate(
            {"id": 1, "petId": 1, "quantity": 1, "status": "shipped"}
        )


def test_order_zero_quantity_rejected():
    # quantity=0 нарушает ограничение ge=1
    with pytest.raises(ValidationError):
        Order.model_validate(
            {"id": 1, "petId": 1, "quantity": 0, "status": "placed"}
        )


def test_user_int_username_rejected():
    # число вместо строки username не проходит в Pydantic v2
    data = {
        "id": 1,
        "username": 123,
        "firstName": "A",
        "lastName": "B",
        "email": "a@b.c",
        "password": "p",
        "phone": "1",
        "userStatus": 1,
    }
    with pytest.raises(ValidationError):
        User.model_validate(data)


def test_inventory_non_dict_rejected():
    # инвентарь — обязательно словарь «статус -> количество»
    with pytest.raises(ValidationError):
        Inventory.model_validate([1, 2, 3])


def test_api_response_and_schema_generation(tmp_path):
    # валидный ApiResponse разбирается, поля совпадают
    response = ApiResponse.model_validate(
        {"code": 200, "type": "unknown", "message": "101"}
    )
    assert response.code == 200
    assert response.message == "101"

    # автогенерация создаёт 4 непустых JSON-схемы
    paths = dump_schemas(tmp_path)
    assert len(paths) == 4
    for path in paths:
        assert path.exists()
        assert path.stat().st_size > 0
