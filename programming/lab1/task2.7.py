
# Способ 1: for + for
S_for_for = 0.0

for n in range(1, 11):
    for m in range(1, 14):
        S_for_for += m - 1 / (m**2 + n**2)

print("Сумма с помощью for-for:", S_for_for)


# Способ 2: while + while
S_while_while = 0.0
n = 1

while n <= 10:
    m = 1
    while m <= 13:
        S_while_while += m - 1 / (m**2 + n**2)
        m += 1
    n += 1

print("Сумма с помощью while-while:", S_while_while)


# Способ 3: while + for
S_while_for = 0.0
n = 1

while n <= 10:
    for m in range(1, 14):
        S_while_for += m - 1 / (m**2 + n**2)
    n += 1

print("Сумма с помощью while-for:", S_while_for)


# Проверка совпадения результатов
if (abs(S_for_for - S_while_while) < 1e-10
        and abs(S_for_for - S_while_for) < 1e-10):
    print("Проверка пройдена: все результаты совпадают.")
else:
    print("Ошибка: результаты не совпадают.")