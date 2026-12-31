from mnk_teamprojekt.Player import Player, HumanPlayer, RandomPlayer, SmartPlayer
from mnk_teamprojekt.Board import Board
from mnk_teamprojekt.Game import Game


# new = HumanPlayer()
# #new2 = HumanPlayer()
# rand = RandomPlayer()
# rand2 = RandomPlayer()
# smart = SmartPlayer()

#b = Board(7, 7, 3)
#new_board = Board(5,5,3)
# b = Board(7, 7, 3)
# print(b.array)
#game = Game(new, new2, 5,5,3)
# game = Game(rand, new, 8,10,3)
# game.start()
#movem = new.choose_move(game.board)
#game.board.place(new, movem)
#game.board.display()
# b.place(2, 2, 1)
# b.place(2, 3, 2)
# b.display()


# print(choice1, type(choice1))
def choose_player(player_number):
    while True: 
        print(f"Select Player {player_number} (enter a number): ")
        print("1: HumanPlayer ")
        print("2: RandomPlayer ")
        print("3: SmartPlayer ")

        try:
            choice1 = int(input())
        except ValueError:
            print("Please only enter a number")
            continue
        if choice1 == 1:
            return HumanPlayer()
            
        elif choice1 == 2:
            return RandomPlayer()
            
        elif choice1 == 3:
            return SmartPlayer()
            
        else:
            print("Invalid input, please enter 1, 2 or 3")
player1 = choose_player(1)
player2 = choose_player(2)

def ask_number(platzhalter):
    while True:
        try:
            number = int(input(platzhalter))
            return number
        except ValueError:
            print("Please enter a number")
m = ask_number("Enter number of rows: ")
n = ask_number("Enter number of columns: ")
k = ask_number("Enter win condition: ")

game = Game(player1, player2, m, n, k)
game.start()     
            


    





