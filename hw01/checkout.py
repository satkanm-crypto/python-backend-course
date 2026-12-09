items = []

print("Вводите позиции: название цена количество. Пустая строка - конец.")

while True:
    line = input()
    if line == "":
        break

    parts = line.split()
    if len(parts) != 3:
        print("Ошибка: нужно ровно три части: название цена количество")
        continue

    name = parts[0]
    price_text = parts[1]
    qty_text = parts[2]

    if not price_text.replace(".", "", 1).isdigit():
        print("Ошибка: цена должна быть положительным числом")
        continue
    if not qty_text.isdigit():
        print("Ошибка: количество должно быть целым числом")
        continue

    price = float(price_text)
    qty = int(qty_text)

    if price <= 0:
        print("Ошибка: цена должна быть больше нуля")
        continue
    if qty <= 0:
        print("Ошибка: количество должно быть больше нуля")
        continue

    items.append([name, price, qty])

total = 0
for item in items:
    name = item[0]
    price = item[1]
    qty = item[2]
    line_sum = price * qty
    total = total + line_sum
    print(f"{name:<12}{qty:>3} x {price:.2f} = {line_sum:>10.2f}")

print("-" * 40)
if total >= 30000:
    discount = total * 0.10
elif total >= 10000:
    discount = total * 0.05
else:
    discount = 0

print("-" * 40)
print(f"{'Итого:':<24}{total:>10.2f}")
print(f"{'Скидка:':<24}{discount:>10.2f}")
print(f"{'К оплате:':<24}{total - discount:>10.2f}")

print(f"{'Итого:':<24}{total:>10.2f}")