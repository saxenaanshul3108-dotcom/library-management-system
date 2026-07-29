
# Entry point - just a simple menu-driven CLI for now
# (could turn this into a GUI later with tkinter if I have time)

from database import setup_database
from library import Library


def show_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a book")
    print("2. Register a member")
    print("3. Issue a book")
    print("4. Return a book")
    print("5. Search books")
    print("6. Show all books")
    print("7. Show all members")
    print("8. Exit")


def main():
    setup_database()
    lib = Library()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            isbn = input("ISBN: ").strip()
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            copies_input = input("How many copies? (default 1): ").strip()
            copies = int(copies_input) if copies_input.isdigit() else 1
            lib.add_book(isbn, title, author, copies)

        elif choice == "2":
            member_id = input("Member ID: ").strip()
            name = input("Name: ").strip()
            email = input("Email (optional): ").strip()
            lib.add_member(member_id, name, email)

        elif choice == "3":
            isbn = input("ISBN to issue: ").strip()
            member_id = input("Member ID: ").strip()
            lib.issue_book(isbn, member_id)

        elif choice == "4":
            isbn = input("ISBN being returned: ").strip()
            member_id = input("Member ID: ").strip()
            lib.return_book(isbn, member_id)

        elif choice == "5":
            keyword = input("Search title/author/isbn: ").strip()
            lib.search_book(keyword)

        elif choice == "6":
            lib.list_all_books()

        elif choice == "7":
            lib.list_all_members()

        elif choice == "8":
            print("Closing up. See ya!")
            lib.close()
            break

        else:
            print("That's not a valid option, try again.")


if __name__ == "__main__":
    main()