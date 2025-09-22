from test.assets.testing_base import *
import CardGames as cardgames

def test_highest_card_1():

    a1 = getCard("spades", 13)
    a2 = getCard("hearts", 13)
    cards1 = [getCard("spades", 5),getCard("Spades", 4), getCard("spades", 13),getCard("Spades", 2),getCard("Hearts", 13)]
    assert cardgames.highest_card(cards1) == [a1,a2]

def test_highest_card_2():
    b1 = getCard("Hearts", 9)
    cards2 = [getCard("hearts", 9), getCard("diamonds", 4), getCard("spades", 3), getCard("clubs", 2), getCard("clubs", 7)]
    assert cardgames.highest_card(cards2) == [b1]

def test_highest_card_3():
    cards3 = [getCard("hearts", 9), getCard("diamonds", 9), getCard("spades", 9), getCard("clubs", 9)]
    assert cardgames.highest_card(cards3) == cards3
