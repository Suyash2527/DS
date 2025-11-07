# Function to enter book records
def enter_books():
    books = {}
    n = int(input("Enter number of books: "))
    for i in range(n):
        name = input(f"Enter name of book {i+1}: ")
        count = int(input(f"Enter number of times borrowed: "))
        books[name] = count
    return books

# Function to enter member records
def enter_members():
    members = {}
    n = int(input("Enter number of members: "))
    for i in range(n):
        name = input(f"Enter name of member {i+1}: ")
        count = int(input(f"Enter number of books borrowed: "))
        members[name] = count
    return members

# Compute average number of books borrowed by members
def average_borrowed(members):
    if len(members) == 0:
        print("No member data available!")
    else:
        total = sum(members.values())
        avg = total / len(members)
        print(f"Average books borrowed: {avg:.2f}")

# Find highest and lowest borrowed books
def highest_lowest_books(books):
    if len(books) == 0:
        print("No book data available!")
    else:
        max_book = max(books, key=books.get)
        min_book = min(books, key=books.get)
        print(f"Highest borrowed book: {max_book} ({books[max_book]} times)")
        print(f"Lowest borrowed book: {min_book} ({books[min_book]} times)")

# Count members who borrowed 0 books
def zero_borrow_members(members):
    if len(members) == 0:
        print("No member data available!")
    else:
        count = 0
        for value in members.values():
            if value == 0:
                count += 1
        print(f"Members who borrowed 0 books: {count}")

# Find the most frequent borrow count (mode)
def most_frequent_borrow(books):
    if len(books) == 0:
        print("No book data available!")
    else:
        counts = list(books.values())
        freq = {}
        for c in counts:
            freq[c] = freq.get(c, 0) + 1
        max_count = max(freq.values())
        modes = [k for k, v in freq.items() if v == max_count]
        if len(modes) == len(freq):
            print("No unique mode found!")
        else:
            print(f"Most frequent borrow count: {modes[0]}")
            print("Books with this borrow count:")
            for name, count in books.items():
                if count == modes[0]:
                    print(f" - {name}")

# Main program
books = {}
members = {}

while True:
    print("\n===== Library Menu =====")
    print("1. Enter book records")
    print("2. Enter member records")
    print("3. Average books borrowed by members")
    print("4. Highest and lowest borrowed books")
    print("5. Members who borrowed 0 books")
    print("6. Most frequently borrowed book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        books = enter_books()
    elif choice == '2':
        members = enter_members()
    elif choice == '3':
        average_borrowed(members)
    elif choice == '4':
        highest_lowest_books(books)
    elif choice == '5':
        zero_borrow_members(members)
    elif choice == '6':
        most_frequent_borrow(books)
    elif choice == '7':
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
