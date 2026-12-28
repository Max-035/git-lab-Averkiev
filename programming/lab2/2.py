maxiter = 500

x_start = float(input("x_start = "))
x_end = float(input("x-end = "))
dx = float(input("шаг = "))
eps = float(input("эпсилон = "))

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
            print(sm, y)
        else:
            print('Превышено число итераций")

    x += dx

print(line)
