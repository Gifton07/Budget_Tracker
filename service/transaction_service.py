class Service:

    VALID_TYPES ={"income" , "expense"}

    def __init__(self,repository):

        self.repository = repository


    def add_transaction(self, transaction):

        transaction_type = transaction.get("type" , "").strip().lower()
        amount = transaction.get("amount") 
        category = transaction.get("category" , "").strip()
        description = transaction.get("description", "").strip()


        # transaction type validation
        if transaction_type  not in  self.VALID_TYPES:
            raise ValueError("Type must be INCOME or EXPENSE")


        # Amount Validation
        if isinstance(amount , bool)  or not isinstance(amount , (int , float)):
            raise ValueError("Amount must be in number ")


        if amount <= 0 :
            raise ValueError("Amount must be greater than zero")


        # Category validation
        if not category:
            raise ValueError("Category cannot be empty")



        #clean type
        clean_transaction = {
            "type" : transaction_type,
            "amonut" : amount,
            "category" : category,
            "description" :description
        }


        return self.repository.add_transaction(clean_transaction)


    def get_all_transaction(self):
        return self.repository.get_All_Transaction()


    def  get_transaction_by_Category(self,category):

        category = category.strip()

        if not category:
            raise ValueError("Category cannot be empty")

        return self.repository.get_By_Category(category)


    def get_transaction_by_ID(self , ID):

        if not ID:
            raise ValueError("ID cannot be empty")

        return self.repository.get_By_Id(ID)


    def update_transaction(self,transaction_ID , amount):

        if isinstance(amount , bool)  or not isinstance(amount , (int , float)):
            raise ValueError("Amount must be in number in service")


        if amount <= 0 :
            raise ValueError("Amount must be greater than zero") 


        return self.repository.update(transaction_ID , 
                                      {"amount" : amount}
                                     )


    def delete_transaction(self, transaction_id):
        return self.repository.delete_Transaction(transaction_id)

    

    def get_expensive_transactions(self, amount):

        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("Amount must be a number")

        if amount < 0:
            raise ValueError("Amount cannot be negative")

        return self.repository.get_Expensive(amount)