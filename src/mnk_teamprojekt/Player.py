from mnk_teamprojekt.Board import *
from mnk_teamprojekt.Game import *
import numpy as np
import copy
import time

class Player:

    conversion_char_to_num = {"a":0,"b":1,"c":2,"d":3,"e":4,"f":5,"g":6,"h":7,"i":8,"j":9,"k":10}
    
    def __init__(self, name: str):
        self.name = name
        self.player_number = None
        self.opponent = None
        

    @staticmethod
    def char_to_tuple(move: str):
        num = int(move[1:])       
        return num-1,Player.conversion_char_to_num[move[0]]
         #char to tupel sollte nur einen tupel zurückgeben, der fehler wird jetzt behandelt wo er kein von uns erfundenes tupel benötigt
    
    @staticmethod
    def tupel_to_char(move: tuple):
        for k, v in Player.conversion_char_to_num.items():
            if v == move[1]:
                return k + str(move[0]+1)

    @staticmethod
    def isvalid_tupel(move, b: Board):            
        if move[0] > b.array.shape[0]-1 or move[1] > b.array.shape[1]-1:
            print("kannst du nicht zählen?")
            return False
        return True
        
        
    def choose_move(self, move: tuple):
        print(f"{self.name} hat den Zug {Player.tupel_to_char(move)} gewählt")
        return move
         

    def set_playerNr(self, nr: int):
        self.player_number = nr
        self.opponent = 3 - nr


class HumanPlayer(Player):
    def __init__(self):
        name_input= input("Wie heißt du?>>")
        super().__init__(name_input)

    def choose_move(self, board: Board):
        while True:
            move = input(f"{self.name}, wohin willst du gehen?>>")
            try:
                move_tuple = Player.char_to_tuple(move)
            except (KeyError, IndexError, ValueError):                #hallo (._.) ich behandel jetzt den fehler
                print("Gott, HILFE!")
                continue
            
            if  Player.isvalid_tupel(move_tuple, board):
                if board.array[move_tuple] == 0:
                    return super().choose_move(move_tuple)
                else:
                    print("Kannst du nicht läisen?")
                    continue
        
        
        
import random
class RandomPlayer(Player):
    def __init__(self):
            super().__init__("RandomPlayer")

    def choose_move(self, board: Board):
        time.sleep(1)
        while True:
            spalte = random.randint (0, board.m -1)
            zeile = random.randint(0, board.n -1)
            if board.array[(spalte, zeile)] == 0:
                return super().choose_move((spalte,zeile))


class SmartPlayer(Player):
    def __init__(self):
        super().__init__("SmartPlayer")
        
    def choose_move(self, board: Board):
        time.sleep(1)
     # 1. Sofort gewinnen
        for i, j in zip(*np.where(board.array == 0)):
            temp = copy.deepcopy(board)
            temp.array[i, j] = self.player_number

            if temp.winner() == self.player_number:
                return super().choose_move((int(i), int(j)))
        time.sleep(1)
        # 2. Gegnerischen Gewinn verhindern, durch das prüfen, ob der gegnerische Spieler mit dem nächsten Zug gewinnen könnte
        for i, j in zip(*np.where(board.array == 0)): # i, j gibt durch das * np..... 2 gleich lange listen mit den x und y- koordinaten zurück, welche dann durch zip zu allen möglichen tupeln zusammengefügt werden
            temp = copy.deepcopy(board)
            temp.array[i, j] = self.opponent

            if temp.winner() == self.opponent:
                return super().choose_move((int(i), int(j)))

        # 3. Zufälliges freies Feld
        empty = list(zip(*np.where(board.array == 0))) # der * steht für "gib mir aaaalles was du hast"  

        if empty:
            type_tupel= random.choice(empty)
            return super().choose_move((int(type_tupel[0]), int(type_tupel[1])))

        return None
""" 
win/block condition: winmasken k-1, ebenfalls gleich über das board slicen, bei einem möglichen block(spieler2)/win(spieler1): 4 oder eine k maske mit 6(gewinn dazwischen)
                                                                                            block(spieler1)/win(spieler2): 8 oder eine k maske mit 9 
dann müssen wir nur noch versuchen, dass der smart player seine steine vorteilsmäßig so setzt, dass er schneller zum gewinn kommen kann
 wir könnten die winmasken auch in einer eingenen funktion einbauen, damit wir diese auch hier weiter nutzen können, da wir ja bei einem mittelblock die gleichen brauchen wie die wincondition hat 
                                                                                           oder können wir das nur mit k-1 alles machen? vielleicht wenn wir den voherigen slice speichern o.O?
                                                                                            ist dann aber die frage, ob das immer eindeutig ist, müssen dann auf jeden fall viele fälle abfragen                                                                                          """
                                                                                                                                                                                                        
    # def lfWinLoss(self):
    #     pass
    
    
#gewinncondition mit faltung herausfinden


