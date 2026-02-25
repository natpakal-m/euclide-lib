import json
import requests


def pretty(d: dict, indent: int = 2, ensure_ascii: bool = False) -> str:
    return json.dumps(d, indent=indent, ensure_ascii=ensure_ascii, default=str)

class va:
    @staticmethod
    def auth(base_url: str, email: str, password: str):
        url = f"{base_url}/core/api/managements/1.0/login"
        payload = {"grant_type": "password", "accountType": "email", "username": email, "password": password}
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        response = requests.request("POST", url, headers=headers, data=payload)
        data = response.json()
        return pretty(data)

    @staticmethod
    def auth_pretty(base_url: str, email: str, password: str) -> str:
        return pretty(va.auth(base_url, email, password))