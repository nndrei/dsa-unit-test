def deposit(account, amount):
    account_number, balance = account
    balance += amount
    updated_account = (account_number, balance)
    return updated_account

def withdraw(account, amount):
    account_number, balance = account
    balance -= amount
    updated_account = (account_number, balance)
    return updated_account

account = (123456, 1000.0)
updated_account = deposit(account, 200.0)
print(updated_account)
updated_account = withdraw(account, 150.0)
print(updated_account)
