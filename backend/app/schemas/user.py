from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator
from typing import Optional
import re


class UserCreate(BaseModel):
    first_name: str = Field(..., min_length=2, max_length=50)
    middle_name: Optional[str] = Field(default=None, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)

    email: EmailStr

    phone_number: Optional[str] = Field(default=None)

    role: str
    institution: Optional[str] = Field(default=None, max_length=150)

    password: str = Field(..., min_length=8, max_length=20)
    confirm_password: str = Field(..., min_length=8, max_length=20)


    # Validate names
    @field_validator("first_name", "middle_name", "last_name")
    @classmethod
    def validate_name(cls, value):

        if value is None:
            return value

        value = value.strip()

        if not re.fullmatch(r"[A-Za-z ]+", value):
            raise ValueError(
                "Name should contain only alphabets and spaces."
            )

        return value


    # Validate phone number
    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, value):

        if value is None or value.strip() == "":
            return None

        value = value.strip()

        if not re.fullmatch(r"[6-9]\d{9}", value):
            raise ValueError(
                "Phone number must be a valid 10-digit Indian mobile number."
            )

        return value


    # Validate role
    @field_validator("role")
    @classmethod
    def validate_role(cls, value):

        allowed_roles = {
            "Student",
            "Research Scholar",
            "Professor / Faculty",
            "Industry Researcher",
            "Other"
        }

        if value not in allowed_roles:
            raise ValueError("Invalid role selected.")

        return value


    # Validate password strength
    @field_validator("password")
    @classmethod
    def validate_password(cls, value):

        if not re.search(r"[A-Z]", value):
            raise ValueError(
                "Password must contain at least one uppercase letter."
            )

        if not re.search(r"[a-z]", value):
            raise ValueError(
                "Password must contain at least one lowercase letter."
            )

        if not re.search(r"\d", value):
            raise ValueError(
                "Password must contain at least one digit."
            )

        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', value):
            raise ValueError(
                "Password must contain at least one special character."
            )

        return value


    # Password == Confirm Password
    @model_validator(mode="after")
    def passwords_match(self):

        if self.password != self.confirm_password:
            raise ValueError(
                "Password and confirm password do not match."
            )

        return self