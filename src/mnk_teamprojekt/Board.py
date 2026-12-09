import numpy as np
import Player


class Board():

    def __init__(self,m, n ,k): #m:zeilen n: spalten k:wincon
        self.m = m
        self.n = n
        self.k = k
        self.array = np.zeros((n, m), dtype=int)
        

    def place(self, player: Player, move):
        if self.array[tuple(move)] != 0:
            raise ValueError("The field is already occupied")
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
            
    def winner(self):
        k = self.k
        board = self.array
        n, m = self.n, self.m

        directions = [
            (0, 1),    # Horizontal
            (1, 0),    # Vertikal
            (1, 1),    # Diagonal rechts
            (1, -1)    # Diagonal links
        ]

        for i in range(n):
            for j in range(m):
                player = board[i, j]

                if player == 0:
                    continue

                for di, dj in directions:
                    end_i = i + (k - 1) * di
                    end_j = j + (k - 1) * dj

                    if 0 <= end_i < n and 0 <= end_j < m:
                        if all(
                            board[i + x * di, j + x * dj] == player
                            for x in range(k)
                        ):
                            return player

        return None