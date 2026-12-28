# Лабораторная работа 2: разложение функции в ряд Тейлора
maxiter = 1000

x_start = float(input())
x_end = float(input())
dx = float(input())
eps = float(input())

print("\nТаблица значений функции f(x) = 3 * (1 + x)^(1/3) - 3")
line = "-" * 69
print(line)
print(f"| {'x':^9} | {'Сумма ряда':^13} | {'Кол-во членов':^13} | {'Точное значение':^15} |")
print(line)

x = x_start
while x <= x_end + dx / 2:
    if abs(x) >= 1:
        print('Ряд расходится')
    else:
        c = x
        sm = c
        i = 1
        t = 0
        while abs(c) > eps:
            c = -c * (3 * i - 1) / (3 * i + 3) * x
            sm += c
            i += 1
            if i > maxiter:
                t = 1
                break

        y = 3 * ((1 + x) ** (1 / 3)) - 3

        if t:
            print(f"| {x:9.4f} | {sm:13.7f} | {i:13d} | {y:15.7f} |")
        else:
            print(f"| {x:9.4f} | {'Превышено число итераций!':<47} |")

    x += dx

print(line)
