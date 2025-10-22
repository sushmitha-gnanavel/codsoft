import tkinter as tk
root = tk.Tk()
root.title("Tic Tac Toe")

btns = []
current_player = ["X"]
status_label = tk.Label(root, text="Player X's turn")
status_label.grid(row=3, column=0, columnspan=3)


def check_win(symbol):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],  
        [0,3,6], [1,4,7], [2,5,8], 
        [0,4,8], [2,4,6]           
    ]
    return any(all(btns[i]["text"] == symbol for i in combo) for combo in win_combos)

def disable_all():
    for btn in btns:
        btn["state"] = "disabled"

def on_click(i):
    if btns[i]["text"] == "":
        btns[i]["text"] = current_player[0]
        btns[i]["state"] = "disabled"
        if check_win(current_player[0]):
            status_label.config(text=f"Player {current_player[0]} wins!")
            disable_all()
        elif all(btn["text"] != "" for btn in btns):
            status_label.config(text="It's a draw!")
        else:
            current_player[0] = "O" if current_player[0] == "X" else "X"
            status_label.config(text=f"Player {current_player[0]}'s turn")
def restart_game():
    for btn in btns:
        btn.config(text="", state="normal")
    current_player[0] = "X"
    status_label.config(text="Player X's turn")

for i in range(9):
    btn = tk.Button(root, text="", font=("Arial", 24), width=5, height=2,
                    command=lambda i=i: on_click(i))
    btn.grid(row=i//3, column=i%3)
    btns.append(btn)
restart_btn = tk.Button(root, text="Restart", font=("Arial", 12), command=restart_game)
restart_btn.grid(row=4, column=0, columnspan=3, pady=10)
root.mainloop()