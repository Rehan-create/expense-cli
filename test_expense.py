from exp import Expense
def test_expense_stores_amount():
    expense = Expense(150, "Food", "2026-12-08", "Lunch")
    assert expense.amount == 150

def test_expense_stores_category():
    expense = Expense(150, "Food", "2026-12-08", "Lunch")
    assert expense.category == "Food"

def test_expense_repr():
    expense = Expense(150, "Food", "2026-12-08", "Lunch")
    assert repr(expense) == 'expense(150, "Food","2026-12-08", "Lunch")'