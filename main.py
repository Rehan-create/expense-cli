from exp import Expense, load_expenses, save_expenses, total_expenses, total_by_category


# load expenses from "expenses.csv" into a list called expenses
expenses = load_expenses("expenses.csv")
while True:
#     print the 4 menu lines
    print("1) Add expense")
    print("2) List expenses")
    print("3) Total per category")
    print("4) Quit")
#     ask for the choice
    choice = input("Choose: ")
#     if the choice is "4": stop the loop
    if choice == "4":
        break
#     otherwise: print "Not built yet"
    else:
        print("Not built yet")
