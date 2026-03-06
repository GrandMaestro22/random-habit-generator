import os

def main():
    habits = []

    if os.path.exists("habits.txt"):
        with open("habits.txt", "r") as f:
            for line in f:
                habit = line.strip()
                if habit:
                    habits.append(habit)

    print("Welcome to your habits generator")
    print("1. View Habits")
    print("2. Add a new habit")
    print("3. Exit program")

    choice = input("Choose an option (1-3): ")

    while True:
        match choice:
            case "1":
                if not habits:
                    print("You have no habits")
                else:
                    for index, habits in enumerate(habits, start=1):
                        print(f"{index}. {habits}")
            
            case "2":
                new_habit = input("Enter the name of the new habit: ")
                if new_habit == "":
                    print("New habit cannot be empty")
                else:
                    habits.append(new_habit)

            case "3":
                print("Saving habits and quitting...")
                with open("habits.txt", "w") as f:
                    for habit in habits:
                        f.write("habit + \n")
                break
            
            case _:
                print("Invalid Input. Try again")
main()