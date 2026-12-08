import Board
import Game

class Player:
    def __init__(self, name):
        self.name = name
        self.player_number = None

    @staticmethod          
    def char_to_tuple(move):
        try:
            converion_char_to_num = {"a":0,"b":1,"c":2,"d":3,"e":4,"f":5,"g":6,"h":7,"i":8,"j":9,"k":10}
            return int(move[1])-1,converion_char_to_num[move[0]]
        except KeyError:
                print("Du hrsn nimm ne vernümpftige number")

    
    def choose_move(self, move):
        print(f"{self.player_number}:{self.name}, dein Schritt ist{move}")
        return move
         

    def set_playerNr(self, nr):
        self.player_number = nr


class HumanPlayer(Player):
    def __init__(self):
        name_input= input("Wie heißt du?>>")
        super().__init__(name_input)
    def choose_move(self, board: Board):
        move = input("Wohin willst du gehen?>>")
        move_tuple = Player.char_to_tuple(move)
        if board.array[move_tuple] == 0:
            return super().choose_move(move_tuple)
        else:
            self.choose_move(board)
        
        
        
import random
class RandomPlayer(Player):
    def __init__(self):
            super().__init__("RandomPlayer")

    def choose_move(self):
        buchstaben = "abcdefghij"
        spalte = buchstaben[random.randint(0, 9)]
        zeile = random.randint(1, 10)
        move = spalte + str(zeile)
        return move

    
class SmartPlayer(Player):
    def __init__(self):
        super().__init__("SmartPlayer")
    def choose_move(self, board):
        #board array 
        move = (1,1)
        return super().choose_move(move)

#gewinncondition mit faltung herausfinden