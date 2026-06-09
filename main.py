import tkinter as tk
from tkinter import ttk, messagebox

class SudokuSolverGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver #codevedx #internship")
        self.root.configure(bg="#2c3e50")
        
        # INCREASED HEIGHT to ensure buttons fit
        window_width = 500
        window_height = 680 
        
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        center_x = int(screen_width/2 - window_width/2)
        center_y = int(screen_height/2 - window_height/2)
        self.root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
        
        self.main_frame = tk.Frame(root, bg="#2c3e50")
        self.main_frame.pack(expand=True, pady=20)
        
        self.cells = {}
        self.create_grid()
        
        # Button Frame - explicitly added
        btn_frame = tk.Frame(root, bg="#2c3e50")
        btn_frame.pack(pady=20)
        
        style = ttk.Style()
        style.configure("TButton", font=('Arial', 12, 'bold'))
        
        ttk.Button(btn_frame, text="Solve", command=self.solve_ui).pack(side=tk.LEFT, padx=10)
        ttk.Button(btn_frame, text="Clear", command=self.clear_grid).pack(side=tk.LEFT, padx=10)
        ttk.Button(btn_frame, text="Exit", command=root.quit).pack(side=tk.LEFT, padx=10)

    def create_grid(self):
        for r in range(9):
            for c in range(9):
                # Standard Sudoku 3x3 shading logic
                bg_color = "#ecf0f1" if (r // 3 + c // 3) % 2 == 0 else "#bdc3c7"
                e = tk.Entry(self.main_frame, width=3, font=('Arial', 20), justify='center', 
                             bg=bg_color, relief="flat", borderwidth=2)
                e.grid(row=r, column=c, padx=2, pady=2, ipady=10)
                self.cells[(r, c)] = e

    def get_board(self):
        board = []
        for r in range(9):
            row = []
            for c in range(9):
                val = self.cells[(r, c)].get()
                row.append(int(val) if val.isdigit() else 0)
            board.append(row)
        return board

    def is_valid(self, board, r, c, n):
        for i in range(9):
            if board[r][i] == n or board[i][c] == n: return False
        sr, sc = 3 * (r // 3), 3 * (c // 3)
        for i in range(sr, sr + 3):
            for j in range(sc, sc + 3):
                if board[i][j] == n: return False
        return True

    def solve(self, board):
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    for n in range(1, 10):
                        if self.is_valid(board, r, c, n):
                            board[r][c] = n
                            if self.solve(board): return True
                            board[r][c] = 0
                    return False
        return True

    def solve_ui(self):
        board = self.get_board()
        if self.solve(board):
            for r in range(9):
                for c in range(9):
                    self.cells[(r, c)].delete(0, tk.END)
                    self.cells[(r, c)].insert(0, str(board[r][c]))
        else:
            messagebox.showerror("Solver Error", "No solution exists!")

    def clear_grid(self):
        for e in self.cells.values():
            e.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuSolverGUI(root)
    root.mainloop()