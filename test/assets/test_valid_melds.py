import sys
sys.path.append("../")
sys.path.append("../source/")

import CardGames as cg
from test.assets.testing_base import *

# Make new function for every test
def test_no_melds():
    # No melds
    cards = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 4), getCard("Spades", 7), getCard("Clubs", 5), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 0)  # melds list should be empty

def test_empty_list():
    # Empty list (func should return [] for any hand smaller than 3 cards, could also be changed to None for debugging)
    cards = []
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 0)  # melds list should be empty

def test_one_set():
    # One set, no runs
    cards = [getCard("Spades", 7), getCard("Spades", 5), getCard("Diamonds", 7), getCard("Hearts", 4), getCard("Spades", 8), getCard("Clubs", 7), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 1)  # melds list should have 1 list

    cards_test = [getCard("Spades", 7), getCard("Diamonds", 7), getCard("Clubs", 7)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]  # check that cards in melds match

def test_one_run():
    # One run, no sets
    # Aces should always be low, wrapping around should not be possible according to rules 
    cards = [getCard("Spades", 1), getCard("Hearts", 2), getCard("Spades", 3), getCard("Clubs", 4), getCard("Spades", 2), getCard("Spades", 7), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 1)  # melds list should have 1 list

    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]  # check that cards in melds match

def test_two_sets_same_value():
    # Two sets of the same card value, no runs
    cards = [getCard("Spades", 7), getCard("Spades", 5), getCard("Diamonds", 7), getCard("Hearts", 4), getCard("Spades", 8), getCard("Clubs", 7), getCard("Spades", 13), getCard("Hearts", 7)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 2)  # melds list should have 2 lists

    # first set
    cards_test = [getCard("Spades", 7), getCard("Diamonds", 7), getCard("Clubs", 7)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]
    
    # second set
    cards_test = [getCard("Spades", 7), getCard("Diamonds", 7), getCard("Clubs", 7), getCard("Hearts", 7)]
    for i in range (3):
        assert melds[1][i] == cards_test[i]

def test_two_sets_diff_value():
    # Two sets of the different card value, no runs
    cards = [getCard("Spades", 7), getCard("Spades", 5), getCard("Diamonds", 7), getCard("Hearts", 5), getCard("Spades", 8), getCard("Clubs", 7), getCard("Clubs", 5)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 2)  # melds list should have 2 lists

    # first set
    cards_test = [getCard("Spades", 5), getCard("Hearts", 5), getCard("Clubs", 5)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]
    
    # second set
    cards_test = [getCard("Spades", 7), getCard("Diamonds", 7), getCard("Clubs", 7)]
    for i in range (3):
        assert melds[1][i] == cards_test[i]

def test_two_runs_separate():
    # Two separate runs, no sets
    cards = [getCard("Spades", 1), getCard("Hearts", 11), getCard("Spades", 3), getCard("Clubs", 4), getCard("Spades", 2), getCard("Hearts", 12), getCard("Hearts", 13)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 2)  # melds list should have 2 lists

    # first run (Hearts is sorted first based on suit name)
    cards_test = [getCard("Hearts", 11), getCard("Hearts", 12), getCard("Hearts", 13)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]
    
    # second run
    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range (3):
        assert melds[1][i] == cards_test[i]

def test_two_runs_within_run():
    # Runs within a run, no sets (4 cards should cantin 3 runs total)
    cards = [getCard("Spades", 1), getCard("Hearts", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 2), getCard("Spades", 7), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 3)  # melds list should have 3 lists

    # first run
    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]
    
    # second run
    cards_test = [getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4)]
    for i in range (3):
        assert melds[1][i] == cards_test[i]

    # third run
    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4)]
    for i in range (4):
        assert melds[2][i] == cards_test[i]

def test_one_set_one_run_no_overlap():
    # One run, one set, no overlap
    cards = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Hearts", 7), getCard("Spades", 7), getCard("Clubs", 7), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 2)  # melds list should have 2 lists

    # first set (Sets are always added first)
    cards_test = [getCard("Hearts", 7), getCard("Spades", 7), getCard("Clubs", 7)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]

    # first run
    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range (3):
        assert melds[1][i] == cards_test[i]

def test_one_set_one_run_with_overlap():
    # One run, one set, with overlap
    cards = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Hearts", 2), getCard("Diamonds", 2), getCard("Clubs", 7), getCard("Spades", 13)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 2)  # melds list should have 2 lists

    # first set (Sets are always added first)
    cards_test = [getCard("Spades", 2), getCard("Hearts", 2), getCard("Diamonds", 2)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]

    # first run
    cards_test = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3)]
    for i in range (3):
        assert melds[1][i] == cards_test[i]

def test_two_sets_six_runs_with_overlap():
    # 2 sets of same value, 5 runs within a run (6 total), with overlap
    cards = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 5), getCard("Spades", 3), getCard("Clubs", 4), getCard("Diamonds", 4)]
    melds = cg.findAllValidMelds(cards)
    assert (len(melds) == 8)  # melds list should have 8 lists

    # first set
    cards_test = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Clubs", 4)]
    for i in range (3):
        assert melds[0][i] == cards_test[i]

    # second set
    cards_test = [getCard("Spades", 4), getCard("Hearts", 4), getCard("Clubs", 4), getCard("Diamonds", 4)]
    for i in range (4):
        assert melds[1][i] == cards_test[i]

    # first run
    cards_test = [getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5)]
    for i in range (3):
        assert melds[2][i] == cards_test[i]

    # second run
    cards_test = [getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6)]
    for i in range (3):
        assert melds[3][i] == cards_test[i]

    # third run
    cards_test = [getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6)]
    for i in range (4):
        assert melds[4][i] == cards_test[i]

    # fourth run
    cards_test = [getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7)]
    for i in range (4):
        assert melds[5][i] == cards_test[i]

    # fifth run
    cards_test = [getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7)]
    for i in range (3):
        assert melds[6][i] == cards_test[i]

    # sixth run
    cards_test = [getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7)]
    for i in range (5):
        assert melds[7][i] == cards_test[i]

    