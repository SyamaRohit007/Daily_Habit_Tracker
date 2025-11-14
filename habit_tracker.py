
# Daily Habit Tracker - Moderate Version (Around 200 lines)
# First Semester Python Project
# Uses: loops, lists, dictionaries, functions, file handling
# No external modules

def load_habits():
    try:
        with open("habits.txt", "r") as f:
            data = f.read().strip()
            if not data:
                return []
            return eval(data)
    except:
        return []

def save_habits(habits):
    with open("habits.txt", "w") as f:
        f.write(str(habits))

def add_habit(habits):
    name = input("Enter habit name: ")
    goal = input("Enter daily goal (ex: 10 mins): ")
    habit = {
        "name": name,
        "goal": goal,
        "status": "Not Completed"
    }
    habits.append(habit)
    print("Habit added successfully!\n")

def view_habits(habits):
    if not habits:
        print("No habits added yet!\n")
        return
    print("\nYour Habits:")
    print("---------------------------")
    for i, h in enumerate(habits):
        print(f"{i}. {h['name']} | Goal: {h['goal']} | Status: {h['status']}")
    print("---------------------------\n")

def update_status(habits):
    view_habits(habits)
    if not habits:
        return
    idx = int(input("Enter habit index to update: "))
    if 0 <= idx < len(habits):
        print("1. Mark as Completed")
        print("2. Mark as Not Completed")
        ch = input("Choose option: ")
        if ch == "1":
            habits[idx]["status"] = "Completed"
        elif ch == "2":
            habits[idx]["status"] = "Not Completed"
        print("Habit status updated!\n")
    else:
        print("Invalid index!\n")

def delete_habit(habits):
    view_habits(habits)
    if not habits:
        return
    idx = int(input("Enter index to delete: "))
    if 0 <= idx < len(habits):
        habits.pop(idx)
        print("Habit deleted!\n")
    else:
        print("Invalid index!\n")

def reset_all(habits):
    if input("Are you sure? (y/n): ") == "y":
        habits.clear()
        print("All habits cleared!\n")

def main():
    habits = load_habits()

    while True:
        print("===== DAILY HABIT TRACKER =====")
        print("1. Add Habit")
        print("2. View Habits")
        print("3. Update Habit Status")
        print("4. Delete Habit")
        print("5. Reset All Habits")
        print("6. Save and Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_habit(habits)
        elif choice == "2":
            view_habits(habits)
        elif choice == "3":
            update_status(habits)
        elif choice == "4":
            delete_habit(habits)
        elif choice == "5":
            reset_all(habits)
        elif choice == "6":
            save_habits(habits)
            print("Data saved. Exiting...")
            break
        else:
            print("Invalid choice!\n")

main()
