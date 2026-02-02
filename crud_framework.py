#Crud Framework suitable for all domains

import json
import sys

DATA_FILE = "data.json"
FIELDS_FILE = "fields.json"
MENU_FILE = "menu.json"

class CrudFramework:

	def __init__(self):
		self.fields = self.load_json(FIELDS_FILE)
		self.menu = self.load_json(MENU_FILE)
		self.data = self.load_json(DATA_FILE)
		self.key_field = self.fields["key"]
		self.field_list = self.fields["fields"]

	def load_json(self, filename):
		try:
			with open(filename, "r") as file:
				return json.load(file)
		except FileNotFoundError:
			if filename == DATA_FILE:
				return []
			else:
				print(f"Error: {filename} not found.")
				sys.exit(1)

	def save_data(self):
		with open(DATA_FILE, "w") as file:
			json.dump(self.data, file, indent=4)

	def find(self, key_value):
		for record in self.data:
			if record.get(self.key_field) == key_value:
				return record
		return  None 


	def create(self):
		record = {}
		for field in self.field_list:
			value = input(f"Enter {field}: ").strip()
			if field == self.key_field and self.find(value):
				print("Record already exists! ")
				return
			record[field] = value
		self.data.append(record)
		self.save_data()
		print("Record created successfully. ")

	def show_all(self):
		if not self.data:
			print("No records found. ")
			return
		print("\n=======ALL RECORDS=======")
		for record in self.data:
			for key in self.field_list:
				print(f"{key}: {record.get(key, '')}")
			print("-" * 15)

	def update(self):
		key_value = input(f"Enter {self.key_field}: ").strip()
		record = self.find(key_value)

		if not record:
			print("Record not found. ")
			return
		updatable_fields = self.field_list[1:]

		for index, field in enumerate(updatable_fields, start = 1):
			print(f"{index}. update {field}")
		try:
			choice = int(input("Enter your choice: "))
		except ValueError:
			print("Invalid option. ")
			return

		if choice < 1 or choice > len(updatable_fields):
			print("Invalid choice.")
			return

		field_to_update = updatable_fields[choice - 1]
		record[field_to_update] = input(f"Enter new {field_to_update}: ").strip()

		self.save_data()
		print("Record updated successfully. ")

	def delete(self):
		key_value = input(f"Enter {self.key_field}: ").strip()
		record = self.find(key_value)

		if not record:
			print("Record not found. ")
			return
		confirmation = input("Press 'y' to confirm deletion. ")
		if confirmation == 'y':
			self.data.remove(record)
			self.save_data()
			print("Record deleted successfully. ")

	def start(self):
		while True:
			print("\n==========MENU===========")
			for index, menu_field in self.menu.items():
				print(f"{index}. {menu_field}")

			choice = input("Enter choice: ")
			match choice:
				case "1":
					self.create()
				case "2":
					self.show_all()
				case "3":
					self.update()
				case "4":
					self.delete()
				case "5":
					sys.exit()
				case _:
					print("Invalid option. ")


framework = CrudFramework()
framework.start()