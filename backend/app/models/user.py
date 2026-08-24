from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    # Personal information
    first_name = Column(String(50), nullable=True)
    middle_name = Column(String(50), nullable=True)
    last_name = Column(String(50), nullable=True)

    # Contact
    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    phone_number = Column(
        String(20),
        unique=True,
        nullable=True
    )

    # Research profile
    role = Column(String(50), nullable=True)
    institution = Column(String(150), nullable=True)

    # Password is already HASHED before being stored
    password = Column(String(255), nullable=False)

    # Forgot Password
    reset_token = Column(String, nullable=True)
    reset_token_expiry = Column(DateTime, nullable=True)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )