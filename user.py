from db import get_connection

def login(username, phone_no):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT * FROM User_data
    WHERE name = %s AND phone_no = %s
    """
    cursor.execute(query, (username, phone_no))
    user = cursor.fetchone()

    conn.close()
    return user
