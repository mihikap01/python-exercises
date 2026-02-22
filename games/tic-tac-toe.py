row_1 = [0, 1, 2]
row_2 = [0, 1, 2]
row_3 = [0, 1, 2]

board = [row_1, row_2, row_3]

going = 'X'

def check_horiz_win():
    for row in board:
        if len(set(row)) == 1:
            return True, row[0]
    return False

def check_vert_win():
    for column_number in range(3):
        if type(row_1[column_number]) == int:
            continue
        if row_1[column_number] == row_2[column_number] == row_3[column_number]:
            return True, row_1[column_number]
    return False

def check_diag_win():
    if row_1[0] == row_2[1] == row_3[2]:
        return True, row_1[0]
    if row_3[0] == row_2[1] == row_1[2]:
        return True,  row_3[0]
    return False

while True:
    someone_wins = check_horiz_win() or check_vert_win() or check_diag_win()
    if someone_wins:
        print(someone_wins[1], "wins")
        break
    for row in board:
        print(row)
    while True:
        row = input("Pick a row (1, 2 or 3): ")
        column = input("Pick a column (0, 1 or 2): ")
        while row == "":
            row = input("Pick a row (1, 2 or 3): ")
        while column == "":
            column = input("Pick a column (0, 1 or 2): ")
        row = int(row)
        column = int(column)
        while row < 1 or row > 3:
            row = input("Pick a row (1, 2 or 3): ")
        while column < 0 or column > 2:
            column = input("Pick a column (0, 1 or 2): ")
        if str(board[row - 1][column]) in 'XO':
            print("Sorry, that space is taken")
        else:
            break
    board[row - 1][column] = going
    if going == 'X':
        going = 'O'
    else:
        going = 'X'




