import sys
sys.path.append("../")
sys.path.append("../source/")

import source.CardGames as cg
import source.Player as player
from testing_base import *

# Test scoreTable when all players have different scores
def test_score_table1():
    Player1 = player.Player("Madeline",50)
    Player2 = player.Player("Arthur",70)
    Player3 = player.Player("Charles",20)
    Player4 = player.Player("B",40)
    players = [Player1, Player2, Player3, Player4]
    cg.scoreTable(players)
    cg.scoreTable(players,True)
    
# Test scoreTable when two players have the same score    
def test_score_table2():
    Player1 = player.Player("Player1",80)
    Player2 = player.Player("Player2",90)
    Player3 = player.Player("Player3",90)
    Player4 = player.Player("Player4",60)
    players = [Player1, Player2, Player3, Player4]
    cg.scoreTable(players)
    cg.scoreTable(players,True)

# Test scoreTable when all players have the same score
def test_score_table3():
    Player1 = player.Player("Player1",50)
    Player2 = player.Player("Player2",50)
    Player3 = player.Player("Player3",50)
    Player4 = player.Player("Player4",50)
    players = [Player1, Player2, Player3, Player4]
    cg.scoreTable(players)
    cg.scoreTable(players,True)

test_score_table1()
test_score_table2()
test_score_table3()