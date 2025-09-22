import sys
sys.path.append("../")
sys.path.append("../source/")

from test.assets.testing_base import *
import CardGames as cardgames

# test when Player A knocks and has less deadwood than Player B
def test_scoreKnock1():
    player1 = cardgames.Player("A")
    player1.hand = [getCard("spades", 5),getCard("Spades", 4), getCard("spades", 13),getCard("Spades", 2),getCard("spades", 3)]
    player2 = cardgames.Player("B")
    player2.hand = [getCard("clubs", 3),getCard("clubs", 10), getCard("diamonds", 1),getCard("diamonds", 2),getCard("clubs", 7)]
    scoreKnockPoints(player1, [player1,player2]) 
    assert player1.points == 13
    assert player2.points == 0

# test when Player A and Player B both have no cards (in case of Gin or Big Gin, no undercut bonus is given)
def test_scoreKnock2():
    player1 = cardgames.Player("A")
    player1.hand = []
    player2 = cardgames.Player("B")
    player2.hand = []
    scoreKnockPoints(player1, [player1,player2])
    assert player1.points == 0
    assert player2.points == 0

# test when Player A knocks and has less deadwood than Player B and Player C
def test_scoreKnock3():
    player1 = cardgames.Player("A")
    player1.hand = [getCard("spades", 5),getCard("Spades", 4), getCard("spades", 13),getCard("Spades", 2),getCard("spades", 3)]
    player2 = cardgames.Player("B")
    player2.hand = [getCard("clubs", 3),getCard("clubs", 10), getCard("diamonds", 1),getCard("diamonds", 2),getCard("clubs", 7)]
    player3 = cardgames.Player("C")
    player3.hand = [getCard("clubs", 4),getCard("diamonds", 12), getCard("diamonds", 1),getCard("diamonds", 9),getCard("clubs", 1)]
    scoreKnockPoints(player1, [player1,player2,player3])
    assert player1.points == 28 # Note player1 deadwood is 10, player2 deadwood is 23, player3 deadwood is 25
    assert player2.points == 0
    assert player3.points == 0

# test when Player B knocks and has more deadwood than Player A
def test_scoreKnock4():
    player1 = cardgames.Player("A")
    player1.hand = [getCard("spades", 5),getCard("Spades", 4), getCard("spades", 13),getCard("Spades", 2),getCard("spades", 3)]
    player2 = cardgames.Player("B")
    player2.hand = [getCard("clubs", 3),getCard("clubs", 10), getCard("diamonds", 1),getCard("diamonds", 2),getCard("clubs", 7)]
    scoreKnockPoints(player2, [player1,player2]) 
    assert player1.points == 38 # Note player1 deadwood is 10, player2 deadwood is 23
    assert player2.points == 0

# test when Player A knocks and has less deadwood than Player B but more than Player C
def test_scoreKnock5():
    player1 = cardgames.Player("A")
    player1.hand = [getCard("spades", 5),getCard("Spades", 4), getCard("spades", 13),getCard("Spades", 2),getCard("spades", 3)]
    player2 = cardgames.Player("B")
    player2.hand = [getCard("clubs", 3),getCard("clubs", 10), getCard("diamonds", 1),getCard("diamonds", 2),getCard("clubs", 7)]
    player3 = cardgames.Player("C")
    player3.hand = [getCard("diamonds", 4),getCard("diamonds", 3), getCard("diamonds", 1),getCard("diamonds", 2),getCard("clubs", 5)]
    scoreKnockPoints(player1, [player1,player2,player3])
    assert player1.points == 13 # Note player1 deadwood is 10, player2 deadwood is 23, player3 deadwood is 5
    assert player2.points == 0
    assert player3.points == 30

# test when Player A knocks and has no deadwood
def test_scoreKnock6():
    player1 = cardgames.Player("A")
    player1.hand = [getCard("spades", 5),getCard("Spades", 4), getCard("spades", 1),getCard("Spades", 2),getCard("spades", 3)]
    player2 = cardgames.Player("B")
    player2.hand = [getCard("clubs", 3),getCard("clubs", 10), getCard("diamonds", 1),getCard("diamonds", 2),getCard("clubs", 7)]
    scoreKnockPoints(player1, [player1,player2]) 
    assert player1.points == 23 # Note player1 deadwood is 0, player2 deadwood is 23
    assert player2.points == 0
