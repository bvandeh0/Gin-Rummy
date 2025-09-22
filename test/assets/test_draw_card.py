from test.assets.testing_base import *

def test_player_display():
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
    queen_spades = getCard("Spades", 12)
    cards02 = [ seven_spades, six_spades, ten_spades, jack_spades, queen_spades ]
    matt.setHand( cards02, isKnown=True )

    james = Player("James")
    seven_hearts = getCard("hearts", 7)
    six_hearts = getCard("hearts", 6)
    ten_hearts = getCard("hearts", 10)
    jack_hearts = getCard("hearts", 11)
    queen_hearts = getCard("hearts", 12)
    cards03 = [ seven_hearts, six_hearts, ten_hearts, jack_hearts, queen_hearts ]
    james.setHand( cards03, isKnown=True )

    deck = Deck()
    deck.shuffle()
    for i in range(6):
        deck.getCard()
    for i in range(2):
        drawCard(deck, matthew)
        matthew.showHand()
        drawCard(deck, matt)
        matt.showHand()
        drawCard(deck, james)
        james.showHand()

test_player_display()


