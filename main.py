# Simple To-Do List App

def show_menu():
  print("\n--- To-Do List App ---")
  print("1. View tasks")
  print("2. Add task")
  print("3. Remove task")
  print("4. Exit")

def view_tasks(tasks):
  if not tasks:
    print("\nNo tasks yet!")
  else:
    print("\nYour tasks:")
  for i, task in enumerate(tasks, 1):
    print(f"{i}. {task}")

def add_task(tasks):
    print("Enter new tasks (separate multiple tasks with a comma):")
    entries = input("> ")
    new_tasks = [task.strip() for task in entries.split(",") if task.strip()]
    added_count = 0
    for task in new_tasks:
        if task in tasks:
            print(f"Task '{task}' already exists, skipping.")
        else:
            tasks.append(task)
            added_count += 1
    print(f"{added_count} new task(s) added!")


def remove_task(tasks):
    view_tasks(tasks)
    if tasks:
        print("Enter the numbers of the tasks to remove (comma-separated):")
        entries = input("> ")
        try:
            # Convert input to a list of integers
            numbers = [int(num.strip()) for num in entries.split(",") if num.strip()]
            # Sort in reverse so we remove higher indices first
            numbers = sorted(set(numbers), reverse=True)
            removed_count = 0
            for num in numbers:
                if 1 <= num <= len(tasks):
                    removed = tasks.pop(num - 1)
                    print(f"Task '{removed}' removed!")
                    removed_count += 1
                else:
                    print(f"Invalid task number: {num}")
            if removed_count == 0:
                print("No valid tasks were removed.")
        except ValueError:
            print("Please enter valid numbers separated by commas.")


def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()