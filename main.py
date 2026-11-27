from database.connection import client ,database

def check_connection():

    try:
        client.admin.command("ping")

        print("MongoDB connected successfully")
        print("Database name :", database.name)

    except Exception as error:
        print("MongoDB connection failed:", error)


collection = database["transaction"]

def add_Transaction():

    transaction = {
        "type": "expense",
        "amount": 250,
        "category": "Food",
        "description": "Lunch"
    }

    result = collection.insert_one(transaction)
    
    print("Transaction added successfully")
    print("Inserted ID :" ,result.inserted_id)

    return result.inserted_id

def get_All_Transaction():

    transaction = collection.find()

    for transactions in transaction:
        print(transactions)


def get_transaction_by_category(category):

    transaction = collection.find_one({
        "category"  : category
    })

    if transaction:
        print(transaction)
    else :
        print("Transaction not found")


def expensive_Transaction(amount):

    transaction = collection.find({
        "type": "expense",
        "amount" : { "$gt" : amount
        }
    })

    count = 0

    for transactions in transaction :
        print(transactions)
        count += 1

    if count == 0:
        print(f"There is no expense greater than {amount}")

    

def update_transaction(transaction_id, amount):

    result = collection.update_one(
        {"_id": transaction_id},
        {
            "$set": {
                "amount": amount
            }
        }
    )

    print("Matched documents:", result.matched_count)
    print("Modified documents:", result.modified_count)



def delete_transaction(transaction_id):

    transaction = collection.delete_one({
        "_id": transaction_id
    })

    if transaction.deleted_count == 1:
        print("Transaction deleted successfully")
    else:
        print("Transaction not found")



if __name__ == "__main__":

    transaction_id = add_Transaction()
    check_connection()
    add_Transaction()
    get_transaction_by_category("Food")
    expensive_Transaction(200)
    update_transaction(transaction_id,800)
    delete_transaction(transaction_id)

    # print(transaction_id)