import json
import os


# requirement 1: Create Base class Transaction
class Transaction:
    """
    A class representing a transaction with details such as ID, amount, region, and date.
    Attributes:
        _id (int): The unique identifier for the transaction.
        _amount (float): The amount involved in the transaction.
        _region (str): The region where the transaction took place.
        _date (str): The date of the transaction.
        Methods:
        __init__(self, transaction_id, amount, region, date): Initializes a Transaction instance.
        __repr__(self): Returns a string representation of the transaction.
        get_details(self): Returns a formatted string with transaction details.
    """

    def __init__(self, transaction_id, amount, region, date):
        self._id = transaction_id
        self._amount = amount
        self._date = date
        self._region = region

    def __repr__(self):
        return self.get_details()

    def get_details(self):
        return f"[{self._id}] Amount: {self._amount} | Region: {self._region} | Date: {self._date}"


# requirement 2: Create Subclass InternationalTransaction
class InternationalTransaction(Transaction):
    """
    A subclass of Transaction that includes an additional attribute for currency.
    Attributes:
        _currency (str): The currency used in the international transaction.
        Methods:
        __init__(self, transaction_id, amount, region, date, currency): Initializes an InternationalTransaction instance.
        get_details(self): Returns a formatted string with international transaction details, including currency.
    """

    def __init__(self, transaction_id, amount, region, date, currency):
        super().__init__(transaction_id, amount, region, date)
        self._currency = currency

    def __repr__(self):
        return self.get_details()

    def get_details(self):
        return f"[{self._id}] Amount: {self._amount} | Region: {self._region} | Date: {self._date} | Currency: {self._currency}"


class DataLoader:
    """
    A class to load transaction data from a JSON file and create Transaction or InternationalTransaction instances.
    Attributes:
        file_path (str): The path to the JSON file containing transaction data.
        _transactions (list): A list to store the loaded transactions.
    Methods:
        __init__(self, file_path): Initializes a DataLoader instance with the specified file path
        load_transactions(self): Loads transactions from the JSON file and creates instances of Transaction or InternationalTransaction.
        get_transactions(self): Returns the list of loaded transactions.
        validate_amount(self, amount): Validates that the transaction amount is greater than zero.
    """

    def __init__(self, file_path):
        self.file_path = file_path
        self._transactions = []

    def load_transactions(self):
        try:
            with open(self.file_path, "r") as file:
                data = file.read()
                transactions_data = json.loads(data)
                for transaction in transactions_data:
                    if not self.validate_amount(transaction["Amount"]):
                        print(
                            f"Invalid amount for transaction ID {transaction['id']}. Skipping this transaction."
                        )
                        continue

                    if "Currency" in transaction:
                        self._transactions.append(
                            InternationalTransaction(
                                transaction["id"],
                                transaction["Amount"],
                                transaction["Region"],
                                transaction["Date"],
                                transaction["Currency"],
                            )
                        )
                    else:
                        self._transactions.append(
                            Transaction(
                                transaction["id"],
                                transaction["Amount"],
                                transaction["Region"],
                                transaction["Date"],
                            )
                        )

        except FileNotFoundError:
            print(f"File {self.file_path} not found.")
        except json.JSONDecodeError:
            print(f"Error decoding JSON from file {self.file_path}.")

    def get_transactions(self):
        return self._transactions

    @staticmethod
    def validate_amount(amount):
        return amount > 0


if __name__ == "__main__":
    print("Testing Transaction and InternationalTransaction classes:")
    base_transaction = Transaction(3, 150, "New York", "2025-01-17")
    print(base_transaction)

    international_transaction = InternationalTransaction(
        4, 400, "Tokyo", "2025-01-18", "JPY"
    )
    print(international_transaction)

    transaction_loader = DataLoader("processed_data.json")
    transaction_loader.load_transactions()
    transactions = transaction_loader.get_transactions()
    for transaction in transactions:
        print(transaction)

    help(Transaction)
