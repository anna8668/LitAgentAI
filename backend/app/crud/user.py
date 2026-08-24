from app.database import get_connection


# CREATE USER
def create_user(
    first_name,
    middle_name,
    last_name,
    email,
    phone_number,
    role,
    institution,
    password
):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO users (
            first_name,
            middle_name,
            last_name,
            email,
            phone_number,
            role,
            institution,
            password
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id;
        """,
        (
            first_name,
            middle_name,
            last_name,
            email,
            phone_number,
            role,
            institution,
            password
        )
    )

    user_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return user_id


# GET ALL USERS
def get_all_users():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            id,
            first_name,
            middle_name,
            last_name,
            email,
            phone_number,
            role,
            institution,
            created_at
        FROM users
        ORDER BY id;
        """
    )

    users = cur.fetchall()

    cur.close()
    conn.close()

    return users


# GET USER BY ID
def get_user_by_id(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            id,
            first_name,
            middle_name,
            last_name,
            email,
            phone_number,
            role,
            institution,
            created_at
        FROM users
        WHERE id = %s;
        """,
        (user_id,)
    )

    user = cur.fetchone()

    cur.close()
    conn.close()

    return user


# GET USER BY EMAIL
def get_user_by_email(email):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM users
        WHERE email = %s;
        """,
        (email,)
    )

    user = cur.fetchone()

    cur.close()
    conn.close()

    return user


# GET USER BY PHONE NUMBER
def get_user_by_phone(phone_number):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM users
        WHERE phone_number = %s;
        """,
        (phone_number,)
    )

    user = cur.fetchone()

    cur.close()
    conn.close()

    return user


# UPDATE USER
def update_user(
    user_id,
    first_name,
    middle_name,
    last_name,
    email,
    phone_number,
    role,
    institution,
    password
):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE users
        SET first_name = %s,
            middle_name = %s,
            last_name = %s,
            email = %s,
            phone_number = %s,
            role = %s,
            institution = %s,
            password = %s
        WHERE id = %s;
        """,
        (
            first_name,
            middle_name,
            last_name,
            email,
            phone_number,
            role,
            institution,
            password,
            user_id
        )
    )

    conn.commit()
    cur.close()
    conn.close()


# DELETE USER
def delete_user(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM users
        WHERE id = %s;
        """,
        (user_id,)
    )

    conn.commit()
    cur.close()
    conn.close()