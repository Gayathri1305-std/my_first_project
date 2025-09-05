# todo.py - Simple To-Do List App

tasks = []

while True:
    print("\n📌 To-Do List:")
    if tasks:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    else:
        print("No tasks yet!")

    print("\nOptions: add / remove / quit")
    choice = input("Enter choice: ").strip().lower()

    if choice == "add":
        task = input("Enter task: ")
        tasks.append(task)
    elif choice == "remove":
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
        else:
            print("Invalid number!")
    elif choice == "quit":
        print("Goodbye 👋")
        break
    else:
        print("Invalid choice!")
