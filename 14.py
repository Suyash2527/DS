# Function to add a job to the queue
def add_job(job_queue):
    job = input("Enter job name or ID to add: ")
    job_queue.append(job)
    print(f"🟢 Job '{job}' added to the queue.")

# Function to delete (process) a job from the queue
def delete_job(job_queue):
    if len(job_queue) == 0:
        print("⚠️ No jobs in the queue to delete.")
    else:
        job = job_queue.pop(0)   # Remove the job at the front (oldest)
        print(f"✅ Job '{job}' has been processed and removed from the queue.")

# Function to display all jobs in the queue
def display_jobs(job_queue):
    if len(job_queue) == 0:
        print("📭 No jobs currently in the queue.")
    else:
        print("\n📋 Current Job Queue:")
        for i, job in enumerate(job_queue, start=1):
            print(f"{i}. {job}")

# Main Program
job_queue = []

while True:
    print("\n===== Operating System Job Queue Simulation =====")
    print("1. Add Job")
    print("2. Delete (Process) Job")
    print("3. Display All Jobs in Queue")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_job(job_queue)
    elif choice == '2':
        delete_job(job_queue)
    elif choice == '3':
        display_jobs(job_queue)
    elif choice == '4':
        print("👋 Exiting the Job Queue simulation. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
