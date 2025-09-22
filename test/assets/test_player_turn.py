from test.assets.testing_base import *

def test_player_turn():
    matthew = Player("Matthew")
    cards = [ getCard('spades', i + 1) for i in range(10) ]
    matthew.setHand( cards, isKnown=True )
    deck = Deck()
    for _ in range(10):
        deck.discard(deck.cards.pop())
    deck.cards.append(getCard('spades', 11))
    while playerTakeTurn(deck, matthew):
        pass
    matthew.showHand()
test_player_turn()

