# expense-cli

A command-line expense tracker written in Python. You add expenses, list them, and see the total for any category. Your data is saved in a file, so it is still there the next time you run it.

## What you need

- Python 3
- Git (to download the project)

## How to run

```
git clone https://github.com/Rehan-create/expense-cli.git
cd expense-cli
python main.py
```

On some computers the command is `python3 main.py`.

## How to use it

The program shows this menu:

```
1) Add expense
2) List expenses
3) Total per category
4) Quit
```

- **1** asks for an amount, a category, a date (type it like 2026-12-08) and a note. Then it saves the expense.
- **2** shows all your expenses. If there are none, it says "No expenses yet".
- **3** asks for a category and shows the total amount spent in it. Typing `food` and `Food` gives the same result.
- **4** closes the program.

Your expenses are saved in a file called `expenses.csv`, in the folder where you run the program.

## Run the tests

```
pip install pytest
pytest
```

## Built with

Python, the built-in `csv` module, and pytest.
