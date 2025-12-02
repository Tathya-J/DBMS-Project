from db import get_connection

def issue_book(student_id, book_id, issue_date, return_date):
    conn = get_connection()
    cursor = conn.cursor()

    # Check quantity
    cursor.execute("SELECT quantity FROM book WHERE book_id=%s", (book_id,))
    qty = cursor.fetchone()[0]

    if qty <= 0:
        return "Book not available!"

    # Insert issue record
    query = """
    INSERT INTO Issue_data (student_id, book_id, issue_date, return_date)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (student_id, book_id, issue_date, return_date))

    # Decrease quantity
    cursor.execute("UPDATE book SET quantity = quantity - 1 WHERE book_id=%s", (book_id,))

    conn.commit()
    conn.close()
    return "Book issued successfully!"


def return_book(issue_id, actual_return_date):
    conn = get_connection()
    cursor = conn.cursor()

    # Fetch book_id
    cursor.execute("SELECT book_id FROM Issue_data WHERE issue_id=%s", (issue_id,))
    book_id = cursor.fetchone()[0]

    # Update return date
    query = """
    UPDATE Issue_data SET actual_return_date = %s
    WHERE issue_id = %s
    """
    cursor.execute(query, (actual_return_date, issue_id))

    # Increase quantity
    cursor.execute("UPDATE book SET quantity = quantity + 1 WHERE book_id=%s", (book_id,))

    conn.commit()
    conn.close()
    return "Book returned successfully!"
