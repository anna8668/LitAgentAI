import psycopg2


def get_connection():
    conn = psycopg2.connect(
        # host="db",
        host="localhost",
        database="rag_db",
        user="postgres",
        password="postgres",
        port="5432"
    )
    return conn