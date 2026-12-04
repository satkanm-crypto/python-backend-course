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

