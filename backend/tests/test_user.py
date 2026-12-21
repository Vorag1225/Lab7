from fastapi.testclient import TestClient

from user_backend.__main__ import app
from user_backend.db.initdb import initdb

initdb()
client = TestClient(app)

URL = "/api/v1/users/"
USER = {"name": "Ivan Ivanov", "age": 20, "male": True}


def create_user():
    response = client.post(URL, json=USER)
    assert response.status_code == 201 #Вот тут ошибка была, но я её исправил!
    return response.json()


def test_get_existed_user():
    """Получение существующего пользователя"""
    user_id = create_user()
    response = client.get(f"{URL}{user_id}")
    assert response.status_code == 200
    assert response.json() == {"id": user_id, **USER}


def test_get_unexisted_user():
    """Получение несуществующего пользователя"""
    response = client.get(f"{URL}0")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_user():
    """Создание пользователя"""
    user_id = create_user()
    response = client.get(URL)
    assert response.status_code == 200
    assert {"id": user_id, **USER} in response.json()


def test_update_user_name():
    """Изменение имени пользователя"""
    user_id = create_user()
    response = client.put(f"{URL}{user_id}", json={"name": "test"})
    assert response.status_code == 204
    assert client.get(f"{URL}{user_id}").json()["name"] == "test"


def test_delete_user():
    """Удаление пользователя"""
    user_id = create_user()
    response = client.delete(URL, params={"user_id": user_id})
    assert response.status_code == 204
    assert client.get(f"{URL}{user_id}").status_code == 404
