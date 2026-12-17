from exp import Expense, load_expenses, save_expenses, total_expenses, total_by_category



expenses = load_expenses("expenses.csv")
while True:

    print("1) Add expense")
    print("2) List expenses")
    print("3) Total per category")
    print("4) Quit")

    choice = input("Choose: ")

    if choice == "4":
        break
    elif choice == "1":
        while True:
            try:
                amt_inp = float(input("Amount: "))>0
                if amt_inp>0:
                    break
                else:
                    print("Enter value greater than 0")
            except ValueError:
                print("Invlaid Input")
        category_inp = input("category: ").strip().title()
        date_inp = input("Date: ")
        note_inp = input("note: ")
        expense = Expense( amt_inp, category_inp,  date_inp, note_inp)
        expenses.append(expense)
        save_expenses(expenses, "expenses.csv")
        print("Saved")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses yet")
        else:
            for expense in expenses:
                print(expense.amount,expense.category, expense.date, expense.note)
            
    elif choice == "3":
        ask_category = input("Which category?: ").strip().title()
        total_by_category(expenses, ask_category)
        result =  total_by_category(expenses, ask_category)
        print("Total:", result)
    # ask for a category (use .strip().title() like before)
    # call total_by_category(expenses, that category)
    # print the result

    else:
        print("Not built yet")
