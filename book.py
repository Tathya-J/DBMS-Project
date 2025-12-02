from db import get_connection

def add_book(title, author, subject, quantity, barcode):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO book (title, author, subject, quantity, barcode)
    VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (title, author, subject, quantity, barcode))
    
    conn.commit()
    conn.close()
    return "Book Added Successfully!"


def list_books():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM book")
    books = cursor.fetchall()

    conn.close()
    return books


def search_books(keyword):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT * FROM book 
    WHERE title LIKE %s OR author LIKE %s OR subject LIKE %s
    """
    like = f"%{keyword}%"
    cursor.execute(query, (like, like, like))

    results = cursor.fetchall()
    conn.close()
    return results
