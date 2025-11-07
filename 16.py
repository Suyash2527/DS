# Hash Table Implementation using Linear Probing

TABLE_SIZE = 10  # fixed size

# Initialize hash table with None
hash_table = [None] * TABLE_SIZE

# Hash function (Division Method)
def hash_function(key):
    return key % TABLE_SIZE

# Insert key
def insert_key(key):
    index = hash_function(key)
    start_index = index  # To detect full table loop
    
    while hash_table[index] is not None and hash_table[index] != "DELETED":
        if hash_table[index] == key:
            print(f"⚠️ Key {key} already exists at index {index}.")
            return
        index = (index + 1) % TABLE_SIZE
        if index == start_index:
            print("❌ Hash table is full! Cannot insert key.")
            return
    
    hash_table[index] = key
    print(f"✅ Key {key} inserted at index {index}.")

# Search key
def search_key(key):
    index = hash_function(key)
    start_index = index
    
    while hash_table[index] is not None:
        if hash_table[index] == key:
            print(f"🔍 Key {key} found at index {index}.")
            return
        index = (index + 1) % TABLE_SIZE
        if index == start_index:
            break
    print(f"❌ Key {key} not found in hash table.")

# Delete key
def delete_key(key):
    index = hash_function(key)
    start_index = index
    
    while hash_table[index] is not None:
        if hash_table[index] == key:
            hash_table[index] = "DELETED"
            print(f"🗑️ Key {key} deleted from index {index}.")
            return
        index = (index + 1) % TABLE_SIZE
        if index == start_index:
            break
    print(f"⚠️ Key {key} not found, cannot delete.")

# Display table
def display_table():
    print("\n📋 Current Hash Table:")
    for i in range(TABLE_SIZE):
        print(f"Index {i}: {hash_table[i]}")

# Main Menu
while True:
    print("\n===== Hash Table Menu (Linear Probing) =====")
    print("1. Insert Key")
    print("2. Search Key")
    print("3. Delete Key")
    print("4. Display Table")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        key = int(input("Enter key (integer): "))
        insert_key(key)
    elif choice == '2':
        key = int(input("Enter key to search: "))
        search_key(key)
    elif choice == '3':
        key = int(input("Enter key to delete: "))
        delete_key(key)
    elif choice == '4':
        display_table()
    elif choice == '5':
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
