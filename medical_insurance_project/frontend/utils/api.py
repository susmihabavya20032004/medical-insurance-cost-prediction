import requests

BASE_URL = "http://127.0.0.1:5000"


def predict(data):

    response = requests.post(
        f"{BASE_URL}/predict",
        json=data
    )

    return response.json()


def get_users():

    response = requests.get(
        f"{BASE_URL}/users"
    )

    return response.json()