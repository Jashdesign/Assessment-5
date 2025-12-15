from db import connect_db
from datetime import date,datetime

def add_book(title, author, copies):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books (title, author, copies) VALUES (?, ?, ?)",
        (title, author, copies)
    )

    conn.commit()
    conn.close()

def get_all_books():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    conn.close()
    return books

def add_member(name, phone):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO members (name, phone) VALUES (?, ?)",
        (name, phone)
    )

    conn.commit()
    conn.close()

def borrow_book(book_id, member_id):
    conn = connect_db()
    cursor = conn.cursor()

    # Check book copies
    cursor.execute("SELECT copies FROM books WHERE id=?", (book_id,))
    book = cursor.fetchone()

    if book is None:
        print("Book not found")
        return

    if book[0] <= 0:
        print("No copies available")
        return

    # Borrow book
    today = date.today().isoformat()

    cursor.execute(
        "INSERT INTO loans (book_id, member_id, borrow_date) VALUES (?, ?, ?)",
        (book_id, member_id, today)
    )

    cursor.execute(
        "UPDATE books SET copies = copies - 1 WHERE id=?",
        (book_id,)
    )

    conn.commit()
    conn.close()

    print("Book borrowed successfully")

def return_book(loan_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT borrow_date, book_id FROM loans WHERE id=?", (loan_id,))
    loan = cursor.fetchone()

    if loan is None:
        print("Loan not found")
        return

    borrow_date = datetime.fromisoformat(loan[0]).date()
    today = date.today()

    days_used = (today - borrow_date).days
    fine = 0

    if days_used > 7:
        fine = (days_used - 7) * 10

    # Update return date
    cursor.execute(
        "UPDATE loans SET return_date=? WHERE id=?",
        (today.isoformat(), loan_id)
    )

    # Increase book copies
    cursor.execute(
        "UPDATE books SET copies = copies + 1 WHERE id=?",
        (loan[1],)
    )

    conn.commit()
    conn.close()

    print("Book returned")
    print("Fine to pay: ₹", fine)

