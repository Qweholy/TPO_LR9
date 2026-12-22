import requests
import pytest

# Базовый URL, чтобы не писать его в каждом тесте
BASE_URL = "https://reqres.in/api"

# --- ТЕСТ GET ---
def test_get_user():
    """Тест: Получение пользователя (аналог GET из Postman)"""
    # Отправляем запрос
    response = requests.get(f"{BASE_URL}/users/2")

    # 1. Проверка статус-кода
    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"

    # 2. Проверка структуры JSON и значений
    data = response.json()
    assert "data" in data, "В ответе нет ключа 'data'"
    assert data["data"]["id"] == 2, "ID пользователя не совпадает"
    assert data["data"]["first_name"] == "Janet", "Имя пользователя не 'Janet'"
    assert "@" in data["data"]["email"], "Email не содержит @"

# --- ТЕСТ POST ---
def test_create_user():
    """Тест: Создание пользователя (аналог POST из Postman)"""
    payload = {
        "name": "morpheus",
        "job": "leader"
    }

    # Отправляем POST запрос с JSON телом
    response = requests.post(f"{BASE_URL}/users", json=payload)

    # 1. Проверка статус-кода (201)
    assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}"

    # 2. Проверка данных ответа
    data = response.json()
    assert data["name"] == "morpheus", "Имя в ответе не совпадает"
    assert data["job"] == "leader", "Должность в ответе не совпадает"
    assert "id" in data, "Сервер не вернул ID созданного пользователя"
    assert "createdAt" in data, "Сервер не вернул время создания"

# --- ТЕСТ PUT ---
def test_update_user():
    """Тест: Обновление пользователя (аналог PUT из Postman)"""
    payload = {
        "name": "morpheus",
        "job": "zion resident"
    }

    # Отправляем PUT запрос
    response = requests.put(f"{BASE_URL}/users/2", json=payload)

    # 1. Проверка статус-кода
    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"

    # 2. Проверка, что job обновился
    data = response.json()
    assert data["job"] == "zion resident", "Должность не обновилась"
    assert "updatedAt" in data, "Сервер не вернул время обновления"
