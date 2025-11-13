import os
def to_do_list():
    tasks = []
    os.system("cls" if os.name=="nt" else "clear")
    while True:
        print("1.Add Task\n2.Remove Task\n3.Update Task\n4.Show Tasks\n5.Quit")
        choice = input("Enter your choice: ")
        match choice:
            case "1":
                task = input("Enter Task: ")
                tasks.append(task)
                print(f"Task {task} added!")
            case "2":
                task = input("Enter task to remove: ")
                if task in tasks:
                    tasks.remove(task)
                    print(f"Task {task} Removed!")
                else:
                    print(f"Task not found!")
            case "3":
                old_task = input("Enter task to update: ")
                if old_task in tasks:
                    new_task = input("Enter new task: ")
                    index = tasks.index(old_task)
                    tasks[index] = new_task
                    print(f"Task updated from {old_task} to {new_task}")
                else:
                    print(f"Task not found!")
            case "4":
                print(tasks)
            case "5":
                break


to_do_list()
        

