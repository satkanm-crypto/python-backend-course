name = input("Как вас зовут? ")
birth_year = int(input("В каком году вы родились? "))

current_year = 2026
age = current_year - birth_year

print("Привет,", name)
print("К концу", current_year, "года вам исполнится", age)