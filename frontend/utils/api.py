import requests


class ApiError(Exception):
    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def _extract_detail(data: dict) -> str:
    detail = data.get("detail")

    if detail is None:
        return "Something went wrong. Please try again."

    # FastAPI validation errors (422) come back as a list of error objects,
    # e.g. [{"msg": "Value error, ...", "loc": [...], ...}]
    if isinstance(detail, list):
        messages = []
        for item in detail:
            msg = item.get("msg", "") if isinstance(item, dict) else str(item)
            msg = msg.replace("Value error, ", "")
            if msg:
                messages.append(msg)
        return "; ".join(messages) if messages else "Please check your input and try again."

    return str(detail)


def _handle_response(response):
    try:
        data = response.json()
    except ValueError:
        data = {}

    if response.status_code >= 400:
        raise ApiError(_extract_detail(data), response.status_code)

    return data


def post(endpoint: str, payload: dict, timeout: int = 10):
    try:
        response = requests.post(endpoint, json=payload, timeout=timeout)
    except requests.exceptions.ConnectionError:
        raise ApiError("Cannot reach the server. Is the backend running?")
    except requests.exceptions.Timeout:
        raise ApiError("Request timed out. Please try again.")

    return _handle_response(response)


def get(endpoint: str, params: dict = None, timeout: int = 10):
    try:
        response = requests.get(endpoint, params=params, timeout=timeout)
    except requests.exceptions.ConnectionError:
        raise ApiError("Cannot reach the server. Is the backend running?")
    except requests.exceptions.Timeout:
        raise ApiError("Request timed out. Please try again.")

    return _handle_response(response)


def post_file(endpoint: str, file, timeout: int = 60):
    try:
        files = {"file": (file.name, file.getvalue(), "application/pdf")}
        response = requests.post(endpoint, files=files, timeout=timeout)
    except requests.exceptions.ConnectionError:
        raise ApiError("Cannot reach the server. Is the backend running?")
    except requests.exceptions.Timeout:
        raise ApiError("Request timed out. Please try again.")
    return _handle_response(response)

def post_query(endpoint: str, params: dict, timeout: int = 60):
    try:
        response = requests.post(endpoint, params=params, timeout=timeout)
    except requests.exceptions.ConnectionError:
        raise ApiError("Cannot reach the server. Is the backend running?")
    except requests.exceptions.Timeout:
        raise ApiError("Request timed out. Please try again.")
    return _handle_response(response)