from Card import Card
from Player import Player
from Deck import Deck
from Dealer import Dealer
import time
import sys
from time import sleep


def resetGame(deck: Deck, players):
    # This function resets the game by shuffling all card together, and dealing 10 cards to each player
    # Reset the deck
    dealer = Dealer(deck)
    # Discard all cards in players' hands
    for player in players:
        deck.discarded.extend(player.hand)
        player.clearHand()
    dealer.resetDeck()
    dealer.dealCards(10, players)
    deck.discard(deck.cards.pop())
    return

def addPlayers():
    players = []  # Initialize an empty list to store player objects
    player_names = set()  # Initialize a set to store unique player names
    while True:
        try:
            # Prompt the user to enter the number of players
            num_players = int(input("\nEnter the number of players (2-4): "))
            # Check if the entered number is between 2 and 4
            if 2 <= num_players <= 4:
                break  # Exit the loop if the number is valid
            else:
                print("\033[2F\033[JPlease enter a number between 2 and 4.", end="")  # Prompt the user to enter a valid number
        except ValueError:
            print("\033[2F\033[JInvalid input. Please enter a number between 2 and 4.", end="")  # Handle non-integer inputs
    print("\033[2F\033[J", end="")
    # Loop to get the names of the players
    for i in range(num_players):
        while True:
            player_name = input(f"\nEnter the name for player {i + 1}: ").strip().lower()  # Prompt the user to enter the player's name
            if player_name:  # Check if the name is not empty
                if player_name.isalpha():  # Ensure the name contains only alphabetic characters
                    if player_name not in player_names:  # Check if the name is unique
                        players.append(Player(player_name))  # Create a Player object and add it to the players list
                        player_names.add(player_name)  # Add the name to the set of player names
                        break
                    else:
                        print("\033[2F\033[JName already taken. Please enter a different name.", end="")  # Prompt the user to enter a unique name
                else:
                    print("\033[2F\033[JName cannot contain numbers or special characters. Please enter a valid name.", end="")  # Ensure name is alphabetic
            else:
                print("\033[2F\033[JName cannot be blank. Please enter a valid name.", end="")  # Prompt the user to enter a valid name
        print("\033[2F\033[J", end="")

    return players  # Return the list of player objects

#------------------------ Title Screen --------------------

