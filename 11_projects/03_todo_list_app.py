# 🧠 Simple To-Do List App (Beginner Friendly)
# This app saves and loads your tasks from a file (tasks.txt)

# Function to show all tasks
def show_tasks():
    try:
        # Open file in read mode
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()

            # If no tasks found
            if not tasks:
                print("📭 No tasks found.")
            else:
                print("\nYour Tasks:")
                for i, t in enumerate(tasks, 1):
                    print(f"{i}. {t.strip()}")  # show each task with number
    except FileNotFoundError:
        print("📭 No task file found yet. Add a task first!")

# Function to add a new task
def add_task():
    task = input("Enter new task: ")
    with open("tasks.txt", "a") as f:   # open file in append mode
        f.write(task + "\n")
    print("✅ Task added successfully!")

# Function to delete a task
def delete_task():
    show_tasks()  # show tasks first
    try:
        num = int(input("Enter task number to delete: "))
        with open("tasks.txt", "r") as f:
            tasks = f.readlines()

        # Check if number is valid
        if 0 < num <= len(tasks):
            del tasks[num - 1]
            with open("tasks.txt", "w") as f:
                f.writelines(tasks)
            print("🗑️ Task deleted!")
        else:
            print("⚠️ Invalid task number!")
    except ValueError:
        print("⚠️ Please enter a valid number!")

# Main program loop
while True:
    print("\n=== 📝 To-Do List Menu ===")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose (1-4): ")

    if choice == '1':
        show_tasks()
    elif choice == '2':
        add_task()
    elif choice == '3':
        delete_task()
    elif choice == '4':
        print("👋 Exiting... Have a productive day!")
        break
    else:
        print("⚠️ Invalid choice! Please select between 1-4.")



# 🧩 How it works

# 1. tasks.txt is created automatically when you add your first task.

# 2. Each task is saved in the file — even after you close the program.

# 3. You can delete tasks by entering their number.