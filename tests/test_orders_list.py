import pytest
import requests
import allure
from helpers import Endpoints

class TestOrdersList:

    @allure.title("Получение полного списка заказов")
    def test_get_orders_list(self):
        with allure.step("Выполняем запрос на получение всех заказов"):
            response = requests.get(Endpoints.GET_ORDERS)
        
        with allure.step("Проверяем успешность ответа и структуру данных"):
            assert response.status_code == 200, "Код ответа должен быть 200"
            response_json = response.json()
            assert "orders" in response_json, "Ответ должен содержать ключ 'orders'"
            assert isinstance(response_json["orders"], list), "Значение 'orders' должно быть списком"


    @allure.title("Получение заказов с ограничением по количеству")
    def test_get_orders_with_limit(self):
        with allure.step("Запрашиваем заказы с лимитом 5"):
            response = requests.get(f"{Endpoints.GET_ORDERS}?limit=5")
        
        with allure.step("Проверяем, что возвращено не более 5 заказов"):
            assert response.status_code == 200, "Код ответа должен быть 200"
            response_json = response.json()
            orders = response_json["orders"]
            assert len(orders) <= 5, "Количество заказов должно быть не более 5"
            