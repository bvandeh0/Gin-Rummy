import sys
sys.path.append("../")
sys.path.append("../source/")

import CardGames as cg
from test.assets.testing_base import *


def test_no_melds():
    # No melds, whole hand is deadwood
    cards = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 4), getCard("Spades", 7), getCard("Clubs", 5), getCard("Spades", 13)]
    
    score, best = cg.scoreDeadwood(cards, returnBestMelds=True)
    assert (score == 45)  # 4 + 5 + 10 + 4 + 7 + 5 + 10 = 45
    assert (len(best) == 0)  # list of best melds should be empty


def test_empty_list():
    cards = []
    
    score, best = cg.scoreDeadwood(cards, returnBestMelds=True)
    assert (score == 0)  # Score should be 0
    assert (len(best) == 0)  # list of best melds should be empty


def test_aces_and_faces():
    # No melds, check if aces counted as 1 and face cards as 10
    cards = [getCard("Spades", 1), getCard("Spades", 11), getCard("Diamonds", 12), getCard("Hearts", 13)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 31)  # 1 + 10 + 10 + 10
    assert (len(best) == 0)  # list of best melds should be empty


def test_one_set():
    cards = [getCard("Spades", 7), getCard("Spades", 5), getCard("Diamonds", 7), getCard("Hearts", 4), getCard("Spades", 8), getCard("Clubs", 7), getCard("Spades", 13)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 27)  # 5 + 4 + 8 + 10 = 27
    assert (len(best) == 3)  # list of best melds should be empty

    cards_test = [getCard("Spades", 7), getCard("Diamonds", 7), getCard("Clubs", 7)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]  # check that cards in melds match


def test_one_run():
    cards = [getCard("Spades", 1), getCard("Hearts", 2), getCard("Spades", 3), getCard("Clubs", 4), getCard("Spades", 2), getCard("Spades", 7), getCard("Spades", 13)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 23)  # 4 + 2 + 7 + 10 = 19
    assert (len(best) == 3)  # list of best melds should be empty

    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]  # check that cards in melds match


def test_finds_largest_run():
    cards = [getCard("Spades", 1), getCard("Hearts", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 2), getCard("Spades", 7), getCard("Spades", 10)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 19)  # 2 + 7 + 10 = 19
    assert (len(best) == 4)  

    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]


def test_finds_largest_set():
    cards = [getCard("Spades", 7), getCard("Spades", 5), getCard("Diamonds", 7), getCard("Hearts", 4), getCard("Spades", 8), getCard("Clubs", 7), getCard("Spades", 12), getCard("Hearts", 7)]
    
    # score, best = cg.scoreDeadwood(cards, True)
    # assert (score == 27)  # 5 + 4 + 8 + 10 = 27
    # assert (len(best) == 4)  

    # cards_test = [getCard("Spades", 7), getCard("Diamonds", 7), getCard("Clubs", 7), getCard("Hearts", 7)]
    # for i in range(len(cards_test)):
    #     assert best[i] == cards_test[i]

    score, deadwood, best = cg.scoreDeadwood(cards, True, True)

    for card in best:
        print(card.value, card.suit)

    print()

    for card in deadwood:
        print(card.value, card.suit)

    print(score)


def test_set_and_run_no_overlap():
    cards = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Hearts", 7), getCard("Spades", 7), getCard("Clubs", 7), getCard("Spades", 11)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 10) 
    assert (len(best) == 6)  # list of best melds should be both combined

    # Sets will be found first since findAllValidMelds adds sets to melds first
    cards_test = [getCard("Hearts", 7), getCard("Spades", 7), getCard("Clubs", 7), getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]


def test_set_and_run_with_overlap():
    # This hand requires scoreDeadwood to minimize resulting deadwood and not just return one or the other
    cards = [getCard("Spades", 4), getCard("Spades", 3), getCard("Spades", 5), getCard("Hearts", 3), getCard("Clubs", 3)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 6)  # 3 + 3 = 6
    assert (len(best) == 3)

    cards_test = [getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]


def test_set_and_run_possible_overlap():
    # This hand has overlap but can be seen as spearate melds
    cards = [getCard("Spades", 4), getCard("Spades", 6), getCard("Spades", 3), getCard("Spades", 5), getCard("Hearts", 3), getCard("Clubs", 3)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 0)
    assert (len(best) == 6)

    cards_test = [getCard("Spades", 3), getCard("Hearts", 3), getCard("Clubs", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]


def test_find_two_runs():
    # This hand should prioritise the two runs
    cards = [getCard("Spades", 1), getCard("Clubs", 1), getCard("Hearts", 1), getCard("Spades", 2), getCard("Clubs", 2), getCard("Hearts", 2), getCard("Spades", 3), getCard("Clubs", 3)]
    
    score, best = cg.scoreDeadwood(cards, True)
    assert (score == 3)  # 1 + 2 = 3
    assert (len(best) == 6)

    cards_test = [getCard("Clubs", 1), getCard("Clubs", 2), getCard("Clubs", 3), getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]


def test_find_two_sets():
    # This hand should prioritise the two sets
    cards = [getCard("Spades", 2), getCard("Spades", 3), getCard("Clubs", 1), getCard("Clubs", 2), getCard("Clubs", 3), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3)]
    
    score, best = cg.scoreDeadwood(cards, returnBestMelds=True)
    assert (score == 2)  # 1 + 1 = 2
    assert (len(best) == 6)

    cards_test = [getCard("Spades", 2), getCard("Clubs", 2), getCard("Hearts", 2), getCard("Spades", 3), getCard("Clubs", 3), getCard("Hearts", 3)]
    for i in range(len(cards_test)):
        assert best[i] == cards_test[i]


def test_large_run_with_set():
    # Should divide this into one run and one set
    cards = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 5), getCard("Spades", 3), getCard("Clubs", 4), getCard("Diamonds", 4)]
    
    score, deadwood, best = cg.scoreDeadwood(cards, True, True)

    # assert (score == 0)
    # assert (len(best) == 8)

    # cards_test = [getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Hearts", 4), getCard("Clubs", 4), getCard("Diamonds", 4)]
    # for i in range(len(cards_test)):
    #     assert best[i] == cards_test[i]

    for card in best:
        print(card.value, card.suit)

    print()

    for card in deadwood:
        print(card.value, card.suit)


def test_run_with_set_cut_out_three():
    # Should divide into one run and one set and exclude the 3
    cards = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4)]
    
    score, deadwood, best = cg.scoreDeadwood(cards, True, True)

    for card in best:
        print(card.value, card.suit)

    print()

    for card in deadwood:
        print(card.value, card.suit)

    # assert (score == 3)
    # assert (len(best) == 6)

    # cards_test = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Diamonds", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7)]
    # for i in range(len(cards_test)):
    #     assert best[i] == cards_test[i]


def test():
    cards = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Diamonds", 7), getCard("Hearts", 4)]    
    score, deadwood, best = cg.scoreDeadwood(cards, True, True)

    for card in best:
        print(card.value, card.suit)


test_large_run_with_set()