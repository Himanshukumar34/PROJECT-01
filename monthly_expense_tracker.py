count=0
def  Add_Expense():
    global count
    expense=str(input("Enter expense name :"))
    amount=int(input("Enter amount :"))
    with open("Expense.txt","a") as f :
        f.write(f"{expense}= {amount}  \n")
    print("your expenses add successfully !")
    count+=amount

def view():
    with open("Expense.txt","r") as f :
        total=f.read()
        print(total)

def total_expense():
    with open("Expense.txt","r") as f :
        print(f.read())
    print(f"your total expense", count)

def search_expense():


while True:
    print("1.Add_expense")
    print("2. view expense")
    print("3. total_expense")
    print("4. Exit")
    num1=int(input("Enter your choice :"))
    if num1==1:
       Add_Expense()
    elif num1==2:
        view()
    elif num1==3:
        total_expense()
    else:
        print("Thanks you ")
        break        
        


     





