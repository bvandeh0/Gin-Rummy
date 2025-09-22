import sys
sys.path.append("../")
sys.path.append("../source/")

import source.CardGames as cg
import source.Player as player
from testing_base import *

import random


def test_gin_bonus():
    # All 10 cards in a player's hand should be part of a meld
    player1 = Player("player1")
    player2 = Player("player2")

    # Test for both sets and runs
    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Spades", 13), getCard("Diamonds", 13), getCard("Hearts", 13), getCard("Clubs", 13)]
    cards2 = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9), getCard("Spades", 10)]
    
    random.shuffle(cards1)
    player1.setHand(cards1[:])

    cg.addBonusPoints(player1)

    assert player1.points == 25

    random.shuffle(cards2)
    player2.setHand(cards2[:])

    cg.addBonusPoints(player2)

    assert player2.points == 25


def test_big_gin_bonus():
    # All 11 cards in a player's hand should be part of a meld
    player1 = Player("player1")
    player2 = Player("player2")

    # Test for mixed just in case
    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 4), getCard("Hearts", 5)]
    cards2 = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Hearts", 2), getCard("Clubs", 2), getCard("Diamonds", 2)]
    
    random.shuffle(cards1)
    player1.setHand(cards1[:])

    cg.addBonusPoints(player1)

    assert player1.points == 31

    random.shuffle(cards2)
    player2.setHand(cards2[:])

    cg.addBonusPoints(player2)

    assert player2.points == 31


def test_one_deadwood():
    # Any deadwood in a player's hand should result in no bonus points
    player1 = Player("player1")
    player2 = Player("player2")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 5)]
    cards2 = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Hearts", 10), getCard("Hearts", 11)]
    
    random.shuffle(cards1)
    player1.setHand(cards1[:])

    cg.addBonusPoints(player1)

    assert player1.points == 0

    random.shuffle(cards2)
    player2.setHand(cards2[:])

    cg.addBonusPoints(player2)

    assert player2.points == 0


def test_some_deadwood():
    # Any deadwood in a player's hand should result in no bonus points
    player1 = Player("player1")
    player2 = Player("player2")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 2), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 5)]
    cards2 = [getCard("Spades", 13), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Hearts", 10), getCard("Hearts", 11)]
    
    random.shuffle(cards1)
    player1.setHand(cards1[:])

    cg.addBonusPoints(player1)

    assert player1.points == 0

    random.shuffle(cards2)
    player2.setHand(cards2[:])

    cg.addBonusPoints(player2)

    assert player2.points == 0


def test_all_deadwood():
    # Any deadwood in a player's hand should result in no bonus points
    player1 = Player("player1")
    player2 = Player("player2")

    cards1 = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 4), getCard("Spades", 7), getCard("Clubs", 5), getCard("Spades", 13), getCard("Clubs", 1), getCard("Hearts", 1), getCard("Hearts", 11)]
    cards2 = [getCard("Spades", 13), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 8), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Diamonds", 10), getCard("Hearts", 11)]
    
    random.shuffle(cards1)
    player1.setHand(cards1[:])

    print(cg.scoreDeadwood(player1.hand))

    cg.addBonusPoints(player1)

    assert player1.points == 0

    random.shuffle(cards2)
    player2.setHand(cards2[:])

    print(cg.scoreDeadwood(player2.hand))

    cg.addBonusPoints(player2)

    assert player2.points == 0


def test_empty_list():
    player1 = Player("player1")

    cg.addBonusPoints(player1)

    assert player1.points == 0


def test_too_few_cards():
    # A player needs exactly 10 for gin bonus
    # A player should never have less than 10 cards during a real game, this test is just in case
    player1 = Player("player1")
    player2 = Player("player2")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Spades", 13), getCard("Diamonds", 13), getCard("Hearts", 13)]
    cards2 = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8)]
    
    random.shuffle(cards1)
    player1.setHand(cards1[:])

    cg.addBonusPoints(player1)

    assert player1.points == 0

    random.shuffle(cards2)
    player2.setHand(cards2[:])

    cg.addBonusPoints(player2)

    assert player2.points == 0


def test_too_many_cards():
    # A player needs exactly 11 for big gin bonus
    # A player should also never exceed 11 cards during a real game
    player1 = Player("player1")
    player2 = Player("player2")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Diamonds", 7), getCard("Spades", 13), getCard("Diamonds", 13), getCard("Hearts", 13), getCard("Clubs", 13)]
    cards2 = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9), getCard("Spades", 10), getCard("Spades", 11, ), getCard("Spades", 12), getCard("Spades", 13)]
    
    random.shuffle(cards1)
    player1.setHand(cards1[:])

    cg.addBonusPoints(player1)

    assert player1.points == 0

    random.shuffle(cards2)
    player2.setHand(cards2[:])

    cg.addBonusPoints(player2)

    assert player2.points == 0