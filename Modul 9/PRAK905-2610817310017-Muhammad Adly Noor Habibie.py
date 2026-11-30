N = int(input())

stok = {}
for _ in range(N):
	nama, jumlah = input().split()
	stok[nama] = int(jumlah)

M = int(input())
for _ in range(M):
	nama, terjual = input().split()
	terjual = int(terjual)
	
	if nama not in stok:
		print(f"Barang {nama} tidak ada")
	elif stok[nama] < terjual:
		print(f"Stok {nama} tidak cukup")
	else:
		stok[nama] -= terjual
		print(f"Terjual {nama} {terjual}, sisa {stok[nama]}")
		
print(f"Stok akhir : {stok}")