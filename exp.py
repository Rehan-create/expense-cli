class Expense:
    def __init__(self,amount,category,date,note):
        self.amount = amount
        self.category = category
        self.date = date
        self.note = note
    
    def __repr__(self):
        return f'expense({self.amount}, "{self.category}", "{self.date}", "{self.note}")'
def total_expenses(expenses):
    total = 0
    for expense in expenses:
        total += expense.amount
    return total


a = Expense(140, "Food","2026-12-08", "lunch" )
b = Expense(200, "Food","2026-12-08", "lunch" )
c = Expense(150, "Food","2026-12-08", "lunch" )
d =[a, b, c]
for i in d:
    print(i)
print(total_expenses(d))
