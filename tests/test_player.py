from mnk_teamprojekt import Player, Board
import pytest

#def test_new_human_player(monkeypatch):
#    humananswer = iter("test")
#    monkeypatch.setattr("builtins.input",lambda _: "humanplayer")
#    new = Player.HumanPlayer()
#    assert new.name == "humanplayer"
#    assert new.player_number is None
#    assert new.opponent is None
#    assert new.choose_move("3b") == (1,2)
    
    #Test für die satic "char_tp_tuple" um Nutzereingaben auf richtige Umrechnung zu überprüfen
@pytest.mark.parametrize("move, expected", [
    ("a1", (0, 0)),
    ("a5", (4, 0)),
    ("b2", (1, 1)),
    ("c3", (2, 2)),
    ("k9", (8, 10)),
    ("j4", (3, 9)),
    ("e7", (6, 4)),])
def test_char_too_tuple(move, expected):
    assert Player.Player.char_to_tuple(move) == expected
    
@pytest.mark.parametrize("characters, move", [
    ("a1", (0, 0)),
    ("a5", (4, 0)),
    ("b2", (1, 1)),
    ("c3", (2, 2)),
    ("k9", (8, 10)),
    ("j4", (3, 9)),
    ("e7", (6, 4)),])
def test_tupel_to_char(characters, move):
    assert Player.Player.tupel_to_char(move) == characters
    
def test_isvalid_tupel():
    b = Board.Board(5,5,3)
    assert Player.Player.isvalid_tupel((6,0), b) == False
    assert Player.Player.isvalid_tupel((0,6), b) == False
    assert Player.Player.isvalid_tupel((1,0), b) == True
    assert Player.Player.isvalid_tupel((0,4), b) == True
    a = Board.Board(10,10,1)
    assert Player.Player.isvalid_tupel((9,9), a) == True