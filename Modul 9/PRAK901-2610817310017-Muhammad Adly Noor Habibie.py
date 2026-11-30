item = input().replace(',', '').split()
added_item = input()
already_had_item = input()

item.append(added_item)

if already_had_item not in item:
    print(already_had_item, "tidak ada didaftar")
    print('Daftar belanja :', item)
    print('Jumlah barang :', len(item))
else:
    item.remove(already_had_item)
    print('Daftar belanja :', item)
    print('Jumlah barang :', len(item))