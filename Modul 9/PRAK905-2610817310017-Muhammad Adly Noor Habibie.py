item_count = int(input())

inventory = {}
for _ in range(item_count):
	item_name, quantity = input().split()
	inventory[item_name] = int(quantity)

transaction_count = int(input())
for _ in range(transaction_count):
	item_name, sold_quantity = input().split()
	sold_quantity = int(sold_quantity)
	
	if item_name not in inventory:
		print(f"Barang {item_name} tidak ada")
	elif inventory[item_name] < sold_quantity:
		print(f"Stok {item_name} tidak cukup")
	else:
		inventory[item_name] -= sold_quantity
		print(f"Terjual {item_name} {sold_quantity}, sisa {inventory[item_name]}")
		
print(f"Stok akhir : {inventory}")
