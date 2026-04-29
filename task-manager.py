tasks = []
def show_task():
    if not tasks:
        print("No tasks to show.")
        return
    for i, task in enumerate(tasks):
        status = "Done" if task["done"] else "Not Done"
        print(f"{i+1}. {task['name']}-{status}")
    
def add_task():
    name = input("Enter name o task:")
    tasks.append({"name":"task1","done":False})
    print("task added successfully.")

def mark_done():
    show_task()
    task_num = int(input("Enter task number to mark it done"))
    if task_num >=1 and task_num <= len(tasks):
        tasks[task_num -1]["done"] = true
        print("task marked done successfuly.")
    else:
        print ("Invalid input")

def delete_task():
    show_task()
    task_num = int(input("Enter task number to delete:"))
    if task_num >=1 and task_num <= len(tasks):
        del tasks[task_num -1]
        print("task deleted successfully.")
    else:
        print("Invalid input")

def main():
    while True:
        print("\nTask Manager")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice:")
        if choice == "1":
            show_task()
        elif choice == "2":
            add_task()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Exiting Task Manager.")
            break
        else:
            print("Invalid choice. Please try again.")




