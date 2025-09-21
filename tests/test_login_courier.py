import pytest
import requests
import allure
from helpers import Endpoints, COURIER_TEST_DATA

class TestLoginCourier:

    @allure.title("Успешный вход курьера в систему")
    def test_login_courier_success(self, create_and_delete_courier):
        login, password, courier_id = create_and_delete_courier
        
        # Формируем тело POST-запроса с корректными учетными данными курьера
        with allure.step("Выполняем попытку авторизации"):
            payload = {"login": login, "password": password}
            response = requests.post(Endpoints.LOGIN_COURIER, json=payload)
        
        with allure.step("Проверяем, что логин прошёл успешно"):
            assert response.status_code == 200, "Ожидается статус 200"
            assert "id" in response.json(), "В ответе должен присутствовать идентификатор курьера"

    @allure.title("Попытка входа с некорректным паролем")
    def test_login_wrong_password(self, create_and_delete_courier):
        login, password, courier_id = create_and_delete_courier
        
        with allure.step("Пытаемся войти с неверным паролем"):
            payload = {"login": login, "password": "wrong_password"}
            response = requests.post(Endpoints.LOGIN_COURIER, json=payload)
        
        with allure.step("Проверяем, что получена ошибка авторизации"):
            assert response.status_code == 404, "Ожидается ошибка 404"
            assert "message" in response.json(), "В ответе должно содержаться сообщение об ошибке"

    @pytest.mark.parametrize("test_data", [
        ("missing_login", 400),
        ("missing_password", 400),
        ("nonexistent_user", 404)
    ])
    @allure.title("Проверка входа с некорректными данными: {test_data[0]}")
    def test_login_problem_cases(self, test_data):
        field_name, expected_code = test_data
        
        # Подставляем данные с различными проблемными сценариями:
        # отсутствие логина, отсутствие пароля и попытка входа несуществующим пользователем
        with allure.step("Отправляем запрос с некорректными данными"):
            payload = COURIER_TEST_DATA[field_name]
            response = requests.post(Endpoints.LOGIN_COURIER, json=payload)
        
        # Проверяем, что сервер возвращает ожидаемый код ошибки,
        # а также сообщение об ошибке, если это не таймаут
        # Исключение по таймауту добавлено, т.к. при 504 тело ответа может отсутствовать или быть непредсказуемым
        with allure.step("Валидация полученного ответа"):
            assert response.status_code == expected_code, f"Ожидается код {expected_code}"
            if expected_code != 504:  # Исключаем проверку для таймаута
                assert "message" in response.json(), "Ответ должен содержать сообщение об ошибке"
                