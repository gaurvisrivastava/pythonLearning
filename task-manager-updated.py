import json
import os

FileNAME = 'tasks.json'

def load_tasks():
    if os.path.exists(FileNAME):
        try:
            with open(FileNAME,"r") as file:
                return json.load(file)
        except:
            return[]
    return[]

def save_tasks(tasks):
    with open(FileNAME,'w') as file:
        json.dump(tasks,file)


tasks = load_tasks()

def show_task():
    if not tasks:
        print("No taks added yet.")
        return
    for i, task in enumerate(tasks):
        status = "Done" if task ["done"] else "Not Done"
        print(f"{i+1}.{task['name']} - {status}")

def add_tasks():
    name = input("Enter name of task:")
    tasks.append({"name":name,"done":False})
    save_tasks(tasks)
    print(f"Task {name} added successfully")

def mark_done():
    show_task()
    num = int(input("Enter task number to mark it done."))
    print(num)
    if num >=1 and num <=len(tasks):
        tasks[num-1]["done"] = True
        save_tasks(tasks)
        print(f"Task {tasks[num-1]['name']} marked done successfully")
    else:
        print("Invalid input")


def delete_task():
    show_task()
    num = int (input("Enter task number to delete:"))
    if num >=1 and num <=len(tasks):
        task_name = tasks[num-1]['name']
        del tasks[num-1]
        save_tasks(tasks)
        print(f"Task {task_name} deleted successfully")
    else:
        print("Invalid input")

def main():
    while True:
        print("\nTask Manager")
        print("1. Shaw taska")
        print("2. Add task")
        print("3. Mark task done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Enter your choice:")
        if choice == "1":
            show_task()
        elif choice == "2":
            add_tasks()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Exiting Task Manager.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()