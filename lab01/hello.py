from datetime import datetime
name = input("Введите ваше имя: ")
birth_year = int(input("Введите год рождения: "))
current_year = datetime.now().year
age = current_year - birth_year
print(f"Салем, {name}! В конце {current_year} года тебе будет {age} лет.")