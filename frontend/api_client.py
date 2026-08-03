import requests

BASE_URL = "http://localhost:8000"  # change if backend runs elsewhere (e.g. "http://backend:8000" in Docker)


def login(email: str, password: str):
    """
    Calls POST /auth/login on the FastAPI backend.
    Returns (success: bool, payload: dict | str)
      - on success: payload is the response JSON (contains access_token)
      - on failure: payload is a human-readable error message
    """
    try:
        response = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": email, "password": password},
            timeout=10,
        )
    except requests.exceptions.ConnectionError:
        return False, "Could not connect to the server. Please try again later."

    if response.status_code == 200:
        return True, response.json()

    try:
        detail = response.json().get("detail", "Login failed.")
    except ValueError:
        detail = "Login failed."

    # FastAPI validation errors (422) return a list under "detail" — flatten to a readable string
    if isinstance(detail, list):
        detail = "; ".join(err.get("msg", "Invalid input") for err in detail)

    return False, detail

def forgot_password(email: str):
    """
    Calls POST /auth/forgot-password
    Returns (success: bool, payload: dict | str)
    """
    try:
        response = requests.post(
            f"{BASE_URL}/auth/forgot-password",
            json={"email": email},
            timeout=10,
        )
    except requests.exceptions.ConnectionError:
        return False, "Could not connect to the server."

    if response.status_code == 200:
        return True, response.json()

    try:
        detail = response.json().get("detail", "Request failed.")
    except ValueError:
        detail = "Request failed."

    if isinstance(detail, list):
        detail = "; ".join(err.get("msg", "Invalid input") for err in detail)

    return False, detail