def showRules():
    rules_text = """
╭────────────────────────────────────────────────────── GIN RUMMY RULES ───────────────────────────────────────────────────────╮
│                                                                                                                              │
│  🎯  Objective:                                                                                                              │
│  - Form sets and runs to eliminate deadwood (unmatched cards).                                                               │
│  - First to 100 points wins.                                                                                                 │
│                                                                                                                              │
│  🎮  Gameplay:                                                                                                               │
│  1. Each player is dealt 10 cards.                                                                                           │
│  2. Players take turns drawing and discarding.                                                                               │
│     - You can draw from either the deck or the top of the discard pile.                                                      │
│  3. You can knock if your deadwood is 10 points or less.                                                                     │
│     - Deadwood refers to the cards left over in your hand that are not part of any set or run.                               │
│     - Deadwood points are calculated as follows:                                                                             │
│       * Aces are worth 1 point.                                                                                              │
│       * Cards 2-9 are worth their face value.                                                                                │
│       * 10, J, Q, K are each worth 10 points.                                                                                │
│  4. 'Gin' is when you have no deadwood at all!                                                                               │
│     - Big Gin is when you have no deadwood, including the drawn card, and earns a bonus of +31 points.                       │
│                                                                                                                              │
│  🃏  Definitions:                                                                                                            │
│  - A set is a group of 3 or 4 cards of the same rank (e.g., 7♠, 7♥, 7♦).                                                     │
│  - A run is a sequence of 3 or more cards of the same suit in consecutive order (e.g., 4♠, 5♠, 6♠).                          │
│                                                                                                                              │
│  🧮  Scoring:                                                                                                                │
│  - Deadwood points = points left in hand.                                                                                    │
│  - Gin bonus = 25 points.                                                                                                    │
│  - Big Gin bonus = 31 points.                                                                                                │
│  - Undercut bonus = 10 points.                                                                                               │
│  - After a player knocks, the round ends. The knocking player gains the difference between each opposing player’s            │
│    deadwood score and their own, unless there is an undercut (the opposing player has a lower deadwood score).               │
│                                                                                                                              │
│  📌  Note:                                                                                                                   │
│  - If you would like to view the rules again during the game, you can type 'rules' before drawing a card on your turn.       │
╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
"""

    print(rules_text)
    # print(
    #     "\n"
    #     "╭───────────────────────── GIN RUMMY RULES ────────────────────────╮\n"
    #     "│                                                                  │\n"
    #     "│  🎯  Objective:                                                  │\n"
    #     "│  - Form sets and runs to eliminate deadwood (unmatched cards).   │\n"
    #     "│  - First to 100 points wins.                                     │\n"
    #     "│                                                                  │\n"
    #     "│  🎮  Gameplay:                                                   │\n"
    #     "│  1. Each player is dealt 10 cards.                               │\n"
    #     "│  2. Players take turns drawing and discarding.                   │\n"
    #     "│     - You can draw from either the deck or the top of the        │\n"
    #     "│       discard pile.                                              │\n"
    #     "│  3. You can knock if your deadwood is 10 points or less.         │\n"
    #     "│     - Deadwood refers to the cards left over in your hand that   │\n"
    #     "│       are not part of any set or run.                            │\n"
    #     "│     - Deadwood points are calculated as follows:                 │\n"
    #     "│       * Aces are worth 1 point.                                  │\n"
    #     "│       * Cards 2-9 are worth their face value.                    │\n"
    #     "│       * 10, J, Q, K are each worth 10 points.                    │\n"
    #     "│  4. 'Gin' is when you have no deadwood at all!                   │\n"
    #     "│     - Big Gin is when you have no deadwood, including the drawn  │\n"
    #     "│       card, and earns a bonus of +31 points.                     │\n"
    #     "│                                                                  │\n"
    #     "│  🃏  Definitions:                                                │\n"
    #     "│  - A set is a group of 3 or 4 cards of the same rank (e.g., 7♠,  │\n"
    #     "│    7♥, 7♦).                                                      │\n"
    #     "│  - A run is a sequence of 3 or more cards of the same suit in    │\n"
    #     "│    consecutive order (e.g., 4♠, 5♠, 6♠).                         │\n"
    #     "│                                                                  │\n"
    #     "│  🧮  Scoring:                                                    │\n"
    #     "│  - Deadwood points = points left in hand.                        │\n"
    #     "│  - Gin bonus = 25 points.                                        │\n"
    #     "│  - Big Gin bonus = 31 points.                                    │\n"
    #     "│  - Undercut bonus = 10 points.                                   │\n"
    #     "│  - After a player knocks, the round ends. The knocking player    │\n"
    #     "│    gains the difference between each opposing player’s deadwood  │\n"
    #     "│    score and their own deadwood score unless there is an         │\n"
    #     "│    undercut (the opposing player has a lower deadwood score).    │\n"
    #     "│                                                                  │\n"
    #     "│  📌  Note:                                                       │\n"
    #     "│  - If you would like to view the rules again during the game,    │\n"
    #     "│    you can type 'rules' before drawing a card on your turn.      │\n"
    #     "╰──────────────────────────────────────────────────────────────────╯\n"
    # )

