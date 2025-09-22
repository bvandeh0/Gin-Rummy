import sys
sys.path.append("../")
sys.path.append("../source/")

from CardGames import *
from Main import *

def getCard( suit, value):
  deck = Deck()
  my_card = Card( suit.capitalize(), value, None, None)
  for card in deck.cards:
    if card == my_card:
      return card
  return None