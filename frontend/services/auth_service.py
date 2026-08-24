from typing import Optional

from utils.api import post, ApiError
from utils.constants import REGISTER_ENDPOINT


def register_user(
    first_name: str,
    middle_name: Optional[str],
    last_name: str,
    email: str,
    phone_number: Optional[str],
    role: str,
    institution: Optional[str],
    password: str,
    confirm_password: str
) -> dict:

    payload = {
        "first_name": first_name,
        "middle_name": middle_name,
        "last_name": last_name,
        "email": email,
        "phone_number": phone_number,
        "role": role,
        "institution": institution,
        "password": password,
        "confirm_password": confirm_password
    }

    try:
        return post(REGISTER_ENDPOINT, payload)

    except ApiError:
        raise