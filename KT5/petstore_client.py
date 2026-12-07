"""КТ5, задание 1: клиент Petstore с шагами Allure и вложениями отчёта."""
import json

import requests

try:
    import allure
except ImportError:          # чтобы клиент работал и без allure
    allure = None

BASE_URL = "https://petstore.swagger.io/v2"


class PetstoreClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
            ),
        }

    def _request(self, method, path, data=None, expected_error=False):
        url = f"{self.base_url}/{path}"
        response = requests.request(
            method, url, json=data, headers=self.headers, timeout=30
        )
        if allure is not None:
            with allure.step(f"{method} {path} -> {response.status_code}"):
                payload = {
                    "request": data,
                    "status": response.status_code,
                    "response": response.text[:2000],
                }
                allure.attach(
                    json.dumps(payload, ensure_ascii=False, indent=2, default=str),
                    name=f"{method} {path}",
                    attachment_type=allure.attachment_type.JSON,
                )
        if not expected_error and response.status_code >= 400:
            raise AssertionError(
                f"{method} {url}: HTTP {response.status_code}: {response.text}"
            )
        return response

    def get(self, path, expected_error=False):
        return self._request("GET", path, expected_error=expected_error)

    def post(self, path, data, expected_error=False):
        return self._request("POST", path, data, expected_error=expected_error)

    def put(self, path, data, expected_error=False):
        return self._request("PUT", path, data, expected_error=expected_error)

    def delete(self, path, expected_error=False):
        return self._request("DELETE", path, expected_error=expected_error)
