# Лабораторная работа 3: обработка данных о заказах с помощью словарей
a = ['Ivanov paper 10', 'Petrov pen 5', 'Ivanov marker 3', 'Ivanov paper 7', 'Petrov envelope 20', 'Petrov envelope 5', 'Ivanov rulet 2', 'Petrov rulet 5']
na = {}
for i in a:
    k = i.split()
    if k[0] not in na:
        na[k[0]] = {}
    if k[1] not in na[k[0]]:
        na[k[0]][k[1]] = 0
    na[k[0]][k[1]] += int(k[2])

for i in sorted(na.keys()):
    print(f'\nПокупатель: {i}')
    for j in sorted(na[i].keys()):
        print(f'{j} {na[i][j]}')
