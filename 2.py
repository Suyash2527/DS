# Function to enter marks of N students
def enter_marks():
    marks = []
    n = int(input("Enter number of students: "))
    print("Note: Enter -1 if a student was absent.")
    for i in range(n):
        m = int(input(f"Enter marks of student {i+1}: "))
        marks.append(m)
    return marks

# Function to calculate average score (excluding absentees)
def average_score(marks):
    total = 0
    count = 0
    for m in marks:
        if m != -1:
            total += m
            count += 1
    if count == 0:
        print("No student attended the test!")
    else:
        avg = total / count
        print(f"Average score of class: {avg:.2f}")

# Function to find highest and lowest scores
def highest_lowest(marks):
    valid_marks = [m for m in marks if m != -1]
    if len(valid_marks) == 0:
        print("No valid marks available!")
    else:
        print(f"Highest score: {max(valid_marks)}")
        print(f"Lowest score: {min(valid_marks)}")

# Function to count absentees
def count_absent(marks):
    count = 0
    for m in marks:
        if m == -1:
            count += 1
    print(f"Number of students absent: {count}")

# Function to find mark with highest frequency (mode)
def highest_frequency(marks):
    valid_marks = [m for m in marks if m != -1]
    if len(valid_marks) == 0:
        print("No valid marks to calculate frequency!")
        return
    freq = {}
    for m in valid_marks:
        freq[m] = freq.get(m, 0) + 1
    max_freq = max(freq.values())
    modes = [mark for mark, count in freq.items() if count == max_freq]
    print(f"Mark(s) with highest frequency ({max_freq} times): ", end="")
    print(", ".join(map(str, modes)))

# Main program
marks = []

while True:
    print("\n===== Data Structure Marks Menu =====")
    print("1. Enter marks of students")
    print("2. Display average score of class")
    print("3. Display highest and lowest score")
    print("4. Display count of absent students")
    print("5. Display mark with highest frequency")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        marks = enter_marks()
    elif choice == '2':
        average_score(marks)
    elif choice == '3':
        highest_lowest(marks)
    elif choice == '4':
        count_absent(marks)
    elif choice == '5':
        highest_frequency(marks)
    elif choice == '6':
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")

