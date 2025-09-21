import pytest
import requests
import allure
from helpers import Endpoints, ORDER_TEST_DATA

class TestCreateOrder:

    @pytest.mark.parametrize("color, color_name", [
        (["BLACK"], "черный"),
        (["GREY"], "серый"),
        (["BLACK", "GREY"], "оба цвета")
    ])
    @allure.title("Создание заказа с цветом: {color_name}")
    def test_create_order_with_colors(self, color, color_name):
    
        # Копируем базовый шаблон заказа, чтобы не изменять исходные данные
        with allure.step("Формируем заказ с выбранным цветом"):
            payload = ORDER_TEST_DATA["basic_order"].copy()
            payload["color"] = color                    # Задаем цвет или цвета для заказа
        
        # Отправка POST-запроса на создание заказа с указанным payload            
        with allure.step("Отправляем запрос на создание заказа"):
            response = requests.post(Endpoints.CREATE_ORDER, json=payload)
        
        # Проверяем, что заказ создан успешно и в ответе есть уникальный трек-номер заказа
        with allure.step("Валидация успешного создания заказа"):
            assert response.status_code == 201, "Ожидается статус 201 CREATED"
            assert "track" in response.json(), "В ответе должен присутствовать номер трека"
            assert isinstance(response.json()["track"], int), "Номер трека должен иметь тип int"

    @allure.title("Создание заказа без указания цвета")
    def test_create_order_without_color(self):
        with allure.step("Отправляем заказ без параметра цвета"):
            payload = ORDER_TEST_DATA["basic_order"]
            response = requests.post(Endpoints.CREATE_ORDER, json=payload)
        
        with allure.step("Проверяем, что заказ успешно создан"):
            assert response.status_code == 201, "Ожидаемый статус ответа — 201"
            assert "track" in response.json(), "Ответ должен содержать track номер"
            