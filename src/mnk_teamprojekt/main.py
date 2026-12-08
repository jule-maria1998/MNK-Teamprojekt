from Player import *
from Board import *
from game import *

new = HumanPlayer(2)
new2 = HumanPlayer(1)

#b = Board(7, 7, 3)
#new_board = Board(5,5,3)
# b = Board(7, 7, 3)
# print(b.array)
game = Game(new, new2, 5,5,3)
game.start()
movem = new.choose_move(b)
print(movem)
b.place(movem[0], movem[1], 1)
b.display()
# b.place(2, 2, 1)
# b.place(2, 3, 2)
# b.display()
