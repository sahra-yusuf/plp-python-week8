# Personal Mini-Toolkit (PLP Python Week 8 — Final Project)

A menu-driven Python program that offers four small tools in one place:
Notes, a To-Do List, a Calculator, and a Number Stats summary. The
program keeps running until the user chooses to quit.

## What it does

The toolkit opens with a numbered menu. Choosing a number runs that tool
and then returns to the menu, so you can use several tools in one
session. Notes and tasks stay in memory while the program runs, so you
can add, view, and remove them freely. Choosing `q` exits with a
friendly goodbye message.

- **1. Notes** — add, list, and clear short notes.
- **2. To-Do List** — add tasks, mark them done, remove them, and see
  them with `[ ]` / `[x]` marks.
- **3. Calculator** — enter two numbers and an operator (`+ - * /`) and
  see the result. Handles non-numbers and divide-by-zero without
  crashing.
- **4. Number Stats** — enter numbers one per line until a blank line,
  then see count, sum, average, min, and max.

## How to run it

1. Make sure Python 3 is installed.
2. Open a terminal in the folder that contains `toolkit.py`.
3. Run:

   ```bash
   python toolkit.py
