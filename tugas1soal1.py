amount = int(input("Masukkan jumlah uang: "))

coins = list(map(int, input("Masukkan daftar nilai koin (pisahkan dengan spasi): ").split()))

coins.sort(reverse=True)

combination = {}
total_coins = 0
remaining = amount

for coin in coins:
    if remaining >= coin:
        count = remaining // coin
        combination[coin] = count
        remaining -= coin * count
        total_coins += count

print("\nKombinasi koin yang digunakan:")
for coin, count in combination.items():
    print(f"Koin {coin} sebanyak {count}")

print(f"\nJumlah total koin: {total_coins}")

if remaining > 0:
    print(f"Sisa uang yang tidak bisa ditukar: {remaining}")
else:
    print("Tidak ada sisa uang, semua tertukar dengan tepat.")
