"""КТ4: четыре запроса к сущности User (petstore.swagger.io)."""
import time

from base_request_extended import api

USER_DATA_TEMPLATE = {
    "id": 101,
    "firstName": "Test",
    "lastName": "User",
    "email": "test@example.com",
    "password": "password123",
    "phone": "1234567890",
    "userStatus": 1,
}


def main():
    # Уникальное имя: Petstore общий для всех, фиксированное имя могло остаться
    username = f"test_user_qa_{int(time.time())}"
    user_data = dict(USER_DATA_TEMPLATE, username=username)

    # 1. POST /user — создание пользователя
    print("1. CREATE USER")
    created_user = api.post("user", user_data)
    assert created_user is not None
    # Ответ Petstore содержит code и message, а не сам объект
    assert created_user.get("code") == 200 or created_user.get("message") == str(
        user_data["id"]
    )
    print(f"OK: user '{username}' created")

    # 2. GET /user/{username} — получение пользователя
    print("2. GET USER")
    fetched_user = api.get("user", username)
    assert fetched_user is not None
    assert fetched_user["username"] == username
    print(
        f"OK: user fetched: {fetched_user.get('firstName')} "
        f"{fetched_user.get('lastName')}"
    )

    # 3. PUT /user/{username} — обновление пользователя
    print("3. UPDATE USER")
    updated_data = dict(
        user_data, firstName="Updated", email="updated@example.com"
    )
    api.put("user", username, updated_data)
    refetched_user = api.get("user", username)
    assert refetched_user is not None
    assert refetched_user["firstName"] == "Updated"
    assert refetched_user["email"] == "updated@example.com"
    print("OK: user updated")

    # 4. DELETE /user/{username} — удаление и проверка, что пользователь исчез
    print("4. DELETE USER")
    api.delete("user", username, expected_error=True)
    after_delete = api.get("user", username, expected_error=True)
    assert after_delete is None or (
        isinstance(after_delete, dict) and "message" in after_delete
    ), "User was not deleted"
    message = (
        after_delete.get("message")
        if isinstance(after_delete, dict)
        else "not found"
    )
    print(f"OK: user deleted (response: {message})")


if __name__ == "__main__":
    main()
