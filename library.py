
# Core logic of the system - adding books/members, issuing, returning, searching

from datetime import datetime, timedelta
from database import get_connection
from models import Book, Member

LOAN_DAYS = 14        # how many days a book can be kept before it's late
FINE_PER_DAY = 5       # fine in rupees per day after due date


class Library:
    def __init__(self):
        self.conn = get_connection()
        self.cur = self.conn.cursor()

    # ---------------- BOOKS ----------------

    def add_book(self, isbn, title, author, copies=1):
        row = self.cur.execute("SELECT * FROM books WHERE isbn=?", (isbn,)).fetchone()

        if row:
            # book already exists, just bump up the copies
            self.cur.execute("""
                UPDATE books
                SET total_copies = total_copies + ?, available_copies = available_copies + ?
                WHERE isbn = ?
            """, (copies, copies, isbn))
            print(f"Already had '{title}', added {copies} more copies.")
        else:
            self.cur.execute("""
                INSERT INTO books (isbn, title, author, total_copies, available_copies)
                VALUES (?, ?, ?, ?, ?)
            """, (isbn, title, author, copies, copies))
            print(f"'{title}' added to the library.")

        self.conn.commit()

    def list_all_books(self):
        rows = self.cur.execute("SELECT * FROM books").fetchall()

        if not rows:
            print("No books added yet.")
            return

        for r in rows:
            book = Book(r[0], r[1], r[2], r[3], r[4])
            print(book)

    def search_book(self, keyword):
        rows = self.cur.execute("""
            SELECT * FROM books
            WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")).fetchall()

        if not rows:
            print("Nothing matched your search.")
            return

        for r in rows:
            book = Book(r[0], r[1], r[2], r[3], r[4])
            print(book)

    # ---------------- MEMBERS ----------------

    def add_member(self, member_id, name, email=""):
        exists = self.cur.execute("SELECT * FROM members WHERE member_id=?", (member_id,)).fetchone()
        if exists:
            print("A member with this ID is already registered.")
            return

        self.cur.execute("INSERT INTO members (member_id, name, email) VALUES (?, ?, ?)",
                          (member_id, name, email))
        self.conn.commit()
        print(f"Member '{name}' registered.")

    def list_all_members(self):
        rows = self.cur.execute("SELECT * FROM members").fetchall()
        if not rows:
            print("No members registered yet.")
            return
        for r in rows:
            m = Member(r[0], r[1], r[2])
            print(m)

    # ---------------- ISSUE / RETURN ----------------

    def issue_book(self, isbn, member_id):
        book = self.cur.execute("SELECT * FROM books WHERE isbn=?", (isbn,)).fetchone()
        member = self.cur.execute("SELECT * FROM members WHERE member_id=?", (member_id,)).fetchone()

        if not book:
            print("No book found with that ISBN.")
            return
        if not member:
            print("No member found with that ID.")
            return
        if book[4] <= 0:   # available_copies column
            print("Sorry, no copies available right now.")
            return

        issue_date = datetime.now()
        due_date = issue_date + timedelta(days=LOAN_DAYS)

        self.cur.execute("""
            INSERT INTO transactions (isbn, member_id, issue_date, due_date)
            VALUES (?, ?, ?, ?)
        """, (isbn, member_id, issue_date.strftime("%Y-%m-%d"), due_date.strftime("%Y-%m-%d")))

        self.cur.execute("UPDATE books SET available_copies = available_copies - 1 WHERE isbn=?", (isbn,))
        self.conn.commit()

        print(f"Book issued to member {member_id}. Due back by {due_date.strftime('%Y-%m-%d')}.")

    def return_book(self, isbn, member_id):
        txn = self.cur.execute("""
            SELECT * FROM transactions
            WHERE isbn=? AND member_id=? AND return_date IS NULL
            ORDER BY id DESC LIMIT 1
        """, (isbn, member_id)).fetchone()

        if not txn:
            print("Couldn't find an active issue record for this book and member.")
            return

        txn_id = txn[0]
        due_date = datetime.strptime(txn[4], "%Y-%m-%d")
        return_date = datetime.now()

        days_late = (return_date - due_date).days
        fine = max(0, days_late) * FINE_PER_DAY

        self.cur.execute("""
            UPDATE transactions SET return_date=?, fine=? WHERE id=?
        """, (return_date.strftime("%Y-%m-%d"), fine, txn_id))

        self.cur.execute("UPDATE books SET available_copies = available_copies + 1 WHERE isbn=?", (isbn,))
        self.conn.commit()

        if fine > 0:
            print(f"Returned, but it was {days_late} day(s) late. Fine: Rs.{fine}")
        else:
            print("Returned on time, no fine. Nice.")

    def close(self):
        self.conn.close()