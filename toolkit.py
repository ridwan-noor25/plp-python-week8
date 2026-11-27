
def todo_list():
    # Allows users to add, view and remove tasks.
    tasks = []

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task '{task}' added successfully!")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    task_number = int(input("Enter the task number to remove: "))

                    if 1 <= task_number <= len(tasks):
                        removed = tasks.pop(task_number - 1)
                        print(f"Task '{removed}' removed successfully!")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")


def calculator():
    # Performs basic arithmetic calculations.
    print("\n--- SIMPLE CALCULATOR ---")

    try:
        first_number = float(input("Enter the first number: "))
        operator = input("Enter an operation (+, -, *, /): ")
        second_number = float(input("Enter the second number: "))

        if operator == "+":
            result = first_number + second_number
        elif operator == "-":
            result = first_number - second_number
        elif operator == "*":
            result = first_number * second_number
        elif operator == "/":
            if second_number == 0:
                print("Cannot divide by zero.")
                return
            result = first_number / second_number
        else:
            print("Invalid operator.")
            return

        print(f"Result: {result}")

    except ValueError:
        print("Please enter valid numbers.")


def multiplication_table():
    # Displays the multiplication table of a chosen number.
    print("\n--- MULTIPLICATION TABLE ---")

    try:
        number = int(input("Enter a number: "))

        for i in range(1, 13):
            print(f"{number} x {i} = {number * i}")

    except ValueError:
        print("Please enter a whole number.")


print("Welcome to My Personal Mini-Toolkit!")

while True:
    print("\n========== MAIN MENU ==========")
    print("1. To-Do List")
    print("2. Simple Calculator")
    print("3. Multiplication Table")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        todo_list()
    elif choice == "2":
        calculator()
    elif choice == "3":
        multiplication_table()
    elif choice == "4":
        print("Thank you for using My Personal Mini-Toolkit. Goodbye!")
        break
    else:
        print("Invalid choice. Please select an option from 1 to 4.")
