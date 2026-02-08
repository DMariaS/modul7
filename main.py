PLAYERS = {-1: ('Крестик', 'X'), 1: ('Нолик', '0')}
PLATO = [['-' for _ in range(3)] for i in range(3)]
p = 1


def print_plato():
    """Функционал печати поля"""
    print('  0 1 2')
    for i in range(len(PLATO)):
        print(i, *PLATO[i])


def check_win():
    """Функция проверки завершенности игры"""
    if any([any([all([i == PLAYERS[p][1] for i in j]) for j in PLATO]),
            any([all([i[j] == PLAYERS[p][1] for i in PLATO]) for j in range(3)]),
            all([PLATO[i][i] == PLAYERS[p][1] for i in range(3)]),
            all([PLATO[i][2 - i] == PLAYERS[p][1] for i in range(3)])]):
        print(f'Игра окончена! Победил игрок {PLAYERS[p][0]}!')
        return True
    if all([all([i != '-' for i in j]) for j in PLATO]):
        print(f'Игра окончена! Ничья!')
        return True

    return False


def check_input(hod: str):
    """Проверка корректности ввода"""
    if len(hod.split()) != 2:
        print('Введите через пробел два числа - номер строки и номер столбца!')
        return False
    if not all([i in '012' for i in hod.split()]):
        print('Вы должны ввести два числа из диапазона: 0-2')
        return False
    if PLATO[int(hod.split()[0])][int(hod.split()[1])] != '-':
        print('Эта клетка уже занята, введите координаты другой клетки')
        return False
    return int(hod.split()[0]), int(hod.split()[1])


def main():
    """Пользовательский интерфейс"""
    global p
    print('Это игра "Крестики - нолики"\nПервыми ходят "Крестики"')
    print_plato()
    while not check_win():
        p = p * -1
        while True:
            h = input(
                f'Ход игрока {PLAYERS[p][0]} \nВведите координаты клетки, в которую делаете ход в формате "номер_строки номер_столбца"')
            x_y = check_input(h)
            if type(x_y) == tuple:
                break
        PLATO[x_y[0]][x_y[1]] = PLAYERS[p][1]
        print_plato()


main()
