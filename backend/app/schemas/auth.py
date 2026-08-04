import re

from pydantic import BaseModel, EmailStr, field_validator


class LoginRequest(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long")

        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain at least 1 uppercase letter")

        if not re.search(r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>/?\\|`~]", value):
            raise ValueError("Password must contain at least 1 special character")

        digit_count = sum(char.isdigit() for char in value)
        if digit_count > 3:
            raise ValueError("Password must not contain more than 3 digits")

        return value


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str

    @field_validator("new_password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters long")

        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain at least 1 uppercase letter")

        if not re.search(r"[!@#$%^&*()\-_=+\[\]{};:'\",.<>/?\\|`~]", value):
            raise ValueError("Password must contain at least 1 special character")

        digit_count = sum(char.isdigit() for char in value)
        if digit_count > 3:
            raise ValueError("Password must not contain more than 3 digits")

        return value