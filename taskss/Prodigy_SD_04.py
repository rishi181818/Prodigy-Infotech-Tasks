import tkinter as tk
from tkinter import messagebox


def is_valid(board, row, col, num):
   
    for x in range(9):
        if board[row][x] == num:
            return False

    
    for x in range(9):
        if board[x][col] == num:
            return False

    
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
    return True


def solve_sudoku(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve_sudoku(board):
                            return True
                        board[row][col] = 0
                return False
    return True



class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")

        self.entries = [[None for _ in range(9)] for _ in range(9)]

        
        for i in range(9):
            for j in range(9):
                e = tk.Entry(root, width=3, font=("Arial", 18), justify="center")
                e.grid(row=i, column=j, padx=2, pady=2, ipady=5)

                
                if i % 3 == 0 and i != 0:
                    e.grid(pady=(10, 2))
                if j % 3 == 0 and j != 0:
                    e.grid(padx=(10, 2))

                self.entries[i][j] = e

        
        solve_btn = tk.Button(root, text="Solve", command=self.solve)
        solve_btn.grid(row=9, column=0, columnspan=4, pady=10)

        clear_btn = tk.Button(root, text="Clear", command=self.clear)
        clear_btn.grid(row=9, column=5, columnspan=4, pady=10)

    def get_board(self):
        board = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get()
                if val == "":
                    row.append(0)
                else:
                    try:
                        row.append(int(val))
                    except ValueError:
                        messagebox.showerror("Error", "Please enter only numbers 1-9")
                        return None
            board.append(row)
        return board

    def set_board(self, board):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)
                if board[i][j] != 0:
                    self.entries[i][j].insert(0, str(board[i][j]))

    def solve(self):
        board = self.get_board()
        if board is None:
            return
        if solve_sudoku(board):
            self.set_board(board)
        else:
            messagebox.showinfo("Sudoku Solver", "No solution exists!")

    def clear(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)



if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
