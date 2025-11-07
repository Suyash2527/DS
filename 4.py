# Function for Binary Search
def binary_search(account_ids, key):
    low = 0
    high = len(account_ids) - 1

    while low <= high:
        mid = (low + high) // 2
        if account_ids[mid] == key:
            print(f" Account ID {key} found at position {mid + 1}.")
            return
        elif account_ids[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    print(f" Account ID {key} not found in the list.")

# Main Program
account_ids = []

# Step 1: Take input from user
n = int(input("Enter number of customer account IDs: "))
for i in range(n):
    acc = int(input(f"Enter account ID {i + 1}: "))
    account_ids.append(acc)

# Step 2: Sort the list before performing binary search
account_ids.sort()
print("\nSorted Account IDs:", account_ids)

# Step 3: Search for a specific account ID
key = int(input("\nEnter the account ID to search: "))
binary_search(account_ids, key)
