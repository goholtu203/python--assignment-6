"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""

accounts = {}

def create_account(account_number, name, **kwargs):
    """Create an account with optional features like overdraft_limit."""
    accounts[account_number]= {'name': name, "Others":kwargs}
    print("Account Created succesfully!")
    return accounts
(create_account(12345, "John", balance=1000, account_type="savings"))
print(create_account(54321, "James", balance=0, account_type="savings"))
def deposit(account_number, amount):
    """Deposit money into account.
        return "Account not found!" (if account does not exists)
        return Deposited {amount} into {accounts name}'s account. if account exists
    """
    if account_number not in accounts:
        return f"{account_number} not found"
    else:
        accounts[account_number]["Others"]["balance"]+=amount
        print(accounts)
        return f"Deposite {amount} into {accounts[account_number]['name']}"
    
#print(deposit(12345,200))

def withdraw(account_number, amount):
    """Withdraw money if balance is sufficient. else: insufficient funds"""
    if account_number not in accounts:
        return f"{account_number} not found"
    else:
        if accounts[account_number]["Others"]["balance"] < amount:
            return f"Not sufficent Balance to perform transaction. Your balance is {accounts[account_number]['Others']['balance']}"
        else:
            accounts[account_number]["Others"]["balance"] -= amount
            print(f"Successfully withdraw {amount} from {accounts[account_number]['name']}")
            return accounts
#print(withdraw(12345, 5000))

def transfer(from_acc, to_acc, amount):
    """Transfer money between accounts. if funds is sufficient"""
    if from_acc in accounts and to_acc in accounts:
        if accounts[from_acc]["Others"]["balance"] < amount:
            return f"Not sufficent Balance to perform transaction. Your balance is {accounts[from_acc]['Others']['balance']}"
        else:
                accounts[from_acc]["Others"]["balance"] -= amount
                accounts[to_acc]["Others"]["balance"] += amount
                print(f"Successfully transfeed {amount} form {accounts[from_acc]['name']} to {accounts[to_acc]['name']} ")
                return accounts
    else:
        return f"Account number not found"
print(transfer(12345, 54321, 1500))
