def ATM_withdrawal(amount_withdrawl):
    current_balance = 5000
# Validate: amount must be greater than 0
    if amount_withdrawl <= 0:
        print("Error: Withdrawal amount must be greater than 0")
        return False
# Validate: amount must be a multiple of 500
    if amount_withdrawl % 500 != 0:
        print("Error: Withdrawal amount must be multiple of 500")
        return False
# Validate: amount must be less than or equal to current balance
    if amount_withdrawl > current_balance:
        print(f"Error: Insufficient balance. Available: {current_balance}")
        return False
# Process withdrawal and calculate remaining balance
    remaining_balance = current_balance - amount_withdrawl
    print(f"Withdrawal successful. Amount: {amount_withdrawl}")
    print(f"Remaining balance: {remaining_balance}")
    return True
# Get user input for withdrawal amount
amount_withdrawl = int(input("Enter the amount to withdraw: "))
result = ATM_withdrawal(amount_withdrawl)
print("Return:", result)

r"""SAMPLE OUTPUT:
C:\Users\Admin\Documents\Python_Practice>py Assignment_ATM.py
Enter the amount to withdraw: 700
Error: Withdrawal amount must be multiple of 500
Return: False

C:\Users\Admin\Documents\Python_Practice>py Assignment_ATM.py
Enter the amount to withdraw: -90
Error: Withdrawal amount must be greater than 0
Return: False

C:\Users\Admin\Documents\Python_Practice>py Assignment_ATM.py
Enter the amount to withdraw: 8000
Error: Insufficient balance. Available: 5000
Return: False

C:\Users\Admin\Documents\Python_Practice>py Assignment_ATM.py
Enter the amount to withdraw: 5000
Withdrawal successful. Amount: 5000
Remaining balance: 0
Return: True
"""