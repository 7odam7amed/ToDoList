tasks = []

def show_menu():
    print("\n----- TO DO LIST -----")
    print("1. Add new task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your Choice: ")

    if choice == "1":
        task = input("Write the task: ")
        tasks.append(task)
        print("Task Added!")

    elif choice == "2":
        for i, name in enumerate(tasks, start = 1):
            print(i, name)

    elif choice == "3":
        remove = int(input("Enter task number: "))
        tasks.pop(remove - 1)
        print("Task removed!")

    elif choice == "4":
        print("Good Bye!")
        break

    else:
        print("Invalid Choice, Try again!")