N = int(input())

stock = {}
order = []
for _ in range(N):
    data = input().split()
    item = data[0]
    amount = int(data[1])
    
    if item not in stock:
        order.append(item)
        stock[item] = amount
    else:
        stock[item] += amount

search_item = input()
for name in order:
    print(f"{name} : {stock[name]}")

if search_item in stock:
    print(f"Stok {search_item} saat ini : {stock[search_item]}")
else:
    print(f"Barang {search_item} tidak ada di gudang")