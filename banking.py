
class BankAccount:
    def __init__(self, acc_name, acc_number, acc_balance, acc_type, promo_code=None):
        self.acc_name = acc_name
        self.acc_number = acc_number
        self.acc_balance = acc_balance
        self.acc_type = acc_type

        # Apply promo bonus
        if promo_code:
            self.acc_balance += 2000

    def send_alert(self, transaction_type, amount, status, recipient=None):
        message = f"""
EMAIL ALERT:
Dear {self.acc_name},
Your {transaction_type} of ₦{amount} was {status}.
{"Recipient: " + recipient.acc_name if recipient else ""}
Current Balance: ₦{self.acc_balance}

TEXT ALERT:
{transaction_type.upper()} ₦{amount} - {status.upper()}
Bal: ₦{self.acc_balance}
"""
        print(message)

    def deposit(self, amount):
        if amount > 0:
            self.acc_balance += amount
            print(f"{self.acc_name} deposited ₦{amount}. New balance: ₦{self.acc_balance}")
            self.send_alert("Deposit", amount, "successful")
        else:
            print("Deposit amount must be positive.")
            self.send_alert("Deposit", amount, "unsuccessful")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.acc_balance:
            self.acc_balance -= amount
            print(f"{self.acc_name} withdrew ₦{amount}. New balance: ₦{self.acc_balance}")
            self.send_alert("Withdrawal", amount, "successful")
        else:
            print(f"{self.acc_name} cannot withdraw ₦{amount}. Insufficient funds or invalid amount.")
            self.send_alert("Withdrawal", amount, "unsuccessful")

    def transfer(self, amount, recipient):
        if amount > 0 and amount <= self.acc_balance:
            self.acc_balance -= amount
            recipient.acc_balance += amount
            print(f"{self.acc_name} transferred ₦{amount} to {recipient.acc_name}.")
            print(f"{self.acc_name} New balance: ₦{self.acc_balance}")
            print(f"{recipient.acc_name} New balance: ₦{recipient.acc_balance}")
            self.send_alert("Transfer", amount, "successful", recipient)
        else:
            print(f"{self.acc_name} cannot transfer ₦{amount}. Insufficient funds or invalid amount.")
            self.send_alert("Transfer", amount, "unsuccessful", recipient)

    def display(self):
        print(f"\nAccount Name: {self.acc_name}")
        print(f"Account Number: {self.acc_number}")
        print(f"Account Type: {self.acc_type}")
        print(f"Account Balance: ₦{self.acc_balance}")


# Test the class
acc1 = BankAccount("Tom Jerry", "1234567890", 5000, "Savings")
acc2 = BankAccount("Jane Pam", "0987654321", 3000, "Current", promo_code="PROMO2025")
acc3 = BankAccount("Godiya Joshua", "274992123", 8000, "Savings")

acc1.transfer(3000, acc3)
acc3.withdraw(5000)
acc2.deposit(5000)

acc1.display()
acc2.display()
acc3.display()
