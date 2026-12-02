from app.banking import (
    validate_deposit,
    validate_withdrawal,
    deposit,
    withdraw,
    get_balance,
    get_statement,
    register_transaction,
    calculate_total_deposits,
    calculate_total_withdrawals
)


def show_menu() -> None:
    """Display the banking application menu."""
    print("================================")
    print("DIGITAL BANKING PLATFORM \n v0.1.0-dev")
    print("================================")
    print("1 - Deposit")
    print("2 - Withdraw")
    print("3 - Check balance")
    print("4 - Bank statement")
    print("5 - Exit")


def main() -> None:
    """Control the execution of the banking application."""
    balance = 2500.00
    history = []

    while True:
        show_menu()
        option = input("Select an option:  ")
        
        if option == "1":
            amount = float(input("Enter the deposit amount: "))

            if validate_deposit(amount):
                balance = deposit(balance, amount)
                register_transaction(history, "deposit", amount)
                print("Deposit completed successfully!")
            else:
                print("Invalid deposit amount!")

        elif option == "2":
            amount = float(input("Enter the withdrawal amount: "))

            if validate_withdrawal(balance, amount):
                balance = withdraw(balance, amount)
                register_transaction(history, "withdrawal", amount)
                print("Withdrawal completed successfully!")
            else:
                print("Invalid withdrawal amount or insufficient balance!")

        elif option == "3":
            available_balance = get_balance(balance)
            print(f"Available balance: R$ {available_balance:.2f}")

        elif option == "4":
            statement = get_statement(history)
            print("BANK STATEMENT")

            if not statement:
                print("No transactions found!")
            else:
                for transaction in statement:
                    print(f"{transaction['type']}: {transaction['amount']:.2f}")
            total_deposits = calculate_total_deposits(statement)
            total_withdrawals = calculate_total_withdrawals(statement)
            available_balance = get_balance(balance) 
            print("FINANCIAL SUMMARY")
            print(f"Total deposits: R$ {total_deposits:.2f}")
            print(f"Total withdrawals: R$ {total_withdrawals:.2f}")
            print(f"Available balance : R$ {available_balance:.2f}")

        elif option == "5":
            print("Thank you for using Digital Banking Platform!")
            break

        else:
            print("Invalid option. Please try again!")


if __name__ == "__main__"
    main()


