
# Данные для тестирования курьеров, включают случаи с пропущенными обязательными полями

COURIER_TEST_DATA = {
    # Тестовые данные с отсутствием логина
    "missing_login": {
        "password": "test123",
        "firstName": "Test"
    },
    # Тестовые данные с отсутствием пароля
    "missing_password": {
        "login": "testuser",
        "firstName": "Test"
    },
    # Тестовые данные с отсутствием имени
    "missing_first_name": {
        "login": "testuser",
        "password": "test123"
    },
    # Тестовые данные с несуществующим пользователем
    "nonexistent_user": {
        "login": "nonexistent_user",
        "password": "password123"
    }
}

# Данные для тестирования заказов
ORDER_TEST_DATA = {
    "basic_order": {
        "firstName": "Алексей",
        "lastName": "Агутин", 
        "address": "ул. Маяковского, д. 22",
        "metroStation": "2",
        "phone": "+79889985559",
        "rentTime": 3,
        "deliveryDate": "2025-09-15",
        "comment": "Первый тест"
    },
    "minimal_order": {
        "firstName": "Максим",
        "lastName": "Комаров",
        "address": "ул. Ломоносова, д. 10",
        "metroStation": "3",
        "phone": "+79889985656",
        "rentTime": 2,
        "deliveryDate": "2024-08-14",
        "comment": "Второй тест"
    }
}
