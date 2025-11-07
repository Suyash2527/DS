# Function to perform Selection Sort
def selection_sort(salaries):
    n = len(salaries)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if salaries[j] < salaries[min_index]:
                min_index = j
        # Swap the found minimum element with the first element
        salaries[i], salaries[min_index] = salaries[min_index], salaries[i]

# Function to display top 5 highest salaries
def display_top_five(salaries):
    print("\nTop 5 Highest Salaries:")
    # If fewer than 5 employees, show all
    top_five = salaries[-5:] if len(salaries) >= 5 else salaries
    # Reverse to show highest first
    for sal in reversed(top_five):
        print(f"{sal:.2f}")

# Main Program
salaries = []

# Step 1: Input number of employees
n = int(input("Enter number of employees: "))

# Step 2: Input salaries
for i in range(n):
    sal = float(input(f"Enter salary of employee {i + 1}: "))
    salaries.append(sal)

# Step 3: Sort salaries using Selection Sort
selection_sort(salaries)

# Step 4: Display sorted salaries
print("\nSalaries in Ascending Order:")
for s in salaries:
    print(f"{s:.2f}")

# Step 5: Display top 5 highest salaries
display_top_five(salaries)
