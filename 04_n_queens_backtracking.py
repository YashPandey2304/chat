def display_board(board) :
    n = len(board)
    for i in range(n) :
        for j in range(n):
            print(board[i][j], end=" ")
        print()
    print()

def is_safe(board, row, col) :
    n = len(board)

    # check upper column
    for i in range(row) :
        if(board[i][col] == 'Q') :
            return False 

    # check left diagonal
    i = row - 1
    j = col - 1
    while( i >= 0) and (j >= 0) :
        if(board[i][j] == 'Q') :
            return False
        i -= 1
        j -= 1
    
    # check right diagonal
    i = row - 1
    j = col + 1
    while(i >= 0) and (j < n):
        if(board[i][j] == 'Q') :
            return False
        i -= 1
        j += 1
    return True 


def solve_n_queen(board, row, n) :
    # base condition
    if row == n:
        print("\nSolution Found --> ")
        display_board(board)
        return True
    
    for col in range(n) :
        if(is_safe(board,row,col)) :
            board[row][col] = 'Q'
            if solve_n_queen(board, row+1, n) :
                return True
            board[row][col] = "."
    
    return False


def main() :

    n = int(input("Enter no of queens : "))
    board = [['.'] * n for i in range(n)]

    solve_n_queen(board,0,n)
   
main()