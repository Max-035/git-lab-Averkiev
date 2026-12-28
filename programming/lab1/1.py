# Лабораторная работа 1: работа с текстовыми файлами
n = int(input())
k = int(input())

if n > 0 and k > 0:
    f = open('m.txt', 'w', encoding='utf-8')
    l = '*' * k + '\n'
    for i in range(n):
        f.write(l)
    f.close()
    print('Файл создан')
else:
    print('Ошибка')

try:
    f = open('res.txt', encoding='utf-8')
    par = 0
    tpar = 0
    for l in f:
        if l.strip() != '':
            if not tpar:
                par += 1
                tpar = 1
        else:
            tpar = 0
    f.close()
    print(par)

except FileNotFoundError:
    print('Ошибка: файл rec.txt не найден')
