from test.assets.testing_base import *
from CardGames import *

startTurn("Alice") # Enter correct initials. This should return True
startTurn("Bob") # Enter correct initials. This should return True
startTurn("Alice") # Enter incorrect initials. This should return False
startTurn("Bob") # Enter incorrect initials. This should return False
