
filename = "finance_data.txt"


def load_data(filename):
    data_list = []
    
    with open(filename, "r") as file:
        for line in file:
            
            line = line.strip()
            
            if line == "":
                continue
        
            parts = line.split("|")
            transaction = {
                "item": parts[0],
                "amount": float(parts[1]),
                "type": parts[2]
            }
        
        data_list.append(transaction)
    
    return data_list


def save_data(filename, data_list):
    file = open(filename, "w")
    
    for transaction in data_list:
        item = transaction["item"]
        amount = transaction["amount"]
        trans_type = transaction["type"]
        
        line = f"{item}|{amount}|{trans_type}\n"
        file.write(line)
    
    file.close()
    print("Data saved!")


def add_transaction(item, amount, transaction_type):
    
    if amount <= 0:
        print("Error: Amount must be more than 0")
        return None
    
    if item == "":
        print("Error: Item cannot be empty")
        return None
    
    transaction = {
        "item": item,
        "amount": amount,
        "type": transaction_type
    }
    
    return transaction


def display_transactions(transaction_list):
    
    if len(transaction_list) == 0:
        print("No transactions yet!")
        return
    
    print("Transactions:")
    for transaction in transaction_list:
        print(f"{transaction['item']} - ${transaction['amount']} - {transaction['type']}")


def display_summary(transaction_list):

    total_income = 0
    total_expense = 0

    for transaction in transaction_list:
        if transaction["type"] == "income":
            total_income += transaction["amount"]
        else:
            total_expense += transaction["amount"]

    balance = total_income - total_expense
    print("")
    print("Total income: $" + str(total_income))
    print("Total expense: $" + str(total_expense))
    print("Balance: $" + str(balance))

    if balance >= 0:
        print("You are up money.")
    else:
        print("You are down money.")



filename = "finance_data.txt"
transaction_list = load_data(filename)

while True:
    print("")
    print("Finance Tracker")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. View Summary")
    print("5. Exit")
    
    choice = input("Enter choice (1-5): ")
    
    if choice == "1":
        print("")
        item = input("What did you earn money from? ")
        amount_text = input("How much? $")
        
        amount = float(amount_text)
        
        transaction = add_transaction(item, amount, "income")
        
        if transaction is not None:
            transaction_list.append(transaction)
            save_data(filename, transaction_list)
    
    elif choice == "2":
        print("")
        item = input("What did you spend money on? ")
        amount_text = input("How much? $")
        
        amount = float(amount_text) 
        
        transaction = add_transaction(item, amount, "expense")
        
        if transaction is not None:
            transaction_list.append(transaction)
            save_data(filename, transaction_list)
    
    elif choice == "3":
        print("")
        display_transactions(transaction_list)
    
    elif choice == "4":
        print("")
        display_summary(transaction_list)
    
    elif choice == "5":
        print("Goodbye!")
        break
    
    else:
        print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")