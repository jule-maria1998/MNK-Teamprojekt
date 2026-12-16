from mnk_teamprojekt import Player
import pytest

def test_new_human_player(monkeypatch):
    humananswer = iter("test")
    monkeypatch.setattr("builtins.input",lambda _: "humanplayer")
    new = Player.HumanPlayer()
    assert new.name == "humanplayer"
    assert new.player_number is None
    assert new.opponent is None
    assert new.choose_move("3b") == (1,2)