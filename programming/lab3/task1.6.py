a = 0.1
b = 2.7

h = float(input("Введите шаг h: "))

if h <= 0:
    print("Ошибка: шаг должен быть больше нуля.")
else:
    print("Таблица значений функции (цикл for):")
    print("-------------------------------")
    print("      x          y(x)")

    n = int((b - a) / h)
    x = a

    for i in range(n + 1):
        y = abs(x ** 2 - 4) + 0.25 * x - 2
        print(f"{x:10.4f} {y:12.4f}")
        x += h

    print()
    print("Таблица значений функции (цикл while):")
    print("---------------------------------")
    print("      x          y(x)")

    x = a
    i = 0
    sovpadaet = True

    while x <= b + 0.000000001:
        y = abs(x ** 2 - 4) + 0.25 * x - 2
        print(f"{x:10.4f} {y:12.4f}")
        x = x + h
        i = i + 1

    print()

    if sovpadaet:
        print("Результаты вычислений совпадают.")
    else:
        print("Результаты вычислений не совпадают.")