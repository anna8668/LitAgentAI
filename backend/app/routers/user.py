from fastapi import APIRouter, HTTPException

from app.schemas.user import UserCreate
from app.crud.user import (
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    delete_user,
)

router = APIRouter()


# CREATE USER
@router.post("/")
def add_user(user: UserCreate):
    user_id = create_user(user.name, user.email, user.password)

    return {
        "message": "User created successfully",
        "user_id": user_id
    }


# GET ALL USERS
@router.get("/")
def fetch_users():
    users = get_all_users()

    result = []

    for user in users:
        result.append({
            "user_id": user[0],
            "name": user[1],
            "email": user[2],
            "password": user[3],
            "created_at": user[4]
        })

    return result


# GET USER BY ID
@router.get("/{user_id}")
def fetch_user(user_id: int):

    user = get_user_by_id(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "user_id": user[0],
        "name": user[1],
        "email": user[2],
        "password": user[3],
        "created_at": user[4]
    }


# UPDATE USER
@router.put("/{user_id}")
def edit_user(user_id: int, updated_user: UserCreate):

    if get_user_by_id(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")

    update_user(
        user_id,
        updated_user.name,
        updated_user.email,
        updated_user.password
    )

    return {
        "message": "User updated successfully"
    }


# DELETE USER
@router.delete("/{user_id}")
def remove_user(user_id: int):

    if get_user_by_id(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")

    delete_user(user_id)

    return {
        "message": "User deleted successfully"
    }