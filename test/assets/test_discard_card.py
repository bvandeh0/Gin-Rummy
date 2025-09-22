from test.assets.testing_base import *

def test_discard_card():
    matthew = Player("Matthew")
    five_spades = getCard("spades", 5)
    four_spades = getCard("Spades", 4)
    three_spades = getCard("spades", 3)
    two_spades = getCard("Spades", 2)
    one_spades = getCard("Spades", 1)
    cards = [ five_spades, four_spades, three_spades, two_spades, one_spades ]
    matthew.setHand( cards, isKnown=True )

    matt = Player("Matt")
    seven_spades = getCard("spades", 7)
    six_spades = getCard("Spades", 6)
    ten_spades = getCard("spades", 10)
    jack_spades = getCard("Spades", 11)
    cards02 = [ seven_spades, six_spades, ten_spades, jack_spades ]
    matt.setHand( cards02, isKnown=True )

    james = Player("James")
    seven_hearts = getCard("hearts", 7)
    six_hearts = getCard("hearts", 6)
    cards03 = [seven_hearts, six_hearts]
    james.setHand( cards03, isKnown=True )

    deck = Deck()
    for i in range(2):
        discardCard(deck, matthew)
        matthew.showHand()
        discardCard(deck, matt)
        matt.showHand()
        discardCard(deck, james)
        james.showHand()
    dealer = Dealer(deck)
    dealer.printCards(deck.discarded, True)

test_discard_card()