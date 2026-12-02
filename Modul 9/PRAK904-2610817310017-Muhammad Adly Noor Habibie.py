N = int(input())

stock = {}
for _ in range(N):
    data = input().split()
    item = data[0]
    amount = int(data[1])
    stock[item] = amount

search_item = input()
for name, amount in stock.items():
    print(f"{name} : {amount}")

if search_item in stock:
    print(f"Stok {search_item} saat ini : {stock[search_item]}")
else:
    print(f"Barang {search_item} tidak ada di gudang")
