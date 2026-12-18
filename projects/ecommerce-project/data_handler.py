import json


def validate_Data(data):
    """
    Validates the transaction data.
    Args:
        data (dict): A dictionary containing transaction data.
    Returns:
        bool: True if the data is valid, False otherwise.
    """
    try:
        if len(data) != 4:
            print("Warning: Insufficient data provided.")
            return False
        if not data[0].isdigit():
            print(
                f"Warning: Invalid transaction ID: {data[0]}. Transaction ID must be a number."
            )
            return False
        region = data[2].replace(" ", "").replace("-", "")
        if not region.isalpha():
            print(f"Warning: Invalid region: {region}. Region must be a string.")
            return False

        amount = float(data[1])
        if amount <= 0:
            print(
                f"Warning: Invalid amount: {amount}. Amount must be greater than zero."
            )
            return False
    except ValueError:
        return False
    return True


def print_transaction_details(total_transactions, valid_transaction, unique_regions):
    """
    Prints the details of a transaction.
    Args:
        total_transactions (int): The total number of transactions processed.
        valid_transaction (int): The number of valid transactions.
        unique_regions (set): A set of unique regions.
    """
    print(f"Total transactions processed: {total_transactions}")
    print(f"Valid transactions: {valid_transaction}")
    print(f"Unique regions: {unique_regions}")


def process_file(filepath):
    transactions = []
    unique_regions = set()
    # Requirement 2: Process the raw_transactions.txt file and print the details of each transaction
    try:
        with open(filepath, "r") as file:
            transactions_rawdata = file.readlines()
            for line in range(len(transactions_rawdata)):
                try:
                    transactions_values = transactions_rawdata[line].split(",")
                    if not validate_Data(transactions_values):
                        continue

                    transaction = {
                        "id": transactions_values[0],
                        "amount": transactions_values[1],
                        "region": transactions_values[2]
                        .replace(" ", "")
                        .replace("-", ""),
                        "date": transactions_values[3],
                    }
                    # Requirement 3: Store each successfully parsed transaction as a dictionary.
                    unique_regions.add(transaction["region"])
                    transactions.append(transaction)
                except IndexError:
                    print(f"IndexError in line {line}")
                    continue

    except FileNotFoundError:
        print("Error: raw_transactions.txt not found. Please check the file path.")
    finally:
        print("File processing attempt complete.")
    print_transaction_details(
        len(transactions_rawdata), len(transactions), unique_regions
    )
    return transactions


def save_results(transactions, filepath):
    """
    Saves the processed transactions to a JSON file.
    Args:
        transactions (list): A list of transaction dictionaries.
        filepath (str): The path to the output JSON file.
    """
    try:
        with open(filepath, "w") as file:
            json.dump(transactions, file, indent=2)
        print(f"Results saved to {filepath} — {len(transactions)} records written")
    except IOError:
        print(f"Error: Could not write to file {filepath}. Please check the file path.")


if __name__ == "__main__":
    # Requerement 1: Create transaction file and read it.
    transactions = process_file("raw_transactions.txt")
    save_results(transactions, "processed_data.txt")
