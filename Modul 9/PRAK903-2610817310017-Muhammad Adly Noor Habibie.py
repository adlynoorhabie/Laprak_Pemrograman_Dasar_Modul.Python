N = int(input())

cities = []
for _ in range(N):
    data = input().split()
    name = data[0]
    latitude = float(data[-2])
    longitude = float(data[-1])

    cities.append((name, latitude, longitude))

for name, latitude, longitude in cities:
    print(f"{name} : lintang {latitude}, bujur {longitude}")

print("Tujuan pertama :", cities[0])
