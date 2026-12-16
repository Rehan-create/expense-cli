import csv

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

def save_expenses(expenses, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        for expense in expenses:
            writer.writerow([expense.amount, expense.category, expense.date, expense.note])


def load_expenses(filename):
    result = []
    try:
        with open(filename, "r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                expense = Expense(float(row[0]), row[1], row[2], row[3])
                result.append(expense)
    except FileNotFoundError:
        pass
    return result

def total_by_category(expenses, category):
    total = 0
    for expense in expenses:
        if expense.category ==category :
            total += expense.amount
    return total



if __name__ == "__main__":            
    a = Expense(140, "Food","2026-12-08", "lunch" )
    b = Expense(200, "Travel","2026-12-08", "lunch" )
    c = Expense(150, "Food","2026-12-08", "lunch" )
    d =[a, b, c]
    save_expenses(d, "expenses.csv")
    print(total_expenses(load_expenses("expenses.csv")))
    for i in d:
        print(i)
    print(total_expenses(d))
print(total_by_category(d, "Food"))
print(total_by_category(d, "Travel"))   
print(load_expenses("nothing.csv"))