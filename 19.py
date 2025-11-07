# Define a Node class for the BST
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Class for Binary Search Tree
class BST:
    def __init__(self):
        self.root = None

    # Insertion
    def insert(self, root, key):
        if root is None:
            return Node(key)
        elif key < root.data:
            root.left = self.insert(root.left, key)
        elif key > root.data:
            root.right = self.insert(root.right, key)
        else:
            print("⚠️ Duplicate keys not allowed in BST.")
        return root

    # Searching a key
    def search(self, root, key):
        if root is None:
            print(f"❌ Key {key} not found in BST.")
            return None
        if root.data == key:
            print(f"✅ Key {key} found in BST.")
            return root
        elif key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    # Find the node with minimum value (used in deletion)
    def minValueNode(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # Deletion
    def delete(self, root, key):
        if root is None:
            print(f"⚠️ Key {key} not found in BST.")
            return root

        # Traverse to find the node
        if key < root.data:
            root.left = self.delete(root.left, key)
        elif key > root.data:
            root.right = self.delete(root.right, key)
        else:
            # Node found
            print(f"🗑️ Deleting key {key}...")
            # Case 1: No child
            if root.left is None and root.right is None:
                root = None
            # Case 2: One child
            elif root.left is None:
                root = root.right
            elif root.right is None:
                root = root.left
            # Case 3: Two children
            else:
                temp = self.minValueNode(root.right)
                root.data = temp.data
                root.right = self.delete(root.right, temp.data)
        return root

    # Display (Inorder Traversal - sorted order)
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

# ---------------- MAIN PROGRAM ----------------
bst = BST()
root = None

while True:
    print("\n===== Binary Search Tree Menu =====")
    print("1. Insert a Node")
    print("2. Delete a Node")
    print("3. Search a Node")
    print("4. Display (Inorder Traversal)")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        key = int(input("Enter value to insert: "))
        root = bst.insert(root, key)

    elif choice == '2':
        key = int(input("Enter value to delete: "))
        root = bst.delete(root, key)

    elif choice == '3':
        key = int(input("Enter value to search: "))
        bst.search(root, key)

    elif choice == '4':
        if root is None:
            print("🌳 BST is empty.")
        else:
            print("\nInorder Traversal (Sorted Order): ", end="")
            bst.inorder(root)
            print()

    elif choice == '5':
        print("👋 Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")
