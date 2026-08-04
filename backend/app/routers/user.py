from fastapi import APIRouter, HTTPException

from app.schemas.user import UserCreate
from app.utils.security import hash_password, create_access_token
from app.crud.user import (
    create_user,
    get_all_users,
    get_user_by_id,
    get_user_by_email,
    get_user_by_phone,
    update_user,
    delete_user,
)

router = APIRouter()


# =========================
# CREATE USER / REGISTER
# =========================
@router.post("/")
def add_user(user: UserCreate):

    # Check duplicate email
    if get_user_by_email(user.email) is not None:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Check duplicate phone number
    if user.phone_number and get_user_by_phone(user.phone_number) is not None:
        raise HTTPException(
            status_code=400,
            detail="Phone number already registered"
        )

    # Hash password before storing
    hashed_password = hash_password(user.password)

    user_id = create_user(
        user.first_name,
        user.middle_name,
        user.last_name,
        user.email,
        user.phone_number,
        user.role,
        user.institution,
        hashed_password
    )

    # Create JWT token
    token = create_access_token({
        "sub": user.email,
        "user_id": user_id
    })

    return {
        "message": "User created successfully",
        "user_id": user_id,
        "access_token": token,
        "token_type": "bearer"
    }


# =========================
# GET ALL USERS
# =========================
@router.get("/")
def fetch_users():

    users = get_all_users()

    result = []

    for user in users:
        result.append({
            "user_id": user[0],
            "first_name": user[1],
            "middle_name": user[2],
            "last_name": user[3],
            "email": user[4],
            "phone_number": user[5],
            "role": user[6],
            "institution": user[7],
            "created_at": user[8]
        })

    return result


# =========================
# GET USER BY ID
# =========================
@router.get("/{user_id}")
def fetch_user(user_id: int):

    user = get_user_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "user_id": user[0],
        "first_name": user[1],
        "middle_name": user[2],
        "last_name": user[3],
        "email": user[4],
        "phone_number": user[5],
        "role": user[6],
        "institution": user[7],
        "created_at": user[8]
    }


# =========================
# UPDATE USER
# =========================
@router.put("/{user_id}")
def edit_user(user_id: int, updated_user: UserCreate):

    existing_user = get_user_by_id(user_id)

    if existing_user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # Check whether email belongs to another account
    email_user = get_user_by_email(updated_user.email)

    if email_user is not None and email_user[0] != user_id:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Check whether phone belongs to another account
    if updated_user.phone_number:
        phone_user = get_user_by_phone(updated_user.phone_number)

        if phone_user is not None and phone_user[0] != user_id:
            raise HTTPException(
                status_code=400,
                detail="Phone number already registered"
            )

    hashed_password = hash_password(updated_user.password)

    update_user(
        user_id,
        updated_user.first_name,
        updated_user.middle_name,
        updated_user.last_name,
        updated_user.email,
        updated_user.phone_number,
        updated_user.role,
        updated_user.institution,
        hashed_password
    )

    return {
        "message": "User updated successfully"
    }


# =========================
# DELETE USER
# =========================
@router.delete("/{user_id}")
def remove_user(user_id: int):

    if get_user_by_id(user_id) is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    delete_user(user_id)

    return {
        "message": "User deleted successfully"
    } 