# Function for Linear Search
def linear_search(account_ids, key):
    found = False
    for i in range(len(account_ids)):
        if account_ids[i] == key:
            print(f" Account ID {key} found at position {i + 1}.")
            found = True
            break
    if not found:
        print(f" Account ID {key} not found in the list.")

# Main Program
account_ids = []

# Take input from user
n = int(input("Enter number of customer account IDs: "))
for i in range(n):
    acc = int(input(f"Enter account ID {i + 1}: "))
    account_ids.append(acc)

# Search for a particular account ID
key = int(input("Enter the account ID to search: "))
linear_search(account_ids, key)
