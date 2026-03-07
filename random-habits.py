import os

def main():
   habits = []
habit_status = {}

if os.path.exists("habits.txt"):
    with open("habits.txt", "r") as f:
        for line in f:
            line = line.strip()
            if "|" in line:
                habit, status = line.split("|")
                habit.append(habit)
                habit_status[habit] = (status == "1")
            else:
                # old format support
                habit.append(line)
                habit_status[line] = False


    print("Welcome to your habits generator")
    print("1. View Habits")
    print("2. Add a new habit")
    print("3. Exit program")
    print("Mark habits as done today")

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
                with open("habits.txt", "w") as f:
                    for habit in habits:
                        status = "1" if habit_status[habit] else "0"
                        f.write(f"{habit}|{status}\n")

                break

            case "4":
                if not habits:
                    print("You have no habits to mark as done")
                else:
                    for index, habit in enumerate(habits, start=1):
                        print(f"{index}. {habit} - {'Done' if habit_status[habit] else 'Not Done'}")
                    habit_number = input("Enter the numbers of the habit you completed today: ")
                    done_numbers = habit_number.split(",")
                    for habit_number in done_numbers:
                        if habit_number.isdigit():
                            habit_index = int(habit_number) - 1
                        if 0 <= habit_index < len(habits):
                            habit_status[habits[habit_index]] = True
                            print(f"Marked '{habits[habit_index]}' as done today!")
                        else:
                            print("Invalid habit number. Try again.")
                    else:
                        print("Please enter a valid number.")
            case _:
                print("Invalid Input. Try again")
main()