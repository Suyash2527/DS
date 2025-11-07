# Function to add a call to the queue
def addCall(call_queue):
    customerID = input("Enter Customer ID: ")
    callTime = input("Enter Call Time (in minutes): ")
    call = {"CustomerID": customerID, "CallTime": callTime}
    call_queue.append(call)
    print(f"📞 Call from Customer {customerID} added to the queue.")

# Function to answer (and remove) the first call
def answerCall(call_queue):
    if len(call_queue) == 0:
        print("⚠️ No calls to answer. The queue is empty.")
    else:
        call = call_queue.pop(0)
        print(f"✅ Answered call from Customer {call['CustomerID']} (Duration: {call['CallTime']} mins).")

# Function to view all pending calls in the queue
def viewQueue(call_queue):
    if len(call_queue) == 0:
        print("📭 No calls in the queue.")
    else:
        print("\n📋 Pending Calls in Queue:")
        for i, call in enumerate(call_queue, start=1):
            print(f"{i}. Customer ID: {call['CustomerID']} | Call Time: {call['CallTime']} mins")

# Function to check if the queue is empty
def isQueueEmpty(call_queue):
    if len(call_queue) == 0:
        print("✅ The call queue is empty.")
    else:
        print("❌ The call queue is NOT empty.")

# Main Program
call_queue = []

while True:
    print("\n===== Call Center Queue System =====")
    print("1. Add a Call")
    print("2. Answer Next Call")
    print("3. View All Calls in Queue")
    print("4. Check if Queue is Empty")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        addCall(call_queue)
    elif choice == '2':
        answerCall(call_queue)
    elif choice == '3':
        viewQueue(call_queue)
    elif choice == '4':
        isQueueEmpty(call_queue)
    elif choice == '5':
        print("👋 Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
