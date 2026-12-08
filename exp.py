class Expense:
    def __init__(self,amount,category,date,note):
        self.amount = amount
        self.category = category
        self.date = date
        self.note = note
    
    def __repr__(self):
        return f'expense({self.amount}, "{self.category}", "{self.date}", "{self.note}")'

a = Expense(140, "Food","2026-12-08", "lunch" )
print(a)