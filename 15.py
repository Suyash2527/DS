# Hash table implementation with chaining
TABLE_SIZE = 10  # Fixed hash table size

# Initialize hash table (list of empty lists)
hash_table = [[] for _ in range(TABLE_SIZE)]

# Hash function using division method
def hash_function(key):
    return key % TABLE_SIZE

# Insert operation
def insert(key, value):
    index = hash_function(key)
    # Check if key already exists (update if found)
    for pair in hash_table[index]:
        if pair[0] == key:
            pair[1] = value
            print(f"🔁 Key {key} updated with new value '{value}'.")
            return
    # If key not found, append new key-value pair
    hash_table[index].append([key, value])
    print(f"✅ Key {key} with value '{value}' inserted at index {index}.")

# Search operation
def search(key):
    index = hash_function(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            print(f"🔍 Key {key} found at index {index} with value '{pair[1]}'.")
            return
    print(f"❌ Key {key} not found in the hash table.")

# Delete operation
def delete(key):
    index = hash_function(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            hash_table[index].remove(pair)
            print(f"🗑️ Key {key} deleted from index {index}.")
            return
    print(f"⚠️ Key {key} not found. Cannot delete.")

# Display the hash table
def display():
    print("\n📘 Current State of Hash Table:")
    for i in range(TABLE_SIZE):
        print(f"Index {i}: {hash_table[i]}")

# Main Program
while True:
    print("\n===== Hash Table Menu =====")
    print("1. Insert Key-Value Pair")
    print("2. Search by Key")
    print("3. Delete Key")
    print("4. Display Hash Table")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        key = int(input("Enter key (integer): "))
        value = input("Enter value: ")
        insert(key, value)
    elif choice == '2':
        key = int(input("Enter key to search: "))
        search(key)
    elif choice == '3':
        key = int(input("Enter key to delete: "))
        delete(key)
    elif choice == '4':
        display()
    elif choice == '5':
        print("👋 Exiting Hash Table program. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
  
