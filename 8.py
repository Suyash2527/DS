# Function to perform Bubble Sort
def bubble_sort(salaries):
    n = len(salaries)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if salaries[j] > salaries[j + 1]:
                # Swap if the current salary is greater than the next one
                salaries[j], salaries[j + 1] = salaries[j + 1], salaries[j]

# Function to display top 5 highest salaries
def display_top_five(salaries):
    print("\nTop 5 Highest Salaries:")
    # If fewer than 5 employees, show all
    top_five = salaries[-5:] if len(salaries) >= 5 else salaries
    # Reverse to show from highest to lowest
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

# Step 3: Sort salaries using Bubble Sort
bubble_sort(salaries)

# Step 4: Display sorted salaries
print("\nSalaries in Ascending Order:")
for s in salaries:
    print(f"{s:.2f}")

# Step 5: Display top 5 highest salaries
display_top_five(salaries)
