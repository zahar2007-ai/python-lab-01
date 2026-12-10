candy_price = float(input("Цена килограмма конфет: "))
cookie_price = float(input("Цена килограмма печенья: "))
apple_price = float(input("Цена килограмма яблок: "))
x = float(input("Масса конфет, кг: "))
y = float(input("Масса печенья, кг: "))
z = float(input("Масса яблок, кг: "))

total_cost = candy_price * x + cookie_price * y + apple_price * z

print(f"Общая стоимость: {total_cost:.2f}")
