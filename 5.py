# Function to perform Linear Search
def linear_search(roll_numbers, key):
    for i in range(len(roll_numbers)):
        if roll_numbers[i] == key:
            print(f"✅ Student with roll number {key} attended the training program.")
            return
    print(f"❌ Student with roll number {key} did NOT attend the training program.")

# Main Program
roll_numbers = []

# Step 1: Input number of students
n = int(input("Enter number of students who attended the training program: "))

# Step 2: Input roll numbers
print("Enter roll numbers of students (in random order):")
for i in range(n):
    r = int(input(f"Enter roll number of student {i+1}: "))
    roll_numbers.append(r)

# Step 3: Input roll number to search
key = int(input("\nEnter roll number to search: "))

# Step 4: Call the search function
linear_search(roll_numbers, key)
