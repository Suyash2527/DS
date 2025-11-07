# Function to display the current state of the document
def display_document(undo_stack):
    if undo_stack:
        print("\n📄 Current Document State:")
        print(undo_stack[-1])  # Top of undo stack shows current text
    else:
        print("\n📄 Document is empty.")

# Function to make a change
def make_change(undo_stack, redo_stack):
    new_text = input("Enter new document text: ")
    undo_stack.append(new_text)
    redo_stack.clear()  # Clear redo history after a new change
    print("✅ Change saved.")

# Function to undo the last change
def undo_action(undo_stack, redo_stack):
    if len(undo_stack) > 1:
        # Move current state to redo stack
        redo_stack.append(undo_stack.pop())
        print("↩️ Undo successful.")
    else:
        print("⚠️ Nothing to undo!")

# Function to redo the last undone change
def redo_action(undo_stack, redo_stack):
    if redo_stack:
        # Move last undone change back to undo stack
        undo_stack.append(redo_stack.pop())
        print("↪️ Redo successful.")
    else:
        print("⚠️ Nothing to redo!")

# Main Program
undo_stack = []   # Stack for document states
redo_stack = []   # Stack for undone states

# Start with an empty document
undo_stack.append("")

while True:
    print("\n===== Text Editor Menu =====")
    print("1. Make a Change")
    print("2. Undo Last Action")
    print("3. Redo Last Action")
    print("4. Display Document State")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        make_change(undo_stack, redo_stack)
    elif choice == '2':
        undo_action(undo_stack, redo_stack)
    elif choice == '3':
        redo_action(undo_stack, redo_stack)
    elif choice == '4':
        display_document(undo_stack)
    elif choice == '5':
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
