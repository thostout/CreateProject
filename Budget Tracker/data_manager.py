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

    