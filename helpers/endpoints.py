# Ручки API
class Endpoints:
    BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"
    


    # Для работы с курьерами
    CREATE_COURIER = f"{BASE_URL}/courier"   # Создание нового курьера
    LOGIN_COURIER = f"{BASE_URL}/courier/login"  # Авторизация курьера в системе
    DELETE_COURIER = f"{BASE_URL}/courier/"   # Удаление курьера
    


    # Для работы с заказами
    CREATE_ORDER = f"{BASE_URL}/orders"  # Создание нового заказа
    GET_ORDERS = f"{BASE_URL}/orders"   # Получение списка всех заказов