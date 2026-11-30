print("==============================")
print("    STUDENT EXPENSE TRACKER")
print("==============================")

print("1. Add Expense")
print("2. View Expenses")
print("3. Show Total Spending")
print("4. Exit")

choice = input("Choose an option: ")

if choice == "1":

    amount = float(input("Enter expense amount: "))

    if amount < 100:
        expense_type = "Small expense"

    elif amount >= 500:
        expense_type = "High expense"

    else:
        expense_type = "Medium expense"

    print("\nExpense added!")
    print("Amount: ₹", amount)
    print("Expense type:", expense_type)

elif choice == "2":
    print("View Expenses selected")

elif choice == "3":
    print("Show Total Spending selected")

elif choice == "4":
    print("Exiting program")

else:
    print("Invalid option")
