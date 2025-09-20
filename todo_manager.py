# todo_manager.py
tasks = []

print("Welcome to the To-Do List Manager")

while True:
    print("\nChoose an option")
    print("1. Add Task")
    print("2. View Task")
    print("3. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added!")
        
    elif choice == "2":
        print("\nYour task:")
        for i,task in enumerate(task,1):
            print(f"{i}.{task}")
            
    elif choice  == "3":
        print("Goodbye")
        break
    
    else:
        print("Invalid choice. Try again.")  