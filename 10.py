# Function to perform Bubble Sort
def bubble_sort(percentages):
    n = len(percentages)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if percentages[j] > percentages[j + 1]:
                # Swap if current element is greater than next element
                percentages[j], percentages[j + 1] = percentages[j + 1], percentages[j]

# Function to display top 5 scores
def display_top_five(percentages):
    print("\nTop 5 Scores:")
    # If there are fewer than 5 students, show all
    top_five = percentages[-5:] if len(percentages) >= 5 else percentages
    # Reverse to display highest first
    for score in reversed(top_five):
        print(f"{score:.2f}%")

# Main Program
percentages = []

# Step 1: Input number of students
n = int(input("Enter number of students: "))

# Step 2: Input student percentages
for i in range(n):
    per = float(input(f"Enter percentage of student {i + 1}: "))
    percentages.append(per)

# Step 3: Sort percentages using Bubble Sort
bubble_sort(percentages)

# Step 4: Display sorted percentages
print("\nPercentages in Ascending Order:")
for p in percentages:
    print(f"{p:.2f}%")

# Step 5: Display top 5 scores
display_top_five(percentages)
