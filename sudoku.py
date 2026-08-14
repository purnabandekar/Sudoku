import tkinter as tk
from tkinter import messagebox


# ---------------- SUDOKU FUNCTIONS ----------------

def is_valid(board, row, col, num):

    # Check row
    for i in range(9):
        if board[row][i] == num:
            return False

    # Check column
    for i in range(9):
        if board[i][col] == num:
            return False

    # Check 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):

            if board[i][j] == num:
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


# ---------------- SOLVE BUTTON ----------------

def solve():

    board = []

    try:

        for row in range(9):

            current_row = []

            for col in range(9):

                value = cells[row][col].get()

                if value == "":
                    current_row.append(0)

                elif value.isdigit() and 1 <= int(value) <= 9:
                    current_row.append(int(value))

                else:
                    raise ValueError

            board.append(current_row)

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Enter only numbers from 1 to 9."
        )

        return

    if solve_sudoku(board):

        for row in range(9):
            for col in range(9):

                cells[row][col].delete(0, tk.END)

                cells[row][col].insert(
                    0,
                    str(board[row][col])
                )

                cells[row][col].config(
                    fg="green"
                )

    else:

        messagebox.showerror(
            "Error",
            "This Sudoku has no solution."
        )


# ---------------- CLEAR BUTTON ----------------

def clear_board():

    for row in range(9):
        for col in range(9):

            cells[row][col].delete(0, tk.END)

            cells[row][col].config(
                fg="black"
            )


# ================= MAIN WINDOW =================

root = tk.Tk()

root.title("Sudoku Solver")

root.geometry("600x750")

root.resizable(False, False)

root.configure(bg="#160B3B")


# ================= TITLE =================

title = tk.Label(
    root,
    text="🧩 Sudoku Solver",
    font=("Arial", 30, "bold"),
    bg="#160B3B",
    fg="white"
)

title.pack(pady=(25, 5))


subtitle = tk.Label(
    root,
    text="Enter the Sudoku puzzle and solve it automatically",
    font=("Arial", 12),
    bg="#160B3B",
    fg="#C4B5FD"
)

subtitle.pack(pady=(0, 20))


# ================= SUDOKU GRID =================

grid_frame = tk.Frame(
    root,
    bg="black",
    padx=5,
    pady=5
)

grid_frame.pack()


# Store input cells
cells = []


for row in range(9):

    current_row = []

    for col in range(9):

        cell = tk.Entry(
            grid_frame,
            width=2,
            font=("Arial", 22, "bold"),
            justify="center",
            relief="solid",
            bd=1
        )

        cell.grid(
            row=row,
            column=col,
            padx=(1 if col % 3 != 2 else 4),
            pady=(1 if row % 3 != 2 else 4),
            ipadx=7,
            ipady=5
        )

        current_row.append(cell)

    cells.append(current_row)


# ================= BUTTONS =================

button_frame = tk.Frame(
    root,
    bg="#160B3B"
)

button_frame.pack(pady=30)


solve_button = tk.Button(
    button_frame,
    text="SOLVE SUDOKU",
    command=solve,
    font=("Arial", 13, "bold"),
    bg="#7C3AED",
    fg="white",
    relief="flat",
    cursor="hand2"
)

solve_button.grid(
    row=0,
    column=0,
    padx=10,
    ipadx=20,
    ipady=10
)


clear_button = tk.Button(
    button_frame,
    text="CLEAR BOARD",
    command=clear_board,
    font=("Arial", 13, "bold"),
    bg="#374151",
    fg="white",
    relief="flat",
    cursor="hand2"
)

clear_button.grid(
    row=0,
    column=1,
    padx=10,
    ipadx=20,
    ipady=10
)


# ================= INSTRUCTION =================

instruction = tk.Label(
    root,
    text="Enter numbers from 1 to 9.\nLeave empty cells blank.",
    font=("Arial", 12),
    bg="#160B3B",
    fg="#A78BFA"
)

instruction.pack(pady=10)


root.mainloop()