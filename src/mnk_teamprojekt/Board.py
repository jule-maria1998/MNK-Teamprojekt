import numpy as np

class Board():

    def __init__(self,m, n ,k): #m:zeilen n: spalten k:wincon
        self.m = m
        self.n = n
        self.k = k
        self.array = np.zeros((n, m), dtype=int)
        

    def place(self, row, col, player_number):
        if self.array[row, col] != 0:
            raise ValueError("The field is already occupied")
        self.array[row, col] = player_number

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
        pass

b = Board(7, 7, 3)
print(b.array)