import numpy as np
from mnk_teamprojekt import Player


class Board():

    def __init__(self,m:int , n: int ,k: int): #m:zeilen n: spalten k:wincon
        self.m = m
        self.n = n
        self.k = k
        self.array = np.zeros((m, n), dtype=int)
        

    def place(self, player: Player, move: tuple):
                                                # --> brauchen den error gar nicht gar nicht, ist ja im HumanPlayer
        self.array[move] = player.player_number

    def display(self):
        symbole_for_wert = {0: ".", 1: "X", 2: "O"}
        spalten_buchstaben = "abcdefghij"

        #--Header
        print("   ", end="") #ecke oben links

        for i in range(self.n):
            print(spalten_buchstaben[i], end=" ")
        print()

        #--Reihen
        for row in range(self.m):

            print(f"{row + 1:2}", end= " ")

            for cell in self.array[row]:
                print(symbole_for_wert[cell], end=" ")
            print()

    def has_valid_cells(self):      #schaut ob noch 0-en da sind
        if 0 not in self.array:
            return False
        return True
            
    def winner(self):

        directions = [
            (0, 1),    # Horizontal
            (1, 0),    # Vertikal
            (1, 1),    # Diagonal rechts
            (1, -1)    # Diagonal links
        ]

        for i in range(self.m):
            for j in range(self.n):
                player = self.array[i, j]

                if player == 0:
                    continue

                for di, dj in directions:
                    end_i = i + (self.k - 1) * di
                    end_j = j + (self.k - 1) * dj

                    if 0 <= end_i < self.m and 0 <= end_j < self.n:
                        if all(
                            self.array[i + x * di, j + x * dj] == player
                            for x in range(self.k)
                        ):
                            return player

        return None

    