def createTitleScreen():
    print('''
______________________________________________________________________________________________________

▗▖ ▗▖▗▄▄▄▖▗▖    ▗▄▄▖ ▗▄▖ ▗▖  ▗▖▗▄▄▄▖    ▗▄▄▄▖▗▄▖      ▗▄▄▖▗▄▄▄▖▗▖  ▗▖    ▗▄▄▖ ▗▖ ▗▖▗▖  ▗▖▗▖  ▗▖▗▖  ▗▖
▐▌ ▐▌▐▌   ▐▌   ▐▌   ▐▌ ▐▌▐▛▚▞▜▌▐▌         █ ▐▌ ▐▌    ▐▌     █  ▐▛▚▖▐▌    ▐▌ ▐▌▐▌ ▐▌▐▛▚▞▜▌▐▛▚▞▜▌ ▝▚▞▘ 
▐▌ ▐▌▐▛▀▀▘▐▌   ▐▌   ▐▌ ▐▌▐▌  ▐▌▐▛▀▀▘      █ ▐▌ ▐▌    ▐▌▝▜▌  █  ▐▌ ▝▜▌    ▐▛▀▚▖▐▌ ▐▌▐▌  ▐▌▐▌  ▐▌  ▐▌  
▐▙█▟▌▐▙▄▄▖▐▙▄▄▖▝▚▄▄▖▝▚▄▞▘▐▌  ▐▌▐▙▄▄▖      █ ▝▚▄▞▘    ▝▚▄▞▘▗▄█▄▖▐▌  ▐▌    ▐▌ ▐▌▝▚▄▞▘▐▌  ▐▌▐▌  ▐▌  ▐▌  
                                                                                                     
_______________________________________________________________________________________________________      
''') 
    # Initial prompt to start the game
    askToShowRules()
    input(r'''
╭────────────────────────────────────────────────────────────╮
│ 🎮  Ready to begin? Press [Enter] to start the game!       │
╰────────────────────────────────────────────────────────────╯
''')
    
def askToShowRules():
    # Ask the user if they want to see the rules
    while True:
        try:
            show_rules = input(r'''
╭────────────────────────────────────────────────────────────╮
│ 📝  Would you like to view the rules? (y/n):               │
╰────────────────────────────────────────────────────────────╯
> ''').strip().lower()
            if show_rules in ['y', 'n']:
                if show_rules == 'y':
                    showRules()
                return show_rules == 'y'
            else:
                raise ValueError("Oops! Please enter 'y' or 'n'.")
        except ValueError as e:
            print(f'''
╭────────────────────────────────────────────────────────────╮
│ ⚠️  {str(e):<55}│
╰────────────────────────────────────────────────────────────╯
''')


#---------------------- Player Functions --------------------
# Function to validate the player's identity. 
def startTurn(player_name):
    # Takes player's name in as a parameter
    # Asks the player to validate their first initial before starting their turn since the game is pass and play. 
    # Returns True if the player's first initial matches the input, otherwise returns False 
    input_name = str(input("Please type your first initial to start your turn: "))
    return input_name.lower() == player_name[0].lower()

def drawCard(deck: Deck, player: Player, short: bool = False):
    ## This for loop prints the images for the deck and discard piles
    print(" Deck: \t\tDiscard:")
    for i in range(6):
        print(deck.discarded[-1].cardBack[i] + "\t\t" + deck.discarded[-1].image[i])
    print()
    _, deadwood, melds = scoreDeadwood(player.hand, returnDeadwood=True, returnBestMeldsSeparated=True)
    for idx in range(6):
        print(" ".join(["".join([c.shortImage[idx] if i < len(meld) - 1 else c.image[idx] for i, c in enumerate(meld)]) for meld in melds] + [c.image[idx] for c in deadwood]))

    if short: return
    ## This while loop repeatedly asks for the player's choice until they enter either 'deck' or 'discard'
    while((choice:=input("\nWould you like the top card of the deck (type deck) or the discard pile (type discard): ")) not in ["deck", "discard"]):
        if choice == "rules":
            print("\033[16F\033[J", end="")
            showRules()
            input('Press ENTER to continue')
            print("\033[37F\033[J", end="")
            drawCard(deck, player, short=True)
            ## ^^ will need to handle clearing the screen and then restoring it
        else:
            print("\033[2F\033[JInvalid input, please enter either 'deck', 'discard', or 'rules'", end="");
    if choice == "deck": # move the deck top card to the player hand if choice is deck
        player.addCard(deck.getCard())
    elif choice == "discard": # move the discard top card to the player hand if choice is discard
        player.addCard(deck.discarded.pop())
    return player.hand[-1] # returns the chosen card

