from database.connection import client ,database

from backend.transaction import Transaction

def check_connection():

    try:
        client.admin.command("ping")

        print("MongoDB connected successfully")
        print("Database name :", database.name)

    except Exception as error:
        print("MongoDB connection failed:", error)


backend = Transaction(database)


def add_transaction():

    print("__________ADD TRANSACTION____________\n")

    transaction_type = input("Enter the type (Income/Expense) :").lower()
    amount = float(input("Enter the Amount : "))
    category = input("Enter the category :")
    description = input("Enter the description : ")

    transaction = {
        "type" : transaction_type,
        "amount" : amount ,
        "category" : category,
        "description" : description
    }


    transaction_id = backend.add_transaction(transaction)

    print("\nTransaction Successfully Added")
    print("Transaction ID :\n",transaction_id)
    print("------------------------------------------------------------\n")



def display_transaction():

    transaction = backend.get_All_Transaction()

    print("_________ALL THE TRANSACTION_____________")

    if not transaction:
        
        print("No Transaction Found")
        return

    
    for transactions in transaction:
        print("\nTransaction ID:", transactions["_id"])
        print("Type:", transactions["type"])
        print("Amount:", transactions["amount"])
        print("Category:", transactions["category"])
        print("Description:", transactions["description"])

        print("------------------------------------------------------------\n")

if __name__ == "__main__":

    # add_transaction()
    display_transaction()