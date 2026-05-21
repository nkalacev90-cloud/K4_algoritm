from prettytable import PrettyTable

table = PrettyTable()
table.field_names = ["Город", "Население", "Тип"]
table.add_row(["Москва", 13000000, "Мегаполис"])
table.add_row(["Владивосток", 600000, "Порт"])

print(table)
