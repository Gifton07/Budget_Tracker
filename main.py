from bson import ObjectId

from database.connection import client ,database

from backend.transaction import Transaction
from service.transaction_service import Service


# def check_connection():

#     try:
#         client.admin.command("ping")

#         print("MongoDB connected successfully")
#         print("Database name :", database.name)

#     except Exception as error:
#         print("MongoDB connection failed:", error)


backend = Transaction(database)

repository = Service(backend)


def add_transaction():

    print("__________ADD TRANSACTION____________\n")

    transaction_type = input("Enter the type (Income/Expense) :")

    try :
        amount = float(input("Enter the Amount : "))
    except ValueError:
        print("Amount must be number")
        return

    category = input("Enter the category :")
    description = input("Enter the description : ")

    transaction = {
        "type" : transaction_type,
        "amount" : amount ,
        "category" : category,
        "description" : description
    }


    try :
        transaction_id = repository.add_transaction(transaction)

        print("Item add successfully")
        print("Transaction ID :", transaction_id)
        print("------------------------------------------------------------\n")

    except ValueError as error:
        print("Error : ", error)



def display_transaction():

    transaction = repository.get_all_transaction()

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



def search_category():

    category_input = input("Enter category to search: ")

    try:

        transaction = repository.get_transaction_by_Category(category_input) 

        if not transaction:
            print("No Transaction Found")

        for transactions in transaction:
            print(transaction)

    except ValueError as error:
        print(error)


    #search by id 



def update_transaction():

    transaction_id = input("Enter transaction ID: ")

    try:
        transaction_id = ObjectId(transaction_id)
    except Exception:
        print("Invalid transaction ID")
        return     
    
    try:
        amount = int(input("Enter new amount: "))
    except ValueError:
        print("Amount must be a valid number in main")
        return

    try:
        result = repository.update_transaction( transaction_id,amount )


        if result.matched_count == 0:
            print("Transaction not found")
        elif result.modified_count == 1:
            print("Transaction updated successfully")
        else:
            print("Transaction already has this amount")

    except ValueError as error:
        print("Error:", error)


def delete_transaction():

    transaction_id = input("Enter transaction ID: ")

    try:
        transaction_id = ObjectId(transaction_id)
    except Exception:
        print("Invalid transaction ID")
        return

    deleted_count = repository.delete_transaction(transaction_id)

    if deleted_count == 1:
        print("Transaction deleted successfully")
    else:
        print("Transaction not found")


def main():

    while True:

        print("\n===== Budget Tracker =====")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Search by Category")
        print("4. Update Transaction")
        print("5. Delete Transaction")
        print("6. Exit\n")
        print("===========================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_transaction()

        elif choice == "2":
            display_transaction()

        elif choice == "3":
            search_category()

        elif choice == "4":
            update_transaction()

        elif choice == "5":
            delete_transaction()

        elif choice == "6":
            print("Thank you for using Budget Tracker")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()


if __name__ == "__main__":

    # add_transaction()
    display_transaction()