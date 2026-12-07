"""Базовый класс для работы с API (по образцу base_request из api_testing)."""
import pprint

import requests


class ExtendedBaseRequest:
    def __init__(self, base_url):
        self.base_url = base_url
        # Общие заголовки для всех запросов
        self.headers = {"Content-Type": "application/json"}

    def _request(self, url, method, data=None, expected_error=False):
        """Универсальный метод для выполнения запросов."""
        response = None
        if method.upper() == "GET":
            response = requests.get(url, headers=self.headers)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, headers=self.headers)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data, headers=self.headers)
        elif method.upper() == "DELETE":
            response = requests.delete(url, headers=self.headers)
        else:
            raise ValueError(f"Unsupported method: {method}")

        # Логирование запроса и статуса
        pprint.pprint(f"{method} {url}")
        pprint.pprint(f"Status: {response.status_code}")

        if not expected_error and response.status_code >= 400:
            raise Exception(
                f"Request failed with status {response.status_code}: {response.text}"
            )
        return response

    def get(self, endpoint, endpoint_id=None, expected_error=False):
        url = f"{self.base_url}/{endpoint}" + (f"/{endpoint_id}" if endpoint_id else "")
        response = self._request(url, "GET", expected_error=expected_error)
        return response.json() if response.text else None

    def post(self, endpoint, data, expected_error=False):
        url = f"{self.base_url}/{endpoint}"
        response = self._request(url, "POST", data=data, expected_error=expected_error)
        return response.json() if response.text else None

    def put(self, endpoint, endpoint_id, data, expected_error=False):
        url = f"{self.base_url}/{endpoint}/{endpoint_id}"
        response = self._request(url, "PUT", data=data, expected_error=expected_error)
        return response.json() if response.text else None

    def delete(self, endpoint, endpoint_id, expected_error=False):
        url = f"{self.base_url}/{endpoint}/{endpoint_id}"
        response = self._request(url, "DELETE", expected_error=expected_error)
        return response.json() if response.text else None


# Инициализация для Petstore
BASE_URL_PETSTORE = "https://petstore.swagger.io/v2"
api = ExtendedBaseRequest(BASE_URL_PETSTORE)
