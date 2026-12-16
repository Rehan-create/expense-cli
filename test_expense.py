from exp import Expense , total_expenses, save_expenses, load_expenses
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

def test_save_and_load(tmp_path):
    filename = tmp_path / "t.csv"
    a = Expense(140, "Food", "2026-12-08", "lunch")
    b = Expense(200, "Travel", "2026-12-09", "bus")
    save_expenses([a,b], filename)
    loaded = load_expenses(filename)
    assert len(loaded) == 2
    assert loaded[0].amount == 140
    assert loaded[0].category == "Food"
    assert loaded[0].date == "2026-12-08"
    assert loaded[0].note == "lunch"
  
    assert loaded[1].amount == 200
    assert loaded[1].category == "Travel"
    assert loaded[1].date == "2026-12-09"
    assert loaded[1].note == "bus"
    