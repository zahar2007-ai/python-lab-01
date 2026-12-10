n = int(input("Введите пятизначное число: "))

first_two_digits = n // 1000
last_two_digits = n % 100
result = first_two_digits * 100 + last_two_digits

print(f"Результат: {result}")
