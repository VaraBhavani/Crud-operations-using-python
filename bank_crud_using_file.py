#Crud operations in bank domain using JSON file

import json
import sys

FILE_NAME = "accounts.json"

def load_accounts():
	try:
		with open(FILE_NAME, "r") as file:
			return json.load(file)
	except FileNotFoundError:
		return {}


def save_accounts(accounts):
	with open(FILE_NAME, "w") as file:
		json.dump(accounts, file, indent=4)


def get_account():
	accounts = load_accounts()
	account_number = input("Enter account number: ").strip()
	if account_number not in accounts:
		print("Account not found. ")
		return None, None
	return account_number, accounts

def print_account(account_number, details):
	print(f"Account Number: {account_number}\nCustomer Name: {details.get('Name')}\nBalance: {details.get('Balance', 0):.2f}")

def print_invalid_amount():
	print("Invalid amount. ")

def print_invalid_balance():
	print("Invalid balance. ")

def show_menu():
    print("\n========== MENU ==========")
    print("1. Create Account")
    print("2. View Account")
    print("3. Deposit Amount")
    print("4. Withdraw Amount")
    print("5. Delete Account")
    print("6. Update Name")
    print("7. Display All Accounts")
    print("8. Exit")

def create_account():
	accounts = load_accounts()
	account_number = input("Enter account number: ").strip()
	if account_number in accounts:
		print("Account already exists! ")
		return
	customer_name = input("Enter customer name: ")
	try:
		balance = float(input("Enter Balance: "))
		if balance < 0:
			print_invalid_balance()
			return

	except ValueError:
		print_invalid_balance()
		return

	accounts[account_number] = {
	"Name": customer_name, "Balance": balance
	}
	save_accounts(accounts)
	print("Account created successfully. ")

def view_account():
	account_number, accounts = get_account()
	if not account_number:
		return
	print_account(account_number, accounts[account_number])

def deposit_amount():
	account_number, accounts = get_account()
	if not account_number:
		return
	try:
		amount = float(input("Enter amount to deposit: "))
		if amount <= 0:
			print_invalid_amount()
			return
	except ValueError:
		print_invalid_amount()
		return
	accounts[account_number]["Balance"] += amount
	save_accounts(accounts)
	print(f"{amount} deposited successfully. ")

def withdraw_amount():
	account_number, accounts = get_account()
	if not account_number:
		return
	try:
		amount = float(input("Enter amount to withdraw: "))
		if amount <= 0:
			print_invalid_amount()
			return
	except ValueError:
		print_invalid_amount()
		return
	if amount > accounts[account_number]["Balance"]:
		print("Insufficient balance. ")
		return
	accounts[account_number]["Balance"] -= amount
	save_accounts(accounts)
	print(f"{amount} withdrawn successfully. ")

def update_name():
	account_number, accounts = get_account()
	if not account_number:
		return
	accounts[account_number]["Name"] = input("Enter new name: ")
	save_accounts(accounts)
	print("Name updated successfully. ")

def delete_account():
	account_number, accounts = get_account()
	if not account_number:
		return

	confirmation = input("Press 'y' to confirm deletion: ")
	if confirmation.lower() == 'y':
		del accounts[account_number]
		save_accounts(accounts)
		print("Account deleted successfully. ")

def display_all():
	accounts = load_accounts()
	if not accounts:
		print("No accounts available. ")
		return

	print("\n------ALL ACCOUNTS-------")
	for account_number, details in accounts.items():
		print_account(account_number,details)
		print("------------------------------")

def main():
	while True:
		show_menu()
		try:
			choice = int(input("Enter your choice: "))
		except ValueError:
			print("Please enter a valid option. ")
			continue

		match choice:
			case 1:
				create_account()
			case 2:
				view_account()
			case 3:
				deposit_amount()
			case 4:
				withdraw_amount()
			case 5:
				delete_account()
			case 6:
				update_name()
			case 7:
				display_all()
			case 8:
				sys.exit()
			case _:
				print("Invalid choice. ")

if __name__ == "__main__":
	main()