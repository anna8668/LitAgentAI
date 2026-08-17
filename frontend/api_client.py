import os
import requests

BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

# def login(email: str, password: str):
#     """
#     Calls POST /auth/login on the FastAPI backend.
#     Returns (success: bool, payload: dict | str)
#       - on success: payload is the response JSON (contains access_token)
#       - on failure: payload is a human-readable error message
#     """
#     try:
#         response = requests.post(
#             f"{BASE_URL}/auth/auth/login",
#             json={"email": email, "password": password},
#             timeout=10,
#         )
#     except requests.exceptions.ConnectionError:
#         return False, "Could not connect to the server. Please try again later."

#     if response.status_code == 200:
#         return True, response.json()

#     try:
#         detail = response.json().get("detail", "Login failed.")
#     except ValueError:
#         detail = "Login failed."

#     # FastAPI validation errors (422) return a list under "detail" — flatten to a readable string
#     if isinstance(detail, list):
#         detail = "; ".join(err.get("msg", "Invalid input") for err in detail)

#     return False, detail

def login(email: str, password: str):
    try:
        response = requests.post(
            f"{BASE_URL}/auth/auth/login",
            json={
                "email": email.strip(),
                "password": password
            },
            timeout=10,
        )

        # TEMPORARY DEBUG
        print("LOGIN STATUS:", response.status_code)
        print("LOGIN RESPONSE:", response.text)

    except requests.exceptions.ConnectionError:
        return False, "Could not connect to the server. Please try again later."

    except requests.exceptions.Timeout:
        return False, "Server request timed out."

    except requests.exceptions.RequestException as e:
        return False, f"Request error: {str(e)}"

    if response.status_code == 200:
        return True, response.json()

    try:
        data = response.json()
        detail = data.get("detail", "Login failed.")
    except ValueError:
        detail = f"Login failed. Server returned {response.status_code}."

    if isinstance(detail, list):
        detail = "; ".join(
            err.get("msg", "Invalid input")
            for err in detail
        )

    return False, detail

def forgot_password(email: str):
    """
    Calls POST /auth/forgot-password
    Returns (success: bool, payload: dict | str)
    """
    try:
        response = requests.post(
            f"{BASE_URL}/auth/auth/forgot-password",
            json={"email": email},
            timeout=10,
        )
        print("FORGOT PASSWORD STATUS:", response.status_code)
        print("FORGOT PASSWORD RESPONSE:", response.text)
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