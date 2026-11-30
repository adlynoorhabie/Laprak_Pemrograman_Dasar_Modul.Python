number = list(map(int, input().split()))
number.sort()

print("Nilai urut :", number)
print("Tertinggi :", max(number))
print("Terendah :", min(number))
print("Rata-rata : %.2f" % (sum(number) / len(number)))