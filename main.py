expensesList = [] #list of expenses in form of dictionary 
print(" Welcome to Expense Tracker : ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice= int(input("Please Enter Your Choice : "))

#ADD Expense
    if(choice == 1):
        date= input("Enter the date of Expenses?: ")
        category= input("Enter category of Expenses? (Food, Travel, Makeup, Books): ")
        description= input("Enter detail of Expenses: ")
        amount= float(input("Enter the amount: "))

        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print(" \n DONE bro. Expense is added succesfully")

# 2. VIEW ALL EXPENSES 
    elif(choice == 2):
        if( len(expensesList)==0 ):
            print("No Expenses Added. Jao pehle khrcha karo. ")
        else:
           print("===== Ye y apka sara expense ======")
           count= 1
           for eachKharcha in expensesList:
                print(f"Expense Number {count} -> {eachKharcha["date"]}, {eachKharcha["category"]}, {eachKharcha["description"]}, {eachKharcha["amount"]} ")
                count= count+1

# 3. View TOtal Spending 
    elif(choice == 3):
        total= 0
        for eachKrcha in expensesList:
            total = total + eachKrcha["amount"]

        print("\n TOTAL Expenses = ", total)

#4. EXIT 
    elif(choice == 4):
        print("Thankyou our whole sytem is used by you ")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")