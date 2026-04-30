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
