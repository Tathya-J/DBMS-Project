
import datetime
from db import get_connection


# ================================
# LOGIN FUNCTION
# ================================
def login():
    print("\n=== LOGIN ===")
    username = input("Enter name: ")
    phone = input("Enter phone number: ")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM User_data WHERE name=%s AND phone_no=%s",
        (username, phone)
    )
    user = cursor.fetchone()
    conn.close()

    if user:
        print(f"\nLogin successful! Logged in as {user['role'].upper()}")
        return user
    else:
        print("\nInvalid login. Try again.")
        return None


# ================================
# BOOK FUNCTIONS
# ================================
def add_book():
    print("\n=== ADD BOOK ===")
    title = input("Title: ")
    author = input("Author: ")
    subject = input("Subject: ")
    qty = int(input("Quantity: "))
    barcode = input("Barcode: ")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT INTO book (title, author, subject, quantity, barcode)
           VALUES (%s, %s, %s, %s, %s)""",
        (title, author, subject, qty, barcode)
    )
    conn.commit()
    conn.close()

    print("\nBook added successfully!")


def search_books():
    print("\n=== SEARCH BOOKS ===")
    keyword = input("Enter title/author/subject: ")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    like = f"%{keyword}%"
    cursor.execute(
        """SELECT * FROM book
           WHERE title LIKE %s OR author LIKE %s OR subject LIKE %s""",
        (like, like, like)
    )
    rows = cursor.fetchall()
    conn.close()

    print("\n--- SEARCH RESULTS ---")
    for b in rows:
        print(f"{b['book_id']} | {b['title']} | {b['author']} | Qty: {b['quantity']}")
    print("------------------------")


# ================================
# ISSUE BOOK
# ================================
def issue_book():
    print("\n=== ISSUE BOOK ===")
    student_id = int(input("Enter student ID: "))
    book_id = int(input("Enter book ID: "))

    issue_date = datetime.date.today()
    return_date = issue_date + datetime.timedelta(days=7)  # 7-day issue period

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT quantity FROM book WHERE book_id=%s", (book_id,))
    qty = cursor.fetchone()[0]

    if qty <= 0:
        print("\nBook not available!")
        conn.close()
        return

    cursor.execute(
        """INSERT INTO Issue_data (student_id, book_id, issue_date, return_date)
           VALUES (%s, %s, %s, %s)""",
        (student_id, book_id, issue_date, return_date)
    )

    cursor.execute(
        "UPDATE book SET quantity = quantity - 1 WHERE book_id=%s", (book_id,)
    )

    conn.commit()
    conn.close()

    print("\nBook issued successfully!")
    print(f"Return date: {return_date}")


# ================================
# RETURN BOOK + FINE CALCULATION
# ================================
def return_book():
    print("\n=== RETURN BOOK ===")
    issue_id = int(input("Enter issue ID: "))

    actual_return_date = datetime.date.today()

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Issue_data WHERE issue_id=%s", (issue_id,))
    issue = cursor.fetchone()

    if not issue:
        print("\nInvalid issue ID!")
        return

    book_id = issue["book_id"]

    # Calculate fine
    expected = issue["return_date"]
    actual = actual_return_date

    days_late = (actual - expected).days

    fine = 0
    if days_late > 0:
        fine = days_late * 5  # ₹5 per day

    # Update return record
    cursor.execute(
        "UPDATE Issue_data SET actual_return_date=%s WHERE issue_id=%s",
        (actual_return_date, issue_id)
    )

    # Return quantity back
    cursor.execute(
        "UPDATE book SET quantity = quantity + 1 WHERE book_id=%s",
        (book_id,)
    )

    # Add fine to student table
    if fine > 0:
        cursor.execute(
            "UPDATE Student_data SET fine_due = fine_due + %s WHERE student_id=%s",
            (fine, issue["student_id"])
        )

    conn.commit()
    conn.close()

    print(f"\nBook returned successfully!")
    print(f"Fine: ₹{fine}")


# ================================
# VIEW STUDENT INFORMATION
# ================================
def view_student():
    print("\n=== VIEW STUDENT DETAILS ===")
    student_id = int(input("Enter student ID: "))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """SELECT u.name, u.phone_no, s.year, s.class, s.fine_due
           FROM Student_data s
           JOIN User_data u ON s.student_id = u.user_id
           WHERE s.student_id=%s""",
        (student_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if not row:
        print("\nStudent not found!")
        return

    print("\n--- STUDENT DETAILS ---")
    print(f"Name: {row['name']}")
    print(f"Phone: {row['phone_no']}")
    print(f"Year: {row['year']}")
    print(f"Class: {row['class']}")
    print(f"Fine Due: ₹{row['fine_due']}")
    print("------------------------")


# ================================
# ADMIN MENU
# ================================
def admin_menu():
    while True:
        print("""
======== ADMIN MENU ========
1. Add Book
2. Search Books
3. Issue Book
4. Return Book
5. View Student Details
0. Logout
""")
        ch = input("Enter choice: ")

        if ch == "1":
            add_book()
        elif ch == "2":
            search_books()
        elif ch == "3":
            issue_book()
        elif ch == "4":
            return_book()
        elif ch == "5":
            view_student()
        elif ch == "0":
            break
        else:
            print("\nInvalid choice!")


# ================================
# STUDENT MENU
# ================================
def student_menu(user):
    while True:
        print("""
======== STUDENT MENU ========
1. Search Books
2. View My Details
0. Logout
""")
        ch = input("Enter choice: ")

        if ch == "1":
            search_books()
        elif ch == "2":
            view_student_logged(user)
        elif ch == "0":
            break
        else:
            print("\nInvalid choice!")


def view_student_logged(user):
     conn = get_connection()
     cursor = conn.cursor(dictionary=True)
 
     cursor.execute(
         """SELECT u.name, u.phone_no, s.year, s.class, s.fine_due
           FROM Student_data s
           JOIN User_data u ON s.student_id = u.user_id
            WHERE s.student_id=%s""",
         (user["user_id"],)
     )
     row = cursor.fetchone()
     conn.close()
 
     print("\n--- MY DETAILS ---")
     print(f"Name: {row['name']}")
     print(f"Phone: {row['phone_no']}")
     print(f"Year: {row['year']}")
     print(f"Class: {row['class']}")
     print(f"Fine Due: ₹{row['fine_due']}")
     print("------------------")
 
 
 # ================================
 # MAIN PROGRAM LOOP
 # ================================
def main():
    while True:
         print("\n===== LIBRARY SYSTEM =====")
         user = login()
 
         if user:
             if user["role"] == "admin" or user["role"] == "librarian":
                 admin_menu()
             else:                 
                 student_menu(user)
if __name__ == "__main__":
    main()
