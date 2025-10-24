from linecache import clearcache
#Процедура входа
pin = int(input("Придумайте пинкод: "))
print("Отлично! ваш пинкод: ", pin)
key = int(input("Введите ваш пинкод: "))
while key != pin:
    print("Пин код не верный!")
    key = int(input("Введите ваш пинкод: "))
#Процедура пополнения баланса
if key == pin:
    print("Верно! Добро пожаловать!")
    balance = int(input("Внесите депозит: "))
    course = 75000
while balance < 75000:
    print("Недостаточно средств")
    print("Ваш баланс: ", balance, "рублей")
    print("Стоимость курса: ", course)
    print("Не хватает: ", course - balance, "рублей")
    balance = int(input("Внесите депозит: "))
    #Процедура покупки курса
if balance >= course:
    balance -= course
    print("Курс куплен.")
    print("Ваш баланс: ", balance, "рублей")

print("Хорошего дня")