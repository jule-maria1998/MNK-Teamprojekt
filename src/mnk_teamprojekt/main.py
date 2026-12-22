from mnk_teamprojekt.Player import Player, HumanPlayer, RandomPlayer, SmartPlayer
from mnk_teamprojekt.Board import Board
from mnk_teamprojekt.Game import Game


new = HumanPlayer()
#new2 = HumanPlayer()
rand = RandomPlayer()
rand2 = RandomPlayer()
smart = SmartPlayer()

#b = Board(7, 7, 3)
#new_board = Board(5,5,3)
# b = Board(7, 7, 3)
# print(b.array)
#game = Game(new, new2, 5,5,3)
game = Game(rand, new, 10,10,3)
game.start()
#movem = new.choose_move(game.board)
#game.board.place(new, movem)
#game.board.display()
# b.place(2, 2, 1)
# b.place(2, 3, 2)
# b.display()
