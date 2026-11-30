class Transaction:

    def __init__(self,databese):

        self.collection = databese["transaction"]


    def add_transaction(self,transaction):

        result = self.collection.insert_one(transaction)

        return result.inserted_id


    def get_All_Transaction(self):

        result = self.collection.find()

        return list(result)


    def get_By_Id(self,transaction_id):

        transaction = self.collection.find_one({
            '_id' : transaction_id
        })

        return transaction

    
    def get_By_Category(self, Category_name):

        transaction = self.collection.find({
            'category' : Category_name
        })

        return list(transaction)


    def get_Expensive(self,amount):

        transaction = self.collection.find({
            'type' : 'expense',
             'amount' : { "$gt" : amount }
        })

        return list(transaction)


    def  update(self,transition_id,update_data):

        result = self.collection.update_one({
            "_id" : transition_id },
            { "$set" : update_data}
        )

        return result


    def delete_Transaction(self, tranasction_id):

        transaction = self.collection.delete_one({
            "_id" : tranasction_id
        })

        return transaction.deleted_count