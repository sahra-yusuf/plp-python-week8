"""
toolkit.py
Personal Mini-Toolkit — Final Project

Four tools:
    1. Notes
    2. To-Do List
    3. Calculator
    4. Number Stats

Runs until the user chooses to quit.

Skills covered:
    - variables, input/output
    - if / elif / else
    - while loops
    - lists that change while the program runs
    - f-strings for friendly messages
"""

# -----------------------------------------------------------------
# Shared data that lives for the whole run of the program
# -----------------------------------------------------------------
notes = []          # list of strings, one per note
todos = []          # list of dicts: {"text": str, "done": bool}


# -----------------------------------------------------------------
# Tool 1 — Notes
# Add short notes, list them all, or clear them.
# (uses: loop, conditionals, changing list, f-strings)
# -----------------------------------------------------------------
def notes_tool():
    """Add, list, and clear notes until the user goes back."""
    print("\n--- Notes ---")
    while True:
        print("  a) Add note")
        print("  b) List notes")
        print("  c) Clear all notes")
        print("  d) Back to main menu")
        choice = input("Choose a-d: ").strip().lower()

        if choice == "a":
            text = input("  Enter note: ").strip()
            if text:
                notes.append(text)
                print(f"  Added. You now have {len(notes)} note(s).")
            else:
                print("  Empty note ignored.")

        elif choice == "b":
            if not notes:
                print("  No notes yet.")
            else:
                print("  Your notes:")
                for i, note in enumerate(notes, start=1):
                    print(f"    {i}. {note}")

        elif choice == "c":
            if notes:
                notes.clear()
                print("  All notes cleared.")
            else:
                print("  There were no notes to clear.")

        elif choice == "d":
            return

        else:
            print("  Please choose a, b, c, or d.")


# -----------------------------------------------------------------
# Tool 2 — To-Do List
# Add tasks, mark them done, remove them, and list them with [ ] / [x].
# (uses: loop, conditionals, changing list, f-strings)
# -----------------------------------------------------------------
def todo_tool():
    """Add tasks, mark them done, remove them, and show them."""
    print("\n--- To-Do List ---")
    while True:
        print("  a) Add task")
        print("  b) Mark task done")
        print("  c) Remove task")
        print("  d) Show all tasks")
        print("  e) Back to main menu")
        choice = input("Choose a-e: ").strip().lower()

        if choice == "a":
            text = input("  Enter task: ").strip()
            if text:
                todos.append({"text": text, "done": False})
                print(f"  Added. You now have {len(todos)} task(s).")
            else:
                print("  Empty task ignored.")

        elif choice == "b":
            _show_todos()
            if not todos:
                continue
            number = _pick_task_number("  Number to mark done: ")
            if number is None:
                continue
            todos[number - 1]["done"] = True
            print(f"  Marked task {number} as done.")

        elif choice == "c":
            _show_todos()
            if not todos:
                continue
            number = _pick_task_number("  Number to remove: ")
            if number is None:
                continue
            removed = todos.pop(number - 1)
            print(f"  Removed: {removed['text']}")

        elif choice == "d":
            _show_todos()

        elif choice == "e":
            return

        else:
            print("  Please choose a, b, c, d, or e.")


def _show_todos():
    """Helper: print the current tasks with [ ] / [x] marks."""
    if not todos:
        print("  No tasks yet.")
        return
    print("  Your tasks:")
    for i, task in enumerate(todos, start=1):
        mark = "x" if task["done"] else " "
        print(f"    {i}. [{mark}] {task['text']}")


def _pick_task_number(prompt):
    """Helper: read a valid task number, or return None on bad input."""
    text = input(prompt).strip()
    if not text.isdigit():
        print("  Please enter a task number.")
        return None
    number = int(text)
    if number < 1 or number > len(todos):
        print(f"  Please choose a number between 1 and {len(todos)}.")
        return None
    return number


# -----------------------------------------------------------------
# Tool 3 — Calculator
# Ask for two numbers and an operator, then print the result.
# (uses: conditionals, f-strings)
# -----------------------------------------------------------------
def calculator_tool():
    """Read two numbers and an operator, then print the result."""
    print("\n--- Calculator ---")
    try:
        a = float(input("  First number : "))
        b = float(input("  Second number: "))
    except ValueError:
        print("  That wasn't a number — returning to the menu.")
        return

    op = input("  Operation (+ - * /): ").strip()

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("  Cannot divide by zero.")
            return
        result = a / b
    else:
        print("  Unknown operation — returning to the menu.")
        return

    print(f"  Result: {result}")


# -----------------------------------------------------------------
# Tool 4 — Number Stats
# Collect numbers until a blank line, then report count/sum/avg/min/max.
# (uses: loop, conditionals, changing list, f-strings)
# -----------------------------------------------------------------
def stats_tool():
    """Read numbers until a blank line, then print summary statistics."""
    print("\n--- Number Stats ---")
    print("  Type numbers one per line. Press Enter on a blank line to finish.")

    numbers = []
    while True:
        text = input("  Number (blank to finish): ").strip()
        if text == "":
            break
        try:
            numbers.append(float(text))
        except ValueError:
            print("  Not a number — ignored.")

    if not numbers:
        print("  No numbers entered.")
        return

    total = sum(numbers)
    average = total / len(numbers)

    print("  ---- Results ----")
    print(f"  Count  : {len(numbers)}")
    print(f"  Sum    : {total}")
    print(f"  Average: {average:.2f}")
    print(f"  Min    : {min(numbers)}")
    print(f"  Max    : {max(numbers)}")


# -----------------------------------------------------------------
# Menu and program loop
# Show the menu after every tool, until the user quits.
# -----------------------------------------------------------------
def show_main_menu():
    """Print the main menu."""
    print("\n================================")
    print("     PERSONAL MINI-TOOLKIT")
    print("================================")
    print("  1. Notes")
    print("  2. To-Do List")
    print("  3. Calculator")
    print("  4. Number Stats")
    print("  q. Quit")


def main():
    """Show the menu until the user chooses to quit."""
    print("Welcome to your Personal Mini-Toolkit!")
    print("Pick a tool from the menu below, or q to quit at any time.")

    while True:
        show_main_menu()
        choice = input("Choose a tool: ").strip().lower()

        if choice == "1":
            notes_tool()
        elif choice == "2":
            todo_tool()
        elif choice == "3":
            calculator_tool()
        elif choice == "4":
            stats_tool()
        elif choice == "q":
            print("Goodbye — thanks for using your toolkit!")
            break
        else:
            print("Please choose 1-4, or q to quit.")


if __name__ == "__main__":
    main()
