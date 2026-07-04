books = ["Python", "Java", "C++"]

while True:
    print("\n=== Library Management System ===")
    print("1. View Books")
    print("2. Add Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        if books:
            print("\nAvailable Books:")
            for book in books:
                print("-", book)
        else:
            print("No books available.")

    elif choice == "2":
        book = input("Enter book name: ")
        books.append(book)
        print("Book added successfully!")

    elif choice == "3":
        book = input("Enter book name to borrow: ")
        if book in books:
            books.remove(book)
            print("Book borrowed successfully!")
        else:
            print("Book not available.")

    elif choice == "4":
        book = input("Enter book name to return: ")
        books.append(book)
        print("Book returned successfully!")

    elif choice == "5":
        print("Thank you for using the Library Management System!")
        break

    else:
        print("Invalid choice. Please try again.")