##----Prompts the Player to discard a card from their hand----
def discardCard(deck: Deck, player: Player):
    ## If the player's hand is empty, they can't discard a card
    if not len(player.hand):
        return []
    _, deadwood, melds = scoreDeadwood(player.hand, returnDeadwood=True, returnBestMeldsSeparated=True)
    for idx in range(6):
        print(" ".join(["".join([c.shortImage[idx] if i < len(meld) - 1 else c.image[idx] for i, c in enumerate(meld)]) for meld in melds] + [c.image[idx] for c in deadwood]))
    idx = 1
    for meld in melds + [[c] for c in deadwood]:
        for i in range(len(meld)):
            print(str(idx).rjust(3) + " " if i < len(meld) -1 else str(idx).center(7), end="")
            idx += 1
        print(" ", end="")
    print()
    ## While loop to repeatedly ask for a valid number to discard
    while(not((choice:=input(f"\nPlease enter the number (1{"-" + str(len(player.hand)) if len(player.hand) > 1 else ""}) of the card you'd like to discard: ")).isnumeric() and 1 <= int(choice) and int(choice) <= len(player.hand))):
        print("\033[2F\033[JInvalid input, please enter " + ("1." if len(player.hand) == 1 else f"a number between 1 and {len(player.hand)}."), end="");
    deck.discarded.append(player.hand.pop(player.hand.index([c for meld in melds + [[c] for c in deadwood] for c in meld][int(choice) - 1]))) # moves the chosen card to the deck's discard pile
    return player.hand[:]# returns the player's hand

# This function loops through all players besides the knocking player and prompts them to add deadwood cards to the knocker's melds
# General rule is that new melds cannot be created by laying off.
# param knockPlayer should be the player who knocked
# param players should be list of all players
# param deck is the deck class used for the game
def layOffCards(knockPlayer, players, deck):
    # NOTE: Cards that are laid off are actually added to a fake player melds list and also added to the discard pile
    # This prevents the knocking player from creating new melds and having a lower score after layoffs
    knockScore, knockMeldsSep = scoreDeadwood(knockPlayer.hand, returnBestMeldsSeparated=True)
    
    # 1st make sure that the knocker doesn't have gin or big gin 
    if knockScore == 0:
        return
    
    passCounter = 0

    # Borrowed Keaden's _printCards helper func
    def _printCards(deadwood, melds): ## prints the player's cards, grouped by melds
        for idx in range(6):
            print(" ".join(["".join([c.shortImage[idx] if i < len(meld) - 1 else c.image[idx] for i, c in enumerate(meld)]) for meld in melds] + [c.image[idx] for c in deadwood]))

    # Loop should end when all the players besides the knocker have passed 
    while passCounter < len(players) - 1:
        # Loop through all players besides the knocker
        for player in players:
            if player.name != knockPlayer.name:
                print(f"{player.name}'s turn to lay off deadwood:")
                print()

                # Display the kncoking player's melds
                print(f"{knockPlayer.name}'s melds:")
                _printCards([], knockMeldsSep)
                print()

                playerDeadwood = scoreDeadwood(player.hand, returnDeadwood=True)[1]

                # Display the laying off player's deadwood
                print(f"{player.name}'s Deadwood:")
                _printCards(playerDeadwood, [])
                print()

                # I couln't figure out how to allow the player to select the meld to put it in if there's a duplicate without using a dictionary or set which requires Card to be hashable
                # For now, the loop should prioritize putting cards in runs by running through in reverse
                # Check if the player has any deadwood that they can lay off
                # NOTE: players can not create new melds by laying off, can only add to existing melds
                canLayOff = [] 
                # loops through twice to account for adding 2 cards that are less than a run (2 is the max amt of cards for which this would be the case)
                for i in range(2):
                    for card in playerDeadwood:
                        for i in range(len(knockMeldsSep)-1, 0, -1):
                            if scoreDeadwood(knockMeldsSep[i] + [card]) == 0:
                                canLayOff.append(card)
                                player.hand.remove(card)
                                deck.discard(card)
                                knockMeldsSep[i].append(card)
                                knockMeldsSep[i].sort(key=lambda card: card.value)
                                break
                            
                    playerDeadwood = scoreDeadwood(player.hand, returnDeadwood=True)[1]

                if len(canLayOff) > 0:
                    print(f"{player.name} can lay off their", *[str(card.value) + " of " + card.suit + ("," if (len(canLayOff) > 1 and card != canLayOff[-1]) else "")  for card in canLayOff])
                    print()

                    playerScore, playerDeadwood, playerMeldsSep = scoreDeadwood(player.hand, returnDeadwood=True, returnBestMeldsSeparated=True)

                    # Display the laying off player's hand
                    print(f"{player.name}'s new hand:")
                    _printCards(playerDeadwood, playerMeldsSep)
                    print()
                    print(f"Deadwood score: {playerScore}")
                    print()

                    # Confirmation to make sure players know what's going on 
                    # It doesn't actually matter what the player types 
                    # I wasn't too sure on how to implement this, but without it, everything happens isntantly (Could use a delay instead?)
                    input('Please press [Enter] to continue.')

                    print("\033[32F\033[J")
                    
                    passCounter = 1
                else:
                    print(f"{player.name} can not lay off any cards.")
                    print()

                    input('Please press [Enter] to continue.')
                    
                    print("\033[22F\033[J")

                    passCounter += 1
                    if passCounter >= len(players) - 1:
                        break

    print("Players have finished laying off their cards")


