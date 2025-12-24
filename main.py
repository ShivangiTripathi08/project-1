Expenses=[]#list of expense of dictionary
print("Welcome to expense Tracker : manage your expense.")

while True:
    print("\n~~~~~~MENU~~~~~~")
    print("1. Add Expense")
    print("2. VIew All Expenses")
    print("3. View total Expenses")
    print("4. Exit")

    choice=int(input("Enter Your Choice : "))

    if(choice==1):
        date=input("Enter date: ")
        category=input("Enter type of expense : ")
        description=input("describe your expense (if any): ")
        amount=float(input("Enter the amount: "))

        Expense={
            "date":date,
            "category":category,
            "descrption":description,
            "amount": amount
        }
        
        Expenses.append(Expense)
        print("--Your Expense Is Added Succesfully --")

    elif(choice==2):
        if(len(Expenses)==0):
            print("NO Expense Added")
        else:
            print("\nYour total expense is :-")
            i=1
            for eachexpense in Expenses:
                print(
                        f"{i} -> {eachexpense['date/n']}",
                        f"{eachexpense['category/n']}",
                        f"{eachexpense['descrption/n']}",
                        f"{eachexpense['amount/n']}"
)

                i=i+1

    elif(choice==3):
        total=0
        for eachexpense in Expenses:
            total=total+Expense["amount"]

        print("\nYour total expense is : ",total)

    elif(choice==4):
        print("Thank you !!!!")
        break

    else:
        print("Invalid choice !!! Try again :(")
























