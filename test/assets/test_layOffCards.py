import sys
sys.path.append("../")
sys.path.append("../source/")

import CardGames as cg
from test.assets.testing_base import *


# Layoffs should not happen if the knocking player has gin or big gin
def test_gin_skip():
    player1 = Player("player1")
    player2 = Player("player2")
    player3 = Player("player3")
    player4 = Player("player4")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 6)]
    cards2 = [getCard("Spades", 13), getCard("Hearts", 4), getCard("Spades", 6), getCard("Spades", 8), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Diamonds", 10), getCard("Hearts", 11)]
    # Has gin bonus
    cards3 = [getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9), getCard("Spades", 10), getCard("Spades", 11)]
    cards4 = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 13), getCard("Spades", 9), getCard("Clubs", 5), getCard("Spades", 13), getCard("Clubs", 3), getCard("Hearts", 9), getCard("Hearts", 12)]

    player1.setHand(cards1)
    player2.setHand(cards2)
    player3.setHand(cards3)
    player4.setHand(cards4)

    deck = Deck()

    players = [player1, player2, player3, player4]
    cg.layOffCards(player3, players, deck)

    # player 1's hand shouldn't change
    for i in range(len(player1.hand)):
        assert player1.hand[i] == cards1[i]

    # player 2's hand shouldn't change
    for i in range(len(player2.hand)):
        assert player2.hand[i] == cards2[i]

    # player 3's hand shouldn't change
    for i in range(len(player3.hand)):
        assert player3.hand[i] == cards3[i]

    # player 4's hand shouldn't change
    for i in range(len(player4.hand)):
        assert player4.hand[i] == cards4[i]

    # dicard pile shouldn't change
    assert len(deck.discarded) == 0
    

# layoffs should only go through one round if no layoffs are possible
def test_no_layoffs():
    player1 = Player("player1")
    player2 = Player("player2")
    player3 = Player("player3")
    player4 = Player("player4")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 6)]
    cards2 = [getCard("Spades", 13), getCard("Hearts", 6), getCard("Spades", 6), getCard("Spades", 8), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Diamonds", 10), getCard("Hearts", 11)]
    cards3 = [getCard("Diamonds", 8), getCard("Hearts", 5), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9)]
    cards4 = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 13), getCard("Spades", 9), getCard("Clubs", 5), getCard("Spades", 13), getCard("Clubs", 3), getCard("Hearts", 9), getCard("Hearts", 12)]

    player1.setHand(cards1)
    player2.setHand(cards2)
    player3.setHand(cards3)
    player4.setHand(cards4)

    # test deck to make sure that laid off cards end up in discard pile
    deck = Deck()

    players = [player1, player2, player3, player4]
    cg.layOffCards(player1, players, deck)

    # player 1's hand shouldn't change
    for i in range(len(player1.hand)):
        assert player1.hand[i] == cards1[i]

    # player 2's hand shouldn't change
    for i in range(len(player2.hand)):
        assert player2.hand[i] == cards2[i]

    # player 3's hand shouldn't change
    for i in range(len(player3.hand)):
        assert player3.hand[i] == cards3[i]

    # player 4's hand shouldn't change
    for i in range(len(player4.hand)):
        assert player4.hand[i] == cards4[i]

    # dicard pile shouldn't change
    assert len(deck.discarded) == 0


