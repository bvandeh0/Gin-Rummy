from Dealer import Dealer
from Deck import Deck
from CardGames import * 

def main():
    createTitleScreen()

    DECK = Deck()
    PLAYERS = addPlayers()

    continueGame, continueHand = True, True
    handCounter = 0

    while continueGame:
        resetGame(DECK, PLAYERS)
        playerIdx = handCounter % len(PLAYERS)

        while continueHand:
            player = PLAYERS[playerIdx]
            print(f"Player {playerIdx + 1}:\n")
            while not startTurn(player.name):
                print('\033[2F\033[JIncorrect initial, please make sure the correct player is taking their turn.')
            
            if playerTakeTurn(DECK, player):
                playerIdx = (playerIdx + 1) % len(PLAYERS)
            else:
                continueHand = False

        layOffCards(PLAYERS[playerIdx], PLAYERS, DECK)
        scoreKnockPoints(PLAYERS[playerIdx], PLAYERS)
        addBonusPoints(PLAYERS[playerIdx])
        scoreTable(PLAYERS)
        if gameFinish(PLAYERS):
            continueGame = False
        else:
            print(f"\n{"New Hand".center(100, "-")}\n")
            continueHand = True
            handCounter += 1
    
if __name__ == "__main__":
    main()