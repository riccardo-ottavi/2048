import tkinter as tk
from tkinter import messagebox
from game import Game, Direction


class View:
    COLORS = {
        0: ("#000", "#beafa0"),
        2: ("#756c63", "#eee4da"),
        4: ("#756c63", "#eee2ce"),
        8: ("#f9f7f2", "#f3b27e"),
        16: ("#f9f7f2", "#f6976b"),
        32: ("#f9f7f2", "#f77e68"),
        64: ("#f9f7f2", "#f76147"),
        128: ("#f9f7f2", "#efcf6a"),
        256: ("#f9f7f2", "#efcf6a"),
        512: ("#f9f7f2", "#eed278"),
        1024: ("#f9f7f2", "#eecf6b"),
        2048: ("#f9f7f2", "#eecd5f"),
        "other": ("#f9f7f2", "#3d3b33"),
    }

    def __init__(self, game):
        """
        Inizializza la finestra di gioco e altri elementi dell'interfaccia.
        """
        self.game = game
        self.window = tk.Tk()

        self.window.title("2048")
        self.window.resizable(False, False)
        self.window.config(background="#faf8ef")
        
        status_frame = tk.Frame(self.window, background="#faf8ef")
        status_frame.grid(row=0, column=0)

        restart_button = tk.Button(
            status_frame,
            text="Restart",
            width=6,
            bg="#f65e3d",
            activebackground="#f65e3d",
            fg="#f9f7f2",
            activeforeground="#f9f7f2",
            borderwidth=0,
            font=("Roboto", 12),
            command=self._restart
        )
        restart_button.grid(row=1, column=0)

        self.score_label = tk.Label(status_frame, background="#faf8ef", font=("Roboto", 12))
        self.score_label.grid(row=0, column=0)

        game_frame = tk.Frame(self.window, bg="#a49381", padx=2, pady=2)
        game_frame.grid(row=1, column=0)

        for i in range(4):
            game_frame.grid_columnconfigure(i, weight=1)
            game_frame.grid_rowconfigure(i, weight=1)

        self.cells = []
        for i in range(4):
            row = []
            for j in range(4):
                cell = tk.Frame(game_frame, width=100, height=100)
                cell.grid_propagate(False)
                cell.grid_columnconfigure(0, weight=1)
                cell.grid_rowconfigure(0, weight=1)
                cell.grid(row=i, column=j, padx=2, pady=2)
                label_cell = tk.Label(cell, font=("Roboto", 24))
                label_cell.grid(row=0, column=0, sticky="WESN")
                row.append(label_cell)
            self.cells.append(row)

    def run(self):
        """
        Avvia il loop principale della finestra e assegna la funzione _key_pressed alla pressione dei tasti
        """
        self.window.bind("<Key>", self._key_pressed)
        self._paint()
        self.window.mainloop()

    def _key_pressed(self, event):
        """
        Gestisce gli eventi generati dalla pressione dei tasti e chiama i metodi corrispondenti di game 
        per eseguire le azioni desiderate
        """
        if event.keysym == "Up":
            self.game.receive_command(Direction.UP)
        elif event.keysym == "Down":
            self.game.receive_command(Direction.DOWN)
        elif event.keysym == "Left":
            self.game.receive_command(Direction.LEFT)
        elif event.keysym == "Right":
            self.game.receive_command(Direction.RIGHT)
        else:
            return
        self._paint()
        if self.game.is_ended():
            messagebox.showinfo(
                title="Hai perso!",
                message="Punteggio finale: " + str(self.game.get_score()),
            )

    def _paint(self):
        """
        Aggiorna visivamente la board di gioco e lo score sulla finestra.
        """
        board = self.game.get_board()
        score = self.game.get_score()
        for i in range(4):
            for j in range(4):
                num = board[i][j]
                self.cells[i][j]["text"] = str(num) if num != 0 else ""
                fg, bg = View.COLORS[num if num in View.COLORS else "other"]
                self.cells[i][j]["fg"] = fg
                self.cells[i][j]["bg"] = bg
        self.score_label["text"] = "Score: " + str(score)

    def _restart(self):
        """inizializza una nuova partita e aggiorna la visualizzazione.
        """
        self.game.restart()
        self._paint()


if __name__ == "__main__":
    game = Game()
    view = View(game)
    view.run()
