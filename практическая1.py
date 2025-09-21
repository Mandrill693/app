print("Выберите оператора:")
print("1 - Арифметический")
print("2 - Сравнение")
print("3 - Логический")
print("4 - Побитовый")
print("5 - Принадлежность")
print("6 - Тождественность")

choice = input("Выберите группу операторов (1-6): ")

if choice == "1":
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    op = input("Введите оператор (+, -, *, /, //, %, **): ")

    if op == "+":
        print("Результат:", a + b)
    elif op == "-":
        print("Результат:", a - b)
    elif op == "*":
        print("Результат:", a * b)
    elif op == "/":
        if b != 0:
            print("Результат:", a / b)
        else:
            print("Ошибка: деление на ноль!")
    elif op == "//":
        print("Результат:", a // b)
    elif op == "%":
        print("Результат:", a % b)
    elif op == "**":
        print("Результат:", a ** b)
    else:
        print("Неизвестный оператор!")


elif choice == "2":
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    op = input("Введите оператор (==, !=, >, <, >=, <=): ")

    if op == "==":
        print(a == b)
    elif op == "!=":
        print(a != b)
    elif op == ">":
        print(a > b)
    elif op == "<":
        print(a < b)
    elif op == ">=":
        print(a >= b)
    elif op == "<=":
        print(a <= b)
    else:
        print("Неизвестный оператор!")


elif choice == "3":
    a = bool(int(input("Введите первое значение (0 или 1): ")))
    b = bool(int(input("Введите второе значение (0 или 1): ")))
    op = input("Введите оператор (and, or, not): ")

    if op == "and":
        print(a and b)
    elif op == "or":
        print(a or b)
    elif op == "not":
        print(not a)  
    else:
        print("Неизвестный оператор!")

elif choice == "4":
    a = int(input("Введите первое целое число: "))
    b = int(input("Введите второе целое число: "))
    op = input("Введите оператор (&, |, ^, ~, <<, >>): ")

    if op == "&":
        print(a & b)
    elif op == "|":
        print(a | b)
    elif op == "^":
        print(a ^ b)
    elif op == "~":
        print(~a)
    elif op == "<<":
        print(a << b)
    elif op == ">>":
        print(a >> b)
    else:
        print("Неизвестный оператор!")

elif choice == "5":
    a = input("Введите строку: ")
    b = input("Введите подстроку: ")
    op = input("Введите оператор (in, not in): ")

    if op == "in":
        print(b in a)
    elif op == "not in":
        print(b not in a)
    else:
        print("Неизвестный оператор!")


elif choice == "6":
    a = input("Введите первое значение: ")
    b = input("Введите второе значение: ")
    op = input("Введите оператор (is, is not): ")

    if op == "is":
        print(a is b)
    elif op == "is not":
        print(a is not b)
    else:
        print("Неизвестный оператор!")

else:
    print("Некорректный выбор!")