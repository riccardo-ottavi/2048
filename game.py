from enum import Enum
import random


class Direction(Enum):
    UP = 1
    RIGHT = 2
    DOWN = 3
    LEFT = 4


class Game:
    def __init__(self):
        """
        Inizializza una nuova partita chiamando il metodo restart. 
        """
        self.restart()

    def restart(self):
        """
        Resetta la board, lo score e aggiunge due numeri casuali.
        """
        self.board = self._make_matrix()
        self.score = 0
        self.ended = False
        self._fill_random()
        self._fill_random()

    def receive_command(self, direction):
        """ 
        Rappresenta una finestra per ricevere comandi.
        In seguito, se la board non è piena, procede a generare un valore (2 o 4) in una posizione casuale.
        """
        if direction == Direction.UP:
            self._swipe_up()
        elif direction == Direction.RIGHT:
            self._swipe_right()
        elif direction == Direction.DOWN:
            self._swipe_down()
        elif direction == Direction.LEFT:
            self._swipe_left()

        if self._is_board_full():
            self.ended = True
        else:
            self._fill_random()

    def _swipe_up(self):
        """ 
        _swipe_left_row su matrice trasposta.
        """
        temp = self._transpose(self.board)
        temp = [self._swipe_left_row(row) for row in temp]
        self.board = self._transpose(temp)

    def _swipe_down(self):
        """ 
        Transpose sul mirror e poi mirror sul transpose.
        """
        temp = self._mirror(self._transpose(self.board))
        temp = [self._swipe_left_row(row) for row in temp]
        self.board = self._transpose(self._mirror(temp))

    def _swipe_right(self):
        """
        Si sfrutta il metodo mirror per utilizzare _swipe_left_row.
        """
        temp = self._mirror(self.board)
        temp = [self._swipe_left_row(row) for row in temp]
        self.board = self._mirror(temp)

    def _swipe_left(self):
        """
        Chiama uno _swipe_left_row su ogni riga della matrice (4 volte).
        """
        self.board = [self._swipe_left_row(row) for row in self.board]

    def _transpose(self, board):
        """
        Ritorna una versione trasposta della matrice.
        """
        return [list(row) for row in zip(*board)]

    def _mirror(self, board):
        """
        Ritorna una versione specchiata della matrice.
        """
        return [row[::-1] for row in board]

    def _swipe_left_row(self, input_row):
        """ 
       Restituisce l'operazione swipe left sulla riga data come input.
        """
        output_row = [0, 0, 0, 0]
        j = 0

        for elem in input_row:
            if elem != 0:
                if output_row[j] == 0:
                    output_row[j] = elem
                elif output_row[j] == elem:
                    output_row[j] *= 2
                    self.score += output_row[j]
                    j += 1
                else:
                    j += 1
                    output_row[j] = elem
        return output_row

    def is_ended(self):
        """
        Restituisce True se la partita è finita.
        """
        return self.ended

    def get_board(self):
        """
        Restituisce una rappresentazione immutabile della board di gioco.
        """
        return tuple(tuple(row) for row in self.board)

    def get_score(self):
        """
        Restituisce lo score corrente della partita.
        """
        return self.score

    def _make_matrix(self):
        """
        Restituisce una nuova matrice 4x4 inizializzata con zeri.
        """
        return [[0] * 4 for _ in range(4)]

    def _fill_random(self):
        """
        Inserisce un numero (2 o 4) in una cella vuota della matrice.
        Se non è presente uno spazio vuoto la funzione cicla all'infinito.
        """
        i = random.choice([0, 1, 2, 3])
        j = random.choice([0, 1, 2, 3])
        if self.board[i][j] == 0:
            num = random.choice([2, 4])
            self.board[i][j] = num
        else:
            self._fill_random()
    
    def _is_board_full(self):
        """ 
        Ispeziona la matrice in cerca di spazi vuoti
        """
        for i in range(4):
            for j in range(4):
                if self.board[i][j] == 0:
                    return False
        return True