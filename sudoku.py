from random import shuffle, sample

SIZE = 9
SUBGRID_SIZE = 3

def empty_board():
    return [[0 for i in range(SIZE)] for _ in range(SIZE)]

def is_valid(board, row, col, num):
    # num in row
    if num in board[row]:
        return False 

    # num in column
    for i in range(SIZE):
        if board[i][col] == num:
            return False

    # num in subgrid 3х3
    start_row_idx = row - row % SUBGRID_SIZE
    start_col_idx = col - col % SUBGRID_SIZE

    for i in range(SUBGRID_SIZE):
        for j in range(SUBGRID_SIZE):
            if num == board[start_row_idx + i][start_col_idx + j]:
                return False

    return True

def generate_full_puzzle(board):
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] == 0:
                nums = list(range(1, 10))
                shuffle(nums)

                for num in nums:
                    if is_valid(board, i, j, num):
                        board[i][j] = num
                        if generate_full_puzzle(board):
                            return True
                        else:
                            board[i][j] = 0
                
                return False
    return True

def remove_items(board, difficulty=40):
    idxs = []
    for i in range(SIZE):
        for j in range(SIZE):
            idxs.append((i,j))
    idxs_to_remove = sample(idxs, difficulty)
    for i, j in idxs_to_remove:
        board[i][j] = 0
    return board

def print_board(board):
    for i in range(SIZE):
        if i == 3 or i == 6:
            print('-'*21)
        for j in range(SIZE):
            if j > 0 and j % 3 == 0:
                print('|', end=' ')
            value = board[i][j]
            if value:
                print(value, end=' ')
            else:
                print(' ', end=' ')
                
            if j == 8:
                print()
    return


if __name__ == '__main__':
    board = empty_board()
    generate_full_puzzle(board)
    board = remove_items(board)
    print_board(board)
