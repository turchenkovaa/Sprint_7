import pytest
import requests
import allure
from helpers.endpoints import Endpoints
from helpers import generate_random_string, COURIER_TEST_DATA


class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        # Подготавливаем уникальные данные для нового курьера
        with allure.step("Генерируем тестовые данные курьера"):
            login = "test_user_" + self.generate_random_string(8)
            password = "password123"
            first_name = "Test User"
        
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(Endpoints.CREATE_COURIER, json=payload)

        with allure.step("Проверяем, что курьер создан успешно"):
            assert response.status_code == 201, f"Ожидается статус 201, получен {response.status_code}"
            assert response.json().get("ok") is True, "В ответе должно быть ok: true"

        # Удаление курьера в фикстуре

    @allure.title("Попытка создать курьера с уже существующим логином")
    def test_create_duplicate_courier(self, create_and_delete_courier):
        # Получаем данные существующего курьера из фикстуры
        login, password, courier_id = create_and_delete_courier
        
        with allure.step("Попытка создать курьера с дублирующимся логином"):
            payload = {
                "login": login,
                "password": "different_password",
                "firstName": "different_name"
            }
            response = requests.post(Endpoints.CREATE_COURIER, json=payload)
        
        with allure.step("Проверяем, что возникает ошибка конфликта"):
            assert response.status_code == 409, f"Ожидается ошибка 409, получен {response.status_code}"
            assert "message" in response.json(), "В ответе должно быть сообщение об ошибке"

    # Проверка реакции системы при отсутствии обязательных полей
    @pytest.mark.parametrize("field_name, expected_codes", [
        ("missing_login", [400, 409]),
        ("missing_password", [400, 409]),
        ("missing_first_name", [400, 409])
    ])
    @allure.title("Создание курьера с отсутствующими обязательными полями: {field_name}")
    def test_create_courier_missing_fields(self, field_name, expected_codes):
        with allure.step(f"Отправляем запрос без поля {field_name}"):
            payload = COURIER_TEST_DATA[field_name]
            response = requests.post(Endpoints.CREATE_COURIER, json=payload)
        
        with allure.step("Проверяем получение ошибки клиента"):
            assert response.status_code in expected_codes, (
                f"Ожидается код из {expected_codes}, получен {response.status_code}"
            )
            assert "message" in response.json(), "В ответе должно содержаться сообщение об ошибке"
            
