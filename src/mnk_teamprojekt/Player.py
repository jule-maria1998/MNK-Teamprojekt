from mnk_teamprojekt import Board
from mnk_teamprojekt import Game
import numpy as np
import copy

class Player:
    converion_char_to_num = {"a":0,"b":1,"c":2,"d":3,"e":4,"f":5,"g":6,"h":7,"i":8,"j":9,"k":10}
    def __init__(self, name):
        self.name = name
        self.player_number = None
        self.opponent = None

    @staticmethod
    def char_to_tuple(move):
        try:
            return int(move[1])-1,Player.converion_char_to_num[move[0]]
        except KeyError:
                print("Du hrsn nimm ne vernümpftige number")
                return 11,11
                
    @staticmethod
    def isvalid(move, b: Board):
        if not isinstance(move[0], int):
            return False
        if move[0] > b.array.shape[0]-1 or move[1] > b.array.shape[1]-1:
            return False
        return True
        
        
    def choose_move(self, move):
        print(f"{self.player_number}:{self.name}, dein Schritt ist{move}")
        return move
         

    def set_playerNr(self, nr):
        self.player_number = nr
        self.opponent = 3 - nr


class HumanPlayer(Player):
    def __init__(self):
        name_input= input("Wie heißt du?>>")
        super().__init__(name_input)
    def choose_move(self, board: Board):
<<<<<<< Updated upstream
        move = input("Wohin willst du gehen?>>")
=======
        move = input(f"{self.name}, wohin willst du gehen?>>")
        try:
            move_tuple = Player.char_to_tuple(move)
        except (KeyError, IndexError, ValueError):                #hallo (._.) ich behandel jetzt den fehler
            print("Gott, HILFE!")
            return self.choose_move(board)
>>>>>>> Stashed changes
        
        move_tuple = Player.char_to_tuple(move)
        if  Player.isvalid(move_tuple, board):
            if board.array[move_tuple] == 0:
                return super().choose_move(move_tuple)
            else:
                print("Du Bassi")
                return self.choose_move(board)
        return self.choose_move(board)
        
        
import random
class RandomPlayer(Player):
    def __init__(self):
            super().__init__("RandomPlayer")

    def choose_move(self, board: Board):
        while True:
            spalte = random.randint (0, board.m -1)
            zeile = random.randint(0, board.n -1)
            if board.array[(spalte, zeile)] == 0:
                return (spalte,zeile)


class SmartPlayer(Player):
    def __init__(self):
        super().__init__("SmartPlayer")
        
    def choose_move(self, board: Board):
     # 1. Sofort gewinnen
        for i, j in zip(*np.where(board.array == 0)):
            temp = copy.deepcopy(board)
            temp.array[i, j] = self.player_number

            if temp.winner() == self.player_number:
                return i, j

        # 2. Gegnerischen Gewinn verhindern
        for i, j in zip(*np.where(board.array == 0)):
            temp = copy.deepcopy(board)
            temp.array[i, j] = self.opponent

            if temp.winner() == self.opponent:
                return i, j

        # 3. Zufälliges freies Feld
        empty = list(zip(*np.where(board.array == 0)))

        if empty:
            return random.choice(empty)

        return None


    def lfWinLoss(self):
        pass
    
    
#gewinncondition mit faltung herausfinden