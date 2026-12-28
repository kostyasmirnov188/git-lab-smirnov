
total = 0
position = 1
print("Введите целые числа (0 для завершения):")
n = int(input())
while n != 0:
    if position % 2 != 0:
        if n > 1:
            prime = True
            d = 2

            while d * d <= n:
                if n % d == 0:
                    prime = False
                    break
                d += 1

            if prime:
                total += n

    position += 1
    n = int(input())
print("Сумма простых чисел на нечетных позициях:", total)