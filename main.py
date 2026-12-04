
import customtkinter as ctk
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Minesweeper")
app.geometry("500x550")
app.resizable(False, False)

SIZE = 5
MINES = 5

mines = set()
opened = set()
buttons = []
game_over = False
score = 0

title = ctk.CTkLabel(
    app,
    text="MINESWEEPER",
    font=("Arial", 28, "bold")
)
title.pack(pady=15)

info = ctk.CTkLabel(
    app,
    text="Opened: 0",
    font=("Arial", 18)
)
info.pack(pady=5)

result = ctk.CTkLabel(
    app,
    text="",
    font=("Arial", 20, "bold")
)
result.pack(pady=5)

frame = ctk.CTkFrame(app)
frame.pack(pady=15)


def count_mines(row, col):
    count = 0

    for r in range(row - 1, row + 2):
        for c in range(col - 1, col + 2):
            if (r, c) in mines:
                count += 1

    return count


def open_cell(row, col):
    global score, game_over

    if game_over or (row, col) in opened:
        return

    opened.add((row, col))

    button = buttons[row][col]

    if (row, col) in mines:
        button.configure(text="💣", fg_color="red")
        game_over = True
        result.configure(text="GAME OVER!", text_color="red")

        for r, c in mines:
            buttons[r][c].configure(
                text="💣",
                fg_color="red"
            )

        return

    count = count_mines(row, col)

    button.configure(
        text=str(count) if count else "",
        fg_color="#34495e",
        state="disabled"
    )

    score += 1
    info.configure(text=f"Opened: {score}")

    if score == SIZE * SIZE - MINES:
        game_over = True
        result.configure(text="YOU WIN!", text_color="green")


def new_game():
    global mines, opened, buttons, score, game_over

    mines = set()
    opened = set()
    buttons = []
    score = 0
    game_over = False

    info.configure(text="Opened: 0")
    result.configure(text="")

    for widget in frame.winfo_children():
        widget.destroy()

    while len(mines) < MINES:
        mines.add((
            random.randint(0, SIZE - 1),
            random.randint(0, SIZE - 1)
        ))

    for r in range(SIZE):
        row_buttons = []

        for c in range(SIZE):
            button = ctk.CTkButton(
                frame,
                text="?",
                width=65,
                height=65,
                font=("Arial", 20, "bold"),
                command=lambda r=r, c=c: open_cell(r, c)
            )

            button.grid(
                row=r,
                column=c,
                padx=3,
                pady=3
            )

            row_buttons.append(button)

        buttons.append(row_buttons)


restart = ctk.CTkButton(
    app,
    text="New Game",
    command=new_game
)
restart.pack(pady=15)

new_game()

app.mainloop()