def test_2_players():
    player1 = Player("player1")
    player2 = Player("player2")

    cards1 = [getCard("Hearts", 3), getCard("Hearts", 4), getCard("Hearts", 5), getCard("Diamonds", 3), getCard("Diamonds", 4), getCard("Diamonds", 5), getCard("Clubs", 1), getCard("Clubs", 2), getCard("Clubs", 3), getCard("Clubs", 10)]
    # test laying off entire hand
    cards2 = [getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 6), getCard("Hearts", 7), getCard("Diamonds", 1), getCard("Diamonds", 2), getCard("Diamonds", 6), getCard("Hearts", 7), getCard("Clubs", 4), getCard("Clubs", 5)]

    player1.setHand(cards1)
    player2.setHand(cards2)

    # test deck to make sure that laid off cards end up in discard pile
    deck = Deck()

    players = [player1, player2]
    cg.layOffCards(player1, players, deck)

    # player 1's hand shouldn't change
    player1Check = [getCard("Hearts", 3), getCard("Hearts", 4), getCard("Hearts", 5), getCard("Diamonds", 3), getCard("Diamonds", 4), getCard("Diamonds", 5), getCard("Clubs", 1), getCard("Clubs", 2), getCard("Clubs", 3), getCard("Clubs", 10)]
    for i in range(len(player1.hand)):
        assert player1.hand[i] == player1Check[i]

    # player 2 should lose all cards
    assert len(player2.hand) == 0

    # dicard pile should gain all of player 2's cards
    discardCheck = [getCard("Hearts", 2), getCard("Hearts", 6), getCard("Hearts", 7), getCard("Diamonds", 2), getCard("Diamonds", 6), getCard("Hearts", 7), getCard("Clubs", 4), getCard("Clubs", 5), getCard("Hearts", 1), getCard("Diamonds", 1)]
    for i in range(len(deck.discarded)):
        assert deck.discarded[i] == discardCheck[i]


def test_3_players():
    player1 = Player("player1")
    player2 = Player("player2")
    player3 = Player("player3")

    # many cards that intersect with player 2's cards
    # should end with set of 9s
    cards1 = [getCard("Spades", 5), getCard("Spades", 7), getCard("Spades", 10), getCard("Hearts", 4), getCard("Hearts", 5), getCard("Clubs", 9), getCard("Diamonds", 9), getCard("Hearts", 9), getCard("Hearts", 8), getCard("Spades", 11)]
    # should end with last 2 cards as deadwood
    cards2 = [getCard("Spades", 6), getCard("Spades", 8), getCard("Spades", 9), getCard("Hearts", 6), getCard("Hearts", 7), getCard("Spades", 12), getCard("Spades", 13), getCard("Spades", 4), getCard("Clubs", 7), getCard("Diamonds", 5)]
    # hand shouldn't change
    cards3 = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Diamonds", 8), getCard("Diamonds", 9), getCard("Diamonds", 10), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Diamonds", 6)]

    player1.setHand(cards1)
    player2.setHand(cards2)
    player3.setHand(cards3)

    # test deck to make sure that laid off cards end up in discard pile
    deck = Deck()

    players = [player1, player2, player3]
    cg.layOffCards(player3, players, deck)

    # player 1 should end with set of nines
    player1Check = [getCard("Clubs", 9), getCard("Diamonds", 9), getCard("Hearts", 9)]
    for i in range(len(player1.hand)):
        assert player1.hand[i] == player1Check[i]

    # player 2 should end with last 2 cards
    player2Check = [getCard("Clubs", 7), getCard("Diamonds", 5)]
    for i in range(len(player2.hand)):
        assert player2.hand[i] == player2Check[i]

    # player 3's hand should stay the same
    player3Check = [getCard("Spades", 1), getCard("Spades", 2), getCard("Spades", 3), getCard("Diamonds", 8), getCard("Diamonds", 9), getCard("Diamonds", 10), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Diamonds", 6)]
    for i in range(len(player3.hand)):
        assert player3.hand[i] == player3Check[i]

    # dicard pile should gain a lot of cards
    discardCheck = [getCard("Hearts", 4), getCard("Hearts", 5), getCard("Hearts", 6), getCard("Hearts", 7), getCard("Spades", 4), getCard("Spades", 5), getCard("Hearts", 8), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9), getCard("Spades", 10), getCard("Spades", 11), getCard("Spades", 12), getCard("Spades", 13)]
    for i in range(len(deck.discarded)):
        assert deck.discarded[i] == discardCheck[i]


