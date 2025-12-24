# Library Management System using Python
# File Handling + Menu Driven Program

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    with open("books.txt", "a") as file:
        file.write(f"{book_id},{title},{author},Available\n")

    print("✅ Book added successfully!\n")


def view_books():
    try:
        with open("books.txt", "r") as file:
            books = file.readlines()

            if not books:
                print("📂 No books available.\n")
                return

            print("\nID | Title | Author | Status")
            print("-" * 40)

            for book in books:
                print(book.replace(",", " | ").strip())
            print()

    except FileNotFoundError:
        print("📂 No records found.\n")


def issue_book():
    book_id = input("Enter Book ID to issue: ")
    updated_books = []
    found = False

    with open("books.txt", "r") as file:
        books = file.readlines()

    for book in books:
        data = book.strip().split(",")

        if data[0] == book_id and data[3] == "Available":
            data[3] = "Issued"
            found = True
            print("📘 Book issued successfully!")

        updated_books.append(",".join(data) + "\n")

    if not found:
        print("❌ Book not available or ID not found.")

    with open("books.txt", "w") as file:
        file.writelines(updated_books)


def return_book():
    book_id = input("Enter Book ID to return: ")
    updated_books = []
    found = False

    with open("books.txt", "r") as file:
        books = file.readlines()

    for book in books:
        data = book.strip().split(",")

        if data[0] == book_id and data[3] == "Issued":
            data[3] = "Available"
            found = True
            print("📗 Book returned successfully!")

        updated_books.append(",".join(data) + "\n")

    if not found:
        print("❌ Book ID not found or already available.")

    with open("books.txt", "w") as file:
        file.writelines(updated_books)


def main():
    while True:
        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("👋 Exiting system. Thank you!")
            break
        else:
            print("❌ Invalid choice. Try again.")


main()