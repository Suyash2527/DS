# Function to add a new event
def add_event(event_queue):
    event = input("Enter the event name to add: ")
    event_queue.append(event)
    print(f"✅ Event '{event}' added to the queue.")

# Function to process the next event (FIFO)
def process_event(event_queue):
    if len(event_queue) == 0:
        print("⚠️ No events to process.")
    else:
        event = event_queue.pop(0)  # Remove first event (oldest)
        print(f"⚙️ Processing event: '{event}'")

# Function to display pending events
def display_events(event_queue):
    if len(event_queue) == 0:
        print("📭 No pending events.")
    else:
        print("\n📋 Pending Events:")
        for i, e in enumerate(event_queue, start=1):
            print(f"{i}. {e}")

# Function to cancel an event
def cancel_event(event_queue):
    if len(event_queue) == 0:
        print("⚠️ No events to cancel.")
    else:
        event = input("Enter the event name to cancel: ")
        if event in event_queue:
            event_queue.remove(event)
            print(f"❌ Event '{event}' has been canceled.")
        else:
            print(f"⚠️ Event '{event}' not found in the queue.")

# Main Program
event_queue = []

while True:
    print("\n===== Real-Time Event Processing System =====")
    print("1. Add an Event")
    print("2. Process Next Event")
    print("3. Display Pending Events")
    print("4. Cancel an Event")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_event(event_queue)
    elif choice == '2':
        process_event(event_queue)
    elif choice == '3':
        display_events(event_queue)
    elif choice == '4':
        cancel_event(event_queue)
    elif choice == '5':
        print("👋 Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
