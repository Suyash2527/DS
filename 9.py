# Function to perform Selection Sort
def selection_sort(percentages):
    n = len(percentages)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if percentages[j] < percentages[min_index]:
                min_index = j
        # Swap the found minimum element with the first element
        percentages[i], percentages[min_index] = percentages[min_index], percentages[i]

# Function to display top 5 scores
def display_top_five(percentages):
    print("\nTop 5 Scores:")
    # If fewer than 5 students, show all
    top_five = percentages[-5:] if len(percentages) >= 5 else percentages
    # Reverse to show from highest to lowest
    for score in reversed(top_five):
        print(f"{score:.2f}%")

# Main Program
percentages = []

# Step 1: Input number of students
n = int(input("Enter number of students: "))

# Step 2: Input percentages
for i in range(n):
    per = float(input(f"Enter percentage of student {i + 1}: "))
    percentages.append(per)

# Step 3: Sort percentages using Selection Sort
selection_sort(percentages)

# Step 4: Display sorted percentages
print("\nPercentages in Ascending Order:")
for p in percentages:
    print(f"{p:.2f}%")

# Step 5: Display top 5 highest scores
display_top_five(percentages)
