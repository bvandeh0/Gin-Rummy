from test.assets.testing_base import *
import CardGames as cardgames

def test_game_finish_1():
    Player1 = Player("Player1")
    Player2 = Player("Player2")
    players = [Player1, Player2]
    Player1.addPoints(10)
    Player2.addPoints(5)
    assert cardgames.gameFinish(players) == False
    Player1.addPoints(90)
    assert cardgames.gameFinish(players) == True

def test_game_finish_2():
    Player1 = Player("Player1")
    Player2 = Player("Player2")
    Player3 = Player("Player3")
    Player1.addPoints(10)
    Player2.addPoints(105)
    Player3.addPoints(75)
    players = [Player1, Player2, Player3]
    assert cardgames.gameFinish(players) == True
