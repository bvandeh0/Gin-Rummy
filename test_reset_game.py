from testing_base import *
import source.CardGames as cardgames
import source.Player as player
import source.Dealer as dealer
from source.Card import Card
from source.Deck import Deck

def test_reset_game_1():
    # Test with 2 players, where 20 cards need to be dealt from the 52 card deck
    deck = Deck()
    Player1 = player.Player("Player1",50)
    Player2 = player.Player("Player2",30)
    players = [Player1, Player2]
    Player1.setHand([getCard("Hearts", 1)])
    Player2.setHand([getCard("Diamonds", 2)])
    Player1.playerInformationDisplay()
    Player2.playerInformationDisplay()
    cardgames.resetGame(deck, players)
    Player1.playerInformationDisplay()
    Player2.playerInformationDisplay()

def test_reset_game_2():
    # Test with 3 players, where 30 cards need to be dealt from the 52 card deck
    # One player starts with an empty hand
    # Multiple resets
    deck = Deck()
    Player1 = player.Player("Player1", 37)
    Player2 = player.Player("Player2",73)
    Player3 = player.Player("Player3", 10)
    players = [Player1, Player2, Player3]
    Player1.setHand([getCard("Hearts", 1), getCard("Hearts", 2), getCard("Hearts", 3), getCard("Hearts", 4), getCard("Hearts", 5), getCard("Hearts", 6), getCard("Hearts", 7), getCard("Hearts", 8), getCard("Hearts", 9), getCard("Hearts", 10)])
    Player2.setHand([getCard("Diamonds", 1), getCard("Diamonds", 2), getCard("Diamonds", 3), getCard("Diamonds", 4), getCard("Diamonds", 5), getCard("Diamonds", 6), getCard("Diamonds", 7), getCard("Diamonds",8), getCard("Diamonds",9), getCard("Diamonds", 10)])
    Player3.setHand([])
    Player1.playerInformationDisplay()
    Player2.playerInformationDisplay()
    Player3.playerInformationDisplay()
    cardgames.resetGame(deck, players)
    Player1.playerInformationDisplay()
    Player2.playerInformationDisplay()
    Player3.playerInformationDisplay()

def test_reset_game_3():
    # Test with 4 players, where 40 cards need to be dealt from the 52 card deck
    # All players start with no cards
    deck = Deck()
    Player1 = player.Player("Player1", 46)
    Player2 = player.Player("Player2", 23)
    Player3 = player.Player("Player3", 99)
    Player4 = player.Player("Player4", 1)
    players = [Player1, Player2, Player3, Player4]
    Player1.setHand([])
    Player2.setHand([])
    Player3.setHand([])
    Player4.setHand([])
    # Reset the game when every player's hand is empty
    cardgames.resetGame(deck, players)
    Player1.playerInformationDisplay()
    Player2.playerInformationDisplay()
    Player3.playerInformationDisplay()
    Player4.playerInformationDisplay()

def test_reset_game_4():
    # Test with 0 players, where 0 cards need to be dealt from the 52 card deck
    deck = Deck()
    players = []
    cardgames.resetGame(deck, players)

def test_reset_game_5():
    # Test with 6 players, where 60 cards need to be dealt from the 52 card deck
    # Note: in actual game, the maximum number of players is 4
    deck = Deck()
    Player1 = player.Player("Player1", 50)
    Player2 = player.Player("Player2", 30)
    Player3 = player.Player("Player3", 10)
    Player4 = player.Player("Player4", 70)
    Player5 = player.Player("Player5", 90)
    Player6 = player.Player("Player6", 20)
    players = [Player1, Player2, Player3, Player4, Player5, Player6]
    Player1.setHand([getCard("Hearts", 1)])
    Player2.setHand([getCard("Diamonds", 2)])
    Player3.setHand([getCard("Clubs", 3)])
    Player4.setHand([getCard("Spades", 4)])
    Player5.setHand([getCard("Hearts", 5)])
    Player6.setHand([getCard("Diamonds", 6)])
    cardgames.resetGame(deck, players)
    Player1.playerInformationDisplay()
    Player2.playerInformationDisplay()
    Player3.playerInformationDisplay()
    Player4.playerInformationDisplay()
    Player5.playerInformationDisplay()
    Player6.playerInformationDisplay()

test_reset_game_1()
test_reset_game_2()
test_reset_game_3()
test_reset_game_4()
test_reset_game_5()