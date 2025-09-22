from unittest.mock import patch
from io import StringIO

def test_show_rules():
    expected_output = (
        "\n"
        "╭───────────────────────── GIN RUMMY RULES ─────────────────────────╮\n"
        "│                                                                  │\n"
        "│  🎯  Objective:                                                  │\n"
        "│  - Form sets and runs to eliminate deadwood (unmatched cards).  │\n"
        "│  - First to 100 points wins.                                     │\n"
        "│                                                                  │\n"
        "│  🎮  Gameplay:                                                   │\n"
        "│  1. Each player is dealt 10 cards.                               │\n"
        "│  2. Players take turns drawing and discarding.                   │\n"
        "│  3. You can knock if your deadwood is 10 points or less.         │\n"
        "│  4. 'Gin' is when you have no deadwood at all!                   │\n"
        "│                                                                  │\n"
        "│  🧮  Scoring:                                                    │\n"
        "│  - Deadwood points = points left in hand.                        │\n"
        "│  - Gin bonus = 25 points.                                        │\n"
        "│  - Undercut bonus = 10 points.                                   │\n"
        "╰──────────────────────────────────────────────────────────────────╯\n"
    )
    with patch("sys.stdout", new=StringIO()) as fake_out:
        showRules()
        assert fake_out.getvalue() == expected_output

def test_create_title_screen():
    # Mock tkinter components to test the title screen creation
    with patch("source.CardGames.tk.Tk") as mock_tk:
        mock_root = MagicMock()
        mock_tk.return_value = mock_root

        createTitleScreen()

        # Verify that the tkinter window was created and configured
        mock_tk.assert_called_once()
        mock_root.title.assert_called_once_with("Gin Rummy")
        mock_root.geometry.assert_called_once_with("1000x900")
        mock_root.configure.assert_called_once_with(bg="lightblue")

        # Verify that the mainloop was called
        mock_root.mainloop.assert_called_once()


from unittest.mock import patch, MagicMock
from test.assets.testing_base import *
from CardGames import askToShowRules, showRules

def test_ask_to_show_rules_yes():
    # Mock input to simulate the user entering 'y'
    with patch("builtins.input", side_effect=["y"]), patch("source.CardGames.showRules") as mock_show_rules:
        result = askToShowRules()
        assert result is True  # The function should return True
        mock_show_rules.assert_called_once()  # Ensure showRules is called

def test_ask_to_show_rules_no():
    # Mock input to simulate the user entering 'n'
    with patch("builtins.input", side_effect=["n"]), patch("source.CardGames.showRules") as mock_show_rules:
        result = askToShowRules()
        assert result is False  # The function should return False
        mock_show_rules.assert_not_called()  # Ensure showRules is not called

def test_ask_to_show_rules_invalid_then_yes():
    # Mock input to simulate invalid input followed by 'y'
    with patch("builtins.input", side_effect=["invalid", "y"]), patch("source.CardGames.showRules") as mock_show_rules:
        result = askToShowRules()
        assert result is True  # The function should return True
        mock_show_rules.assert_called_once()  # Ensure showRules is called


createTitleScreen()
showRules()