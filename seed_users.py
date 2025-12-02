from db import get_connection

def add_user(name, phone, role, user_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO user_data (name, phone_no, role, user_id)
        VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (name, phone, role, user_id))
    conn.commit()
    cursor.close()
    conn.close()

    print("User inserted successfully!")

# Add default admin
add_user("Admin", "9999999999", "admin", "admin001")

# Add some sample students
add_user("Tathya", "1234567890", "student", "stu101")
add_user("Rahul", "9876543210", "student", "stu102")
add_user("Priya", "9988776655", "student", "stu103")
