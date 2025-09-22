import sys
sys.path.append("../")
sys.path.append("../source/")

import CardGames as cg
from test.assets.testing_base import *

def test_no_pair_same_suit():

    # No pairs, same suit
    cards = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5)]
    assert cg.pair_in_hand(cards) == False 

def test_no_pair_same_suit():

    # No pairs, different suit
    cards = [getCard("Spades", 1), getCard("Clubs", 2), getCard("Hearts", 3), getCard("Diamonds", 4), getCard("Spades", 5)]
    assert cg.pair_in_hand(cards) == False 

def test_one_pair_diff_suit_consec():

    # One pair, different suits, pair consecutive
    cards = [getCard("Spades", 1), getCard("Clubs", 1), getCard("Hearts", 2), getCard("Diamonds", 10), getCard("Clubs", 13)]
    assert cg.pair_in_hand(cards) == True 

def test_one_pair_diff_suit_nonconsec():

    # One pair, different suits, pair not consecutive
    cards = [getCard("Spades", 1), getCard("Clubs", 2), getCard("Diamonds", 10), getCard("Hearts", 1), getCard("Clubs", 13)]
    assert cg.pair_in_hand(cards) == True 

def test_one_pair_same_suit_consec():

    # One pair, same suits, consecutive
    cards = [getCard("Spades", 13), getCard("Spades", 13), getCard("Spades", 2), getCard("Spades", 10), getCard("Spades", 1)]
    assert cg.pair_in_hand(cards) == True

def test_one_pair_same_suit_nonconsec():

    # One pair, same suits, not consecutive
    cards = [getCard("Spades", 13), getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 10), getCard("Spades", 13)]
    assert cg.pair_in_hand(cards) == True

def test_three_kind_consec():

    # 3 of a kind, should return false, consecutive
    cards = [getCard("Spades", 5), getCard("Clubs", 5), getCard("Hearts", 5), getCard("Diamonds", 10), getCard("Clubs", 13)]
    assert cg.pair_in_hand(cards) == False 

def test_three_kind_nonconsec():

    # 3 of a kind, should return false, not consecutive
    cards = [getCard("Spades", 5), getCard("Clubs", 13), getCard("Hearts", 5), getCard("Diamonds", 10), getCard("Clubs", 5)]
    assert cg.pair_in_hand(cards) == False 

def test_four_kind_consec():

    # 4 of a kind, should return false, consecutive
    cards = [getCard("Spades", 11), getCard("Clubs", 11), getCard("Hearts", 11), getCard("Diamonds", 11), getCard("Spades", 2)]
    assert cg.pair_in_hand(cards) == False 

def test_four_kind_nonconsec():

    # 4 of a kind, should return false not consecutive
    cards = [getCard("Spades", 11), getCard("Clubs", 11), getCard("Spades", 2), getCard("Hearts", 11), getCard("Diamonds", 11)]
    assert cg.pair_in_hand(cards) == False 

def test_empty():

    # empty list
    cards = []
    assert cg.pair_in_hand(cards) == False

def test_one_card():

    # 1 card
    cards = [getCard("Spades", 1)]
    assert cg.pair_in_hand(cards) == False

def test_two_pairs():

    # 2 pairs
    cards = [getCard("Spades", 2), getCard("Clubs", 2), getCard("Hearts", 5), getCard("Diamonds", 5), getCard("Clubs", 13)]
    assert cg.pair_in_hand(cards) == True 

def test_three_pairs():

    # 3 pairs
    cards = [getCard("Spades", 1), getCard("Clubs", 1), getCard("Hearts", 5), getCard("Diamonds", 5), getCard("Clubs", 13), getCard("Spades", 13)]
    assert cg.pair_in_hand(cards) == True 