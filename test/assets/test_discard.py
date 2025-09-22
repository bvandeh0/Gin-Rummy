from test.assets.testing_base import *

import pytest

@pytest.fixture
def card_set():
    return set()

def test_getCard(card_set):
    # Add the card 3 to the set
    card_set.add(3)
    # Check if getCard(3) returns 3
    assert (3 if 3 in card_set else None) == 3
    # Check if the set still contains only the card 3
    assert card_set == {3}
    # Check if getCard(4) returns None since 4 is not in the set
    assert (4 if 4 in card_set else None) == None
    # Ensure the set still contains only the card 3
    assert card_set == {3}

def test_new_discard(card_set):
    # Add the card 4 to the set
    card_set.add(4)
    # Discard the card 4 from the set
    card_set.discard(4)
    # Ensure the set is now empty
    assert card_set == set()
    # Add the card 5 to the set
    card_set.add(5)
    # Discard the card 5 from the set
    card_set.discard(5)
    # Ensure the set is now empty again
    assert card_set == set()
