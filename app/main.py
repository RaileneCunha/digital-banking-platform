from app.banking import (
    get_balance,
    get_statement,
    deposit_to_account,
    withdraw_from_account,
    calculate_total_deposits,
    calculate_total_withdrawals
)

from app.customers import create_customer
from app.validators import read_amount
from app.accounts import (create_account, 
                          find_account)


def show_menu() -> None:
    """Display the banking application menu."""
    print("================================")
    print("DIGITAL BANKING PLATFORM \n v0.1.0-dev")
    print("================================")
    print("1 - Register customer")
    print("2 - Create account")
    print("3 - Deposit")
    print("4 - Withdraw")
    print("5 - Check balance")
    print("6 - Bank statement")
    print("7 - Exit")

def main() -> None:
    """Control the execution of the banking application."""
    customers = []
    accounts = []

    while True:
        show_menu()
        option = input("Select an option:  ")

        if option == "1":
            customer_id = input("Enter customer ID: ")
            name = input("Enter customer name: ")
            email = input("Enter customer email: ")

            result = create_customer(customers, customer_id, name, email)

            if result:
                print("Customer registered successfully!")
            else:
                print("Customer already exists!")


        elif option == "2":
            account_id = input("Enter account ID: ")
            customer_id = input("Enter customer ID: ")

            result = create_account(accounts, customers, account_id, customer_id)

            if result:
                print("Account created successfully!")
            else:
                print("Account already exists or customer not found!")
        
  
        elif option == "3":
            account_id = input("Enter account ID: ")
            account = find_account(accounts, account_id)

            if account is None:
                print("Account not found!")
                continue

            amount = read_amount("Enter the deposit amount: ")
            result = deposit_to_account(account, amount)

            if result:
                print("Deposit completed successfully!")
            else:
                print("Invalid deposit amount!")

        elif option == "4":
            account_id = input("Enter account ID: ")
            account = find_account(accounts, account_id)

            if account is None:
                print("Account not found!")
                continue

            amount = read_amount("Enter the withdrawal amount: ")

            result = withdraw_from_account(account, amount)

            if result:
                print("Withdrawal completed successfully!")
            else:
                print("Invalid withdrawal amount or insufficient balance!")

        elif option == "5":
            account_id = input("Enter account ID: ")
            account = find_account(accounts, account_id)

            if account is None:
                print("Account not found!")
                continue

            available_balance = get_balance(account['balance'])
            print(f"Available balance: R$ {available_balance:.2f}")

        elif option == "6":
            account_id = input("Enter account ID: ")
            account = find_account(accounts, account_id)

            if account is None:
                print("Account not found!")
                continue

            statement = get_statement(account["history"])
            print("BANK STATEMENT")

            if not statement:
                print("No transactions found!")
            else:
                for transaction in statement:
                    print(f"{transaction['type']}: {transaction['amount']:.2f}")
            total_deposits = calculate_total_deposits(statement)
            total_withdrawals = calculate_total_withdrawals(statement)
            available_balance = get_balance(account['balance']) 
            print("FINANCIAL SUMMARY")
            print(f"Total deposits: R$ {total_deposits:.2f}")
            print(f"Total withdrawals: R$ {total_withdrawals:.2f}")
            print(f"Available balance : R$ {available_balance:.2f}")

        elif option == "7":
            print("Thank you for using Digital Banking Platform!")
            break

        else:
            print("Invalid option. Please try again!")


if __name__ == "__main__":
    main()


