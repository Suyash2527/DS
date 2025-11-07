# Node class to represent each tree node
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Function to check if a character is an operator
def isOperator(c):
    return c in ['+', '-', '*', '/', '^']


# Function to construct Expression Tree from Prefix Expression
def constructExpressionTree(prefix):
    stack = []

    # Process prefix from right to left
    for symbol in prefix[::-1]:
        # If operand, create node and push to stack
        if not isOperator(symbol):
            node = Node(symbol)
            stack.append(node)
        else:
            # Operator encountered → pop two nodes for its children
            node = Node(symbol)
            node.left = stack.pop()
            node.right = stack.pop()
            stack.append(node)

    # Final element in stack is the root
    return stack[-1]


# Non-recursive Postorder Traversal (using two stacks)
def postorderTraversal(root):
    if root is None:
        return

    stack1 = []
    stack2 = []

    stack1.append(root)

    while stack1:
        node = stack1.pop()
        stack2.append(node)

        if node.left:
            stack1.append(node.left)
        if node.right:
            stack1.append(node.right)

    print("\n🧮 Postorder Traversal (Non-Recursive): ", end="")
    while stack2:
        print(stack2.pop().value, end=" ")


# Function to delete the tree
def deleteTree(root):
    if root is None:
        return
    # Use postorder traversal to delete
    stack = [root]
    while stack:
        node = stack.pop()
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
        del node
    print("\n🗑️ Expression Tree deleted successfully!")


# ----------- MAIN PROGRAM -----------
prefix = input("Enter Prefix Expression (e.g., +--a*bc/def): ")

# Step 1: Construct the Expression Tree
root = constructExpressionTree(prefix)
print("✅ Expression Tree constructed successfully.")

# Step 2: Postorder Traversal (non-recursive)
postorderTraversal(root)

# Step 3: Delete the Tree
deleteTree(root)
