import pytest

from pythonProject.My_Flask_Pytest_App.App import app

@pytest.fixture #благодаря этому "декоратору" теперь функция автоматически запускается при старте теста
def client():
    app.config['TESTING'] = True #устанавливает config-урационный параметр у Flask, который включает режим теста

    with app.test_client() as client: # создаёт тестовый клиент, он эмулирует http запросы без запуска сервера
        yield client    #в этот момент функция приостанавливается, а тест выполняется с переданным ей client
        # после этого код мог бы выполниться дальше


def test_ping(client):
    response = client.get('/ping') #использует тестовый client из фикстуры, возвращая объект ответа в response
    assert response.status_code == 200 #код статуса 200 означает успешный запрос (есть ещё 404, 500 и другие...)
    assert b'pong' in response.data, 'в ответе не pong!' #проверяет соответствие данных, если ложно,
    # то тест не проходит и возвращается второй аргумент (после запятой - 'в ответе не pong!')
    # почему b'pong'? Flask возвращает данные в байтах, префикс b означает "байтовую строку" (коды символов)


def posting(client):
    url = "/car/add"
    data = {"mark": "BMW", "color": "black"}
    headers = {"Content-Type": "application/json"}
    client.post(url, json=data, headers=headers)

    return client


def test_get_car(client):
    client = posting(client)
    url = "/car/get?mark=BMW"
    response = client.get(url)

    assert response.status_code == 200
    assert response.json == {"mark": "BMW", "color": "black"}


def test_car_add(client):
    url = "/car/add"
    data = {"mark": "BMW", "color": "black"}
    headers = {"Content-Type": "application/json"}
    response = client.post(url, json=data, headers=headers)

    assert response.status_code == 201
    assert response.json == {"mark": "BMW", "color": "black"}

    get_response = client.get('/car/get?mark=BMW')
    assert get_response.status_code == 200
    assert get_response.json == {"mark": "BMW", "color": "black"}

def test_car_update_color(client):
    client = posting(client)

    url = "/car/update-color?mark=BMW"
    data = {"color": "white"}
    headers = {"Content-Type": "application/json"}

    response = client.put(url, json=data, headers=headers)

    assert response.status_code == 201

    get_response = client.get('/car/get?mark=BMW')
    assert get_response.status_code == 200
    assert get_response.json == {"mark": "BMW", "color": "white"}


def test_car_delete(client):
    client = posting(client)

    url = "/car/delete-by-mark?mark=BMW"

    response = client.delete(url)

    assert response.status_code == 204

    get_response = client.get('/car/get?mark=BMW')
    assert get_response.status_code == 404