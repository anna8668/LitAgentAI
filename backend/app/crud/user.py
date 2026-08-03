from app.database import get_connection


# CREATE
def create_user(name, email, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO users (name, email, password)
        VALUES (%s, %s, %s)
        RETURNING user_id;
        """,
        (name, email, password)
    )

    user_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return user_id


# READ ALL
def get_all_users():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users;")

    users = cur.fetchall()

    cur.close()
    conn.close()

    return users


# READ ONE
def get_user_by_id(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT * FROM users
        WHERE user_id = %s;
        """,
        (user_id,)
    )

    user = cur.fetchone()

    cur.close()
    conn.close()

    return user


# UPDATE
def update_user(user_id, name, email, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE users
        SET name = %s,
            email = %s,
            password = %s
        WHERE user_id = %s;
        """,
        (name, email, password, user_id)
    )

    conn.commit()

    cur.close()
    conn.close()


# DELETE
def delete_user(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM users
        WHERE user_id = %s;
        """,
        (user_id,)
    )

    conn.commit()

    cur.close()
    conn.close()