# Function to perform Binary Search
def binary_search(roll_numbers, key):
    low = 0
    high = len(roll_numbers) - 1

    while low <= high:
        mid = (low + high) // 2
        if roll_numbers[mid] == key:
            print(f"✅ Student with roll number {key} attended the training program.")
            return
        elif key < roll_numbers[mid]:
            high = mid - 1
        else:
            low = mid + 1

    print(f"❌ Student with roll number {key} did NOT attend the training program.")

# Main Program
roll_numbers = []

# Step 1: Input number of students
n = int(input("Enter number of students who attended the training program: "))

# Step 2: Input roll numbers (random order allowed)
print("Enter roll numbers of students (in any order):")
for i in range(n):
    r = int(input(f"Enter roll number of student {i + 1}: "))
    roll_numbers.append(r)

# Step 3: Sort the list before binary search
roll_numbers.sort()
print("\nSorted roll numbers:", roll_numbers)

# Step 4: Input roll number to search
key = int(input("\nEnter roll number to search: "))

# Step 5: Call binary search function
binary_search(roll_numbers, key)
