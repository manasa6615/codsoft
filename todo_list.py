tasks = []

def show_menu():
    print("\n1. Add Task\n2. View Tasks\n3. Remove Task\n4. Exit")

while True:
    show_menu()
    choice = input("Choose an option: ")
    
    if choice == '1':
        task = input("Enter the task: ")
        tasks.append(task)
        print("Task added!")
    elif choice == '2':
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, 1):
            print(f"{index}. {task}")
    elif choice == '3':
        index = int(input("Enter task number to remove: ")) - 1
        if 0 <= index < len(tasks):
            tasks.pop(index)
            print("Task removed.")
    elif choice == '4':
        print("Exiting...")
        break