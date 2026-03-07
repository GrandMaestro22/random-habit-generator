# Random Habit Generator

A beginner-friendly Python command-line app that helps you build habits by storing them in a text file and letting you view or add habits anytime.

## How It Works

When you run the program, it:

1. Checks if `habits.txt` already exists.
2. Reads saved habits from the file into a Python list.
3. Shows a menu to:
   - View habits
   - Add a new habit
   - Exit the program
   - Mark Habits as "Done"
4. Saves the updated habit list back to `habits.txt` before quitting.

Because habits are saved in a file, your data stays available between runs.

## Skills Used

This project uses key beginner Python concepts:

- Variables and lists
- `if` statements and input validation
- Loops (`for`, `while`)
- Pattern matching with `match/case`
- File handling (`open`, read mode, write mode)
- Working with paths using `os.path.exists`
- String cleanup using `.strip()`

## What I Learned

This project helped me practice:

- Reading data from a text file and storing it in a list
- Writing data back to a file so it persists
- Building a menu-driven command-line app
- Validating user input and handling invalid options
- Structuring a script with a `main()` function

## Run the Project

In the project folder, run:

```bash

python random-habits.py