##----This function is designed to be used in a while loop, it returns true if the hand continues, false if a player knocks----
def playerTakeTurn(deck: Deck, player: Player):
    drawCard(deck, player) ## start player's turn by drawing a card
    print()
    score, deadwood, melds = scoreDeadwood(player.hand, returnDeadwood=True, returnBestMeldsSeparated=True)

    ## Define helper functions
    def _ask(s): ## asks the past string, repeats until 'y' or 'n' is entered, returns bool
        while not (w:=input('\n' + s)[0].lower()) in ['y', 'n']:
            print("\033[2F\033[JPlease enter 'y' or 'n'.", end="")
        return w == 'y'
    def _printCards(): ## prints the player's cards, grouped by melds
        for idx in range(6):
            print(" ".join(["".join([c.shortImage[idx] if i < len(meld) - 1 else c.image[idx] for i, c in enumerate(meld)]) for meld in melds] + [c.image[idx] for c in deadwood]))

    ## Conditions to check if player can knock
    if not score: ## Big Gin
        _printCards()
        if _ask("Wow! You have Big Gin! Would you like to knock to win the hand and get bonus points? [y/n]: "):
            print("\033[27F\033[J")
            return False
        print("\033[9F\033[J")
    elif len(deadwood) == 1: ## Gin
        _printCards()
        if _ask("You have Gin! Would you like to knock to win the hand? [y/n]: "):
            print("\033[27F\033[JThe card that wasn't part of your Gin has been discarded for you.")
            deck.discard(player.hand.pop(player.hand.index(deadwood[0])))
            return False
        print("\033[9F\033[J")
    elif score <= 10: ## regular knocking condition
        _printCards()
        if _ask("Would you like to knock to end the hand? [y/n]: "):
            print("\033[27F\033[JThe card that minimizes your deadwood has been discarded for you.")
            deck.discard(player.hand.pop(player.hand.index(max(deadwood, key=lambda x: x.value))))
            return False
        print("\033[9F\033[J")

    ## End player's turn by discarding a card
    discardCard(deck, player)
    #raise KeyboardInterrupt
    print(f"\033[29F\033[J", end="")
    return True

# param cards should be a list of Card objects
def pairInHand(cards):
    """Returns True if a list of cards has at least one pair (two cards of one value), False otherwise"""
    # This version only returns True if a pair exists for any value, false if more than 2 for a value
    # Creates a list out of only the values of the cards
    value_list = [card.value for card in cards]
    
    for v in value_list:
        # If there is only two of any value in the list, return True
        if value_list.count(v) == 2:
            return True
# Function to calculate the total points for knocking player based on deadwood in other players' hands
# param player should be a Player object representing the player who knocked, while players is list of players
def scoreKnockPoints(player, players):
    knockDeadwood = scoreDeadwood(player.hand)  # Deadwood points of the player who knocked
    for p in players:
       if p != player:
            # Calculate the deadwood of each player and compare it with the player who knocked
            deadwood = scoreDeadwood(p.hand)
            # If the deadwood of the player is less than the player who knocked, add the difference to the player who knocked
            # If the knocking player has Gin or Big Gin, the undercut bonus in the next case will never apply
            if deadwood > knockDeadwood or knockDeadwood == 0:
                player.addPoints(deadwood - knockDeadwood)
            # If the deadwood of the player p is greater than the player who knocked, add the difference and 25 bonus points to player p
            else:
                p.addPoints(knockDeadwood - deadwood + 25)

# param player should be the player who knocks/goes out
def addBonusPoints(player: Player):
    if scoreDeadwood(player.hand) == 0:
        # A player gets a big gin bonus (+31 points) if they knock with 11 cards in their hand with no deadwood
        if len(player.hand) == 11:
            print(f"{player.name} gets a Big Gin Bonus! +31 points")
            player.addPoints(31)
        # A player gets a gin bonus (+25 points) if they knock with 10 cards in their hand with no deadwood (after discarding)
        elif len(player.hand) == 10:
            print(f"{player.name} gets a Gin Bonus! +25 points")
            player.addPoints(25)

def gameFinish(players):
    # This function checks if any player has 100 points and returns True if any player has at least 100 points
    for player in players:
        if player.points >= 100:
            return True
    return False

# param hand should be a list of Card objects representing a player's hand
# set returnDeadwood to true to get cards counted as deadwood
# Set returnBestMelds to true if you want to also get the melds that are being considered for the scoring (Could be useful for UI and testing)
# set returnBestMeldsSeparated to true to get best melds as a list of lists
def scoreDeadwood(hand, returnDeadwood=False, returnBestMelds=False, returnBestMeldsSeparated=False):
    """Deadwood are cards that are not part of any melds. 
    This function finds the minimum total value of deadwood in a player's hand and returns that value.
    (normal cards are worth their numeric value, aces worth 1, face cards worth 10)."""

    best = []  # Keeps track of overall best combination of melds
    bestSeparated = []  # Stores best melds as separate lists
    lowestScore = deadwoodHelper(hand, [])  # Baseline score is assuming there are no melds in the hand
    
    meldsNotSorted = findAllValidMelds(hand)  # Gets a list of all possible melds in the hand

    # Sorts melds list to prioritize longer melds first
    meldsSorted = sorted(meldsNotSorted, key=lambda meld : len(meld), reverse=True)
 
    # These loops should iterate through every combination of melds in melds list
    for i in range(len(meldsSorted)):
        current = meldsSorted[i][:]
        currentSeparated = [meldsSorted[i][:]]

        for j in range(len(meldsSorted)):
            # Referenced https://stackoverflow.com/questions/19211828/using-any-and-all-to-check-if-a-list-contains-one-set-of-values-or-another
            # This checks if there are any matching cards between current and melds[j] by seeing if any card in current exists in melds[j]
            # This should prevent current from containing any duplicate cards
            if (not any(card in meldsSorted[j] for card in current)):
                # Adds the meld to current if it does not contain duplicates
                current.extend(meldsSorted[j])
                currentSeparated.append(meldsSorted[j])
            else:
                continue

        # if the resulting score is less than the current lowest, set lowest to the new score
        currentScore = deadwoodHelper(hand, current)

        if currentScore < lowestScore:
            best = current[:]
            bestSeparated = [meld[:] for meld in currentSeparated] 
            lowestScore = currentScore  

    deadwood = [card for card in hand if card not in best]

    # Returns the best melds list as a separated list of lists
    if returnBestMeldsSeparated:
        if returnDeadwood:
            return (lowestScore, deadwood, bestSeparated) if not returnBestMelds else (lowestScore, deadwood, best, bestSeparated)
        else:
            return (lowestScore, bestSeparated) if not returnBestMelds else (lowestScore, best, bestSeparated)
    
    # Returns the cards counted as deadwood if returnDeadwood is true
    if returnDeadwood:
        return (lowestScore, deadwood) if not returnBestMelds else (lowestScore, deadwood, best)

    # Only returns lowestScore if returnBestMelds is False, otherwise it returns lowestScore and the best combo of melds
    return lowestScore if not returnBestMelds else (lowestScore, best)

# Helper func for scoreDeadwood, takes in a player's hand and the current melds being considered
# Returns the sum of the cards not in any melds
def deadwoodHelper(hand, currentMelds):
    score = 0

    for card in hand:
        if card not in currentMelds:
            # This makes face cards worth 10 points
            score += min(card.value, 10)
    
    return score

# param hand should be a list of Card objects representing a player's hand
def findAllValidMelds(hand):
    """Finds all possible melds in a hand and returns it as a lists of lists"""
    if len(hand) < 3:
        return []  # Returns empty list if hand is less than 3 cards, equiv to no melds

    # --------------------- Searching for Sets ---------------------
    sets_list = []

    # Sorts the hand based on the value of the cards
    value_sort = sorted(hand, key=lambda card : card.value)

    # The following loop logic should keep track of a card value(begins with 1st card in list) and compare the succesive cards' values with it
    # If the values match, then the counter should increment by 1, and if the count is >= 3, then the current grouping should be added to sets_list
    # If the values don't match, then the card value should be set to the current card's value and the counter should be set to 1
    count = 1  # Count starts at 1 since loop begins at 2nd card and 1st card is considered here
    value_check = value_sort[0].value
    temp_list = [value_sort[0]]

    # This list removes the first card from being checked since it has already been considered
    check_list = value_sort[1:]

    for card in check_list:
        if card.value == value_check:
            count += 1
            # Adds current cards to a temporary list so that they can be added if they make a meld
            temp_list.append(card)
        else:
            # Resets values to match the current card when values don't match
            value_check = card.value
            count = 1
            temp_list = [card]

        if count >= 3:
            # Adds a copy of the temporary list if the cards form a meld
            # if a set has 4 cards, this needs to account for the different combinations of 3 cards with different suits
            if count == 4:
                sets_list.append(temp_list[1:])
                sets_list.append(temp_list[:1] + temp_list[2:])
                sets_list.append(temp_list[:2] + temp_list[3:])

            # This accounts for all 4 cards and also first combination of 3 cards
            sets_list.append(temp_list[:])


    # --------------------- Searching for Runs ---------------------
    runs_list = []

    # Sorts the value list by suit so that runs are separated
    suit_sort = sorted(value_sort, key=lambda card : card.suit)

    # This loop should compare the current card with the previous card and see if it is equal in suit and incremented in value by 1
    # The loop begins with the 2nd card and the 1st card is considered as the previous card
    count = 1
    last_card = suit_sort[0]
    temp_list = [last_card]

    check_list = suit_sort[1:]
    
    for card in check_list:
        if (card.value == last_card.value + 1) and (card.suit == last_card.suit):
            count += 1
            temp_list.append(card)
        else:
            count = 1
            temp_list = [card]

        if count >= 3:
            # If the run has more than 3 cards, this loop adds the runs that exist within that run
            if count >= 4:
                for i in range(count-3):
                    runs_list.append(temp_list[(i+1):])
            # Adds the full run to runs_list
            runs_list.append(temp_list[:])

        # Makes the current card the "previous" card at the end of the loop
        last_card = card


    out = []
    # .extend used to combine the lists
    out.extend(sets_list)
    out.extend(runs_list)

    return out

#Prints a table in the terminal of the standings of all players and their scores
def scoreTable(players, gameFinish = False):
    standings = sorted(players, key=lambda x: x.points, reverse=True)  # Sort players by points in descending order
    print("\n" + "-" * 50)
    print("Standings:")
    print("-" * 50)
    print(f"{'Rank':<10} {'Player':<15} {'Points':<10}")
    print("-" * 50)
    rank = 1
    winners = []
    icon_map = {1: " 🥇", 2: " 🥈", 3: " 🥉", 4: " 4        "}
    previousPoints = standings[0].points
    for player in standings:
        if player.points != previousPoints:
            rank += 1
            previousPoints = player.points
        if rank == 1:
            winners.append(player.name)
        if not gameFinish:
            print(f"{rank:<10} {player.name:<17} {player.points:<10}")
        else:
            print(f"{icon_map.get(rank):<9} {player.name:<17} {player.points:<10}")
        print("-" * 50)
    print("\n")
    if gameFinish:
        print("Game Finish!")
        for _ in range(3):
            time.sleep(0.5)
        print("\n")
        print(f"{', '.join(winners)} win(s) the game with {standings[0].points} points!")
        game_over_animation()
    print("\n")

# Function to display a game over animation
def game_over_animation():
    fireworks = ["🎇", "🎆"]
    for i in range(15):
        for firework in fireworks:
            print(f"\r{firework * 10}", end="", flush=True)
            time.sleep(0.2)
    print("\n")


# -------------------------- UNUSED FUNCTIONS --------------------------


# Creates a tkinter window to display the scoreboard
def createScoreTable(players):
    import tkinter as tk
    from tkinter import ttk
    # Sort by score descending
    players_sorted = sorted(players, key=lambda x: x.points, reverse=True)

    # GUI setup
    root = tk.Tk()
    root.title("Player Scoreboard")
    root.geometry("1000x900")
    root.configure(bg="lightblue")

    # Center the window on the screen
    width = 600
    height = 400
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")

    # Create a frame for the scoreboard
    frame = tk.Frame(root, bg="lightblue")
    frame.pack(expand=True)

    # Create a title label 
    title = tk.Label(frame, text="Scoreboard", font=("Helvetica", 28, "bold"), fg="black", bg="lightblue")
    title.grid(row=0, column=0, columnspan=3, pady=(10, 20))

    # Create a label for each column header
    headers = ["Rank", "Player", "Score"]
    for i, h in enumerate(headers):
        label = tk.Label(frame, text=h, font=("Helvetica", 18, "bold"), bg="#444", fg="white", width=12, padx=5, pady=5)
        label.grid(row=1, column=i, padx=2, pady=2)

    # Create ranks and track previous score
    rank = 1
    prev_score = players_sorted[0].points

    # Create a label for each player
    colors = ["#FFD700", "#C0C0C0", "#CD7F32"]  # gold, silver, bronze
    for i,p in enumerate(players_sorted, start = 2):
        # Adjust rank according to score
        if p.points != prev_score:
            rank += 1
            prev_score = p.points
        
        # Set background and foreground colors based on rank
        bg_color = colors[rank - 1] if rank <= 3 else "#333"
        fg_color = "#000" if rank <= 3 else "white"
        
        # Create labels for rank, player name, and score
        tk.Label(frame, text=rank, bg=bg_color, fg=fg_color, font=("Helvetica", 16), width=14, padx=10, pady=5).grid(row=i, column=0)
        tk.Label(frame, text=p.name, bg=bg_color, fg=fg_color, font=("Helvetica", 16), width=14, padx=10, pady=5).grid(row=i, column=1)
        tk.Label(frame, text=p.points, bg=bg_color, fg=fg_color, font=("Helvetica", 16), width=14, padx=10, pady=5).grid(row=i, column=2)
    root.mainloop()

#returns the highest card(s) in a list of cards
def highestCard(cards):
    highest_card = []
    # Loop through each card in the list of cards
    for card in cards:
        # If the highest_card list is empty or the current card is higher than the highest card(s) in the list, 
        # store card in highest_card
        if not highest_card or card.value > highest_card[0].value:
            highest_card = [card]
        elif card.value == highest_card[0].value:
            highest_card.append(card)
    return highest_card   # Return the highest card(s)

# param cards should be a list of Card objects
def pairInHand(cards):
    """Returns True if a list of cards has at least one pair (two cards of one value), False otherwise"""
    # This version only returns True if a pair exists for any value, false if more than 2 for a value
    # Creates a list out of only the values of the cards
    value_list = [card.value for card in cards]
    
    for v in value_list:
        # If there is only two of any value in the list, return True
        if value_list.count(v) == 2:
            return True

    # return False if no values have a count of 2
    return False

# Function to calculate the total value of a hand of cards
def sumValueOfHand(hand):
    total = 0  # initialized to 0 to ensure that the summation starts from zero.
    for card in hand: #loop through each card in the hand
        total += card.value  # Add the value of each card to the total
    return total # Return the total value of the hand

# if __name__ == '__main__':
#     main()