def test_4_players():
    player1 = Player("player1")
    player2 = Player("player2")
    player3 = Player("player3")
    player4 = Player("player4")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 6)]
    # has 5 of hearts which can form meld after 4 of hearts laid off
    cards2 = [getCard("Spades", 13), getCard("Hearts", 5), getCard("Spades", 6), getCard("Spades", 8), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Diamonds", 10), getCard("Hearts", 11)]
    # has 4 of hearts and 7 of diamonds
    cards3 = [getCard("Diamonds", 7), getCard("Hearts", 4), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9)]
    # has nothing
    cards4 = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 13), getCard("Spades", 9), getCard("Clubs", 5), getCard("Spades", 13), getCard("Clubs", 3), getCard("Hearts", 9), getCard("Hearts", 12)]

    player1.setHand(cards1)
    player2.setHand(cards2)
    player3.setHand(cards3)
    player4.setHand(cards4)

    # test deck to make sure that laid off cards end up in discard pile
    deck = Deck()

    players = [player1, player2, player3, player4]
    cg.layOffCards(player1, players, deck)

    # player 1's hand shouldn't change
    player1Check = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 6)]
    for i in range(len(player1.hand)):
        assert player1.hand[i] == player1Check[i]

    # player 2 should lose 5 of hearts
    player2Check = [getCard("Spades", 13), getCard("Spades", 6), getCard("Spades", 8), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Diamonds", 10), getCard("Hearts", 11)]
    for i in range(len(player2.hand)):
        assert player2.hand[i] == player2Check[i]

    # player 3 should lose 4 of hearts and 7 of diamonds
    player3Check = [getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9)]
    for i in range(len(player3.hand)):
        assert player3.hand[i] == player3Check[i]

    # player 4's hand shouldn't change
    player4Check = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 13), getCard("Spades", 9), getCard("Clubs", 5), getCard("Spades", 13), getCard("Clubs", 3), getCard("Hearts", 9), getCard("Hearts", 12)]
    for i in range(len(player4.hand)):
        assert player4.hand[i] == player4Check[i]

    # dicard pile should gain 7 of diamonds, 4 of hearts, 5 of hearts
    discardCheck = [getCard("Diamonds", 7), getCard("Hearts", 4), getCard("Hearts", 5)]
    for i in range(len(deck.discarded)):
        assert deck.discarded[i] == discardCheck[i]


def layoff_test():
    player1 = Player("player1")
    player2 = Player("player2")
    player3 = Player("player3")
    player4 = Player("player4")

    cards1 = [getCard("Spades", 1), getCard("Diamonds", 1), getCard("Clubs", 1), getCard("Spades", 7), getCard("Hearts", 7), getCard("Clubs", 7), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 4), getCard("Hearts", 6)]
    # has 5 of hearts which can form meld after 4 of hearts laid off
    cards2 = [getCard("Spades", 13), getCard("Hearts", 1), getCard("Spades", 6), getCard("Spades", 8), getCard("Spades", 5), getCard("Spades", 3), getCard("Diamonds", 4), getCard("Hearts", 9), getCard("Diamonds", 10), getCard("Hearts", 11)]
    # has 4 of hearts and 7 of diamonds
    cards3 = [getCard("Diamonds", 7), getCard("Hearts", 5), getCard("Spades", 2), getCard("Spades", 3), getCard("Spades", 4), getCard("Spades", 5), getCard("Spades", 6), getCard("Spades", 7), getCard("Spades", 8), getCard("Spades", 9)]
    # has nothing
    cards4 = [getCard("Spades", 4), getCard("Spades", 5), getCard("Diamonds", 10), getCard("Hearts", 13), getCard("Spades", 9), getCard("Clubs", 5), getCard("Spades", 13), getCard("Clubs", 3), getCard("Hearts", 9), getCard("Hearts", 12)]

    import random 
    random.shuffle(cards1)

    player1.setHand(cards1)
    player2.setHand(cards2)
    player3.setHand(cards3)
    player4.setHand(cards4)

    # test deck to make sure that laid off cards end up in discard pile
    deck = Deck()

    players = [player1, player2, player3, player4]
    cg.layOffCards(player1, players, deck)


layoff_test()