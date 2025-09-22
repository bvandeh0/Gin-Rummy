import sys
sys.path.append("../")
sys.path.append("../source/")

import CardGames as cg
from test.assets.testing_base import *


def test_no_melds():
    # No melds
    cards = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 4), getCard("Spades", 7), getCard("Clubs", 5), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)

    best = cg.findBestMelds(melds)
    assert (len(best) == 0)  # list of best melds should be empty 


def test_empty_list():
    # No melds
    cards = []
    melds = cg.findAllValidMelds(cards)

    best = cg.findBestMelds(melds)
    assert (len(best) == 0)  # list of best melds should be empty 


def test_finds_largest_run():
    cards = [getCard("Spades", 1), getCard("Hearts", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 2), getCard("Spades", 7), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)  # melds list will have 3 melds 
    assert (len(melds) == 3)

    best = cg.findBestMelds(melds)
    assert (len(best) == 4)  # list of best melds should only be largest meld

    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]

def test_finds_largest_set():
    cards = [getCard("Spades", 7), getCard("Spades", 5), getCard("Diamonds", 7), getCard("Hearts", 4), getCard("Spades", 8), getCard("Clubs", 7), getCard("Spades", 13), getCard("Hearts", 7)]
    melds = cg.findAllValidMelds(cards)  # melds should have 2 sets
    assert (len(melds) == 2)

    best = cg.findBestMelds(melds)
    assert (len(best) == 4)  # list of best melds should only be largest set

    cards_test = [getCard("Spades", 7), getCard("Diamonds", 7), getCard("Clubs", 7), getCard("Hearts", 7)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]

def test_finds_set_and_run_no_overlap():
    cards = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Hearts", 7), getCard("Spades", 7), getCard("Clubs", 7), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)  # melds should have 1 run and 1 set
    assert (len(melds) == 2)

    best = cg.findBestMelds(melds)
    assert (len(best) == 6)  # list of best melds should be both combined

    # Sets will be found first since findAllValidMelds adds sets to melds first
    cards_test = [getCard("Hearts", 7), getCard("Spades", 7), getCard("Clubs", 7), getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]

def test_finds_set_and_run_with_overlap():
    cards = [getCard("Spades", 4), getCard("Spades", 3), getCard("Spades", 5), getCard("Hearts", 3), getCard("Clubs", 3)]
    melds = cg.findAllValidMelds(cards)  # melds should have 1 run and 1 set
    assert (len(melds) == 2)

    best = cg.findBestMelds(melds)
    assert (len(best) == 3)  # list of best melds should only have the run

    cards_test = [getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]


def test_big():
    # 2 sets of same value, 5 runs within a run (6 total), with overlap
    cards = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 5), getCard("Spades", 3), getCard("Clubs", 4), getCard("Diamonds", 4)]
    # cards = [getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 5), getCard("Hearts", 7), getCard("Clubs", 7)]
    # cards = [getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Hearts", 5), getCard("Clubs", 9)]
    # cards = [getCard("Spades", 4), getCard("Spades", 3), getCard("Spades", 5), getCard("Hearts", 3), getCard("Clubs", 3)]
    # melds = cg.findAllValidMelds(cards)

    melds = cg.findAllValidMelds(cards)

    for l in melds:
        print()
        for card in l:
            print(card.value, card.suit)


test_big()