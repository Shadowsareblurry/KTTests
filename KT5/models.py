"""КТ5, задание 2: Pydantic-модели Petstore, валидация и автогенерация JSON-схем."""
import json
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field, RootModel


class User(BaseModel):
    id: int
    username: str
    firstName: str
    lastName: str
    email: str
    password: str
    phone: str
    userStatus: int


class Order(BaseModel):
    id: int
    petId: int
    quantity: int = Field(ge=1)
    shipDate: Optional[str] = None
    status: Literal["placed", "approved", "delivered"] = "placed"
    complete: bool = False


class ApiResponse(BaseModel):
    code: int
    type: Optional[str] = None
    message: Optional[str] = None


class Inventory(RootModel[dict[str, int]]):
    """Инвентарь: словарь «статус -> количество», ключи произвольные."""


def dump_schemas(directory: Path | str = "schemas") -> list[Path]:
    """Автогенерация JSON-схем из моделей в указанную папку."""
    directory = Path(directory)
    directory.mkdir(exist_ok=True)
    paths = []
    for name, model in (
        ("user", User),
        ("order", Order),
        ("api_response", ApiResponse),
        ("inventory", Inventory),
    ):
        schema = model.model_json_schema()
        path = directory / f"{name}_schema.json"
        path.write_text(
            json.dumps(schema, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        paths.append(path)
    return paths
