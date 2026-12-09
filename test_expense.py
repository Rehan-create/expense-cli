from exp import Expense , total_expenses
def test_expense_stores_amount():
    expense = Expense(150, "Food", "2026-12-08", "Lunch")
    assert expense.amount == 150

def test_expense_stores_category():
    expense = Expense(150, "Food", "2026-12-08", "Lunch")
    assert expense.category == "Food"

def test_expense_repr():
    expense = Expense(150, "Food", "2026-12-08", "Lunch")
    assert repr(expense) == 'expense(150, "Food", "2026-12-08", "Lunch")'

def test_total_expense():
    a = Expense(140, "Food","2026-12-08", "lunch" )
    b = Expense(200, "Food","2026-12-08", "lunch" )
    c = Expense(150, "Food","2026-12-08", "lunch" )
    d = [a,b,c]
    assert total_expenses(d)==490

def test_empty_list():
   assert total_expenses([])== 0
