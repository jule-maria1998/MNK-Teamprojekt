from mnk_teamprojekt.Player import Player
from mnk_teamprojekt.Board import Board

class Game:
    def __init__(self, player1: Player, player2: Player, m: int, n: int, k: int):
        self.player1 = player1
        self.player1.set_playerNr(1)
        self.player2 = player2
        self.player2.set_playerNr(2)
        self.board = Board(m, n, k)
    
    def start(self):
        print(f"Die Spieler {self.player1.name} und {self.player2.name} sind bereit!")
        print("Das Spiel startet jetzt:")
        self.board.display()
        self.game_loop()
    
    def game_loop(self):
        winner = None
        while winner == None:
            
            move_tupel =  self.player1.choose_move(self.board)
            self.board.place(self.player1, move_tupel)
            #print(f"{self.player1.name} hat den Zug {Player.tupel_to_char(move_tupel)} gewählt")
            self.board.display()
            winner = self.board.winner()
            if winner != None:
                break
            if not self.board.has_valid_cells():        #prüft ob es noch freie Plätze im Game gibt
                print("Keins Gewinner!")
                break
            move_tupel = self.player2.choose_move(self.board)
            self.board.place(self.player2, move_tupel)
           # print(f"{self.player2.name} hat den Zug {Player.tupel_to_char(move_tupel)} gewählt")
            self.board.display()
            winner = self.board.winner()
        print("-" * 25)
        print("Das Spiel ist vorbei!")
        if winner == 1:
            print(f"Spieler 1 ({self.player1.name}) hat gewonnen")
        elif winner == 2:
            print(f"Spieler 2 ({self.player2.name}) hat gewonnen")
        else:
            print("LOL")
