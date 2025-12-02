from db import get_connection

def get_student_info(student_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT u.name, u.phone_no, s.year, s.class, s.fine_due
    FROM Student_data s
    JOIN User_data u ON s.student_id = u.user_id
    WHERE s.student_id = %s
    """
    cursor.execute(query, (student_id,))
    student = cursor.fetchone()

    conn.close()
    return student
