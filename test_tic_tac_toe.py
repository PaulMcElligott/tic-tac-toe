#!/usr/bin/env python3
"""
Unit Tests for Tic Tac Toe Game - Teaching Edition
This simplified version focuses on core testing concepts.

KEY CONCEPTS:
1. unittest.TestCase - base class for all test classes
2. setUp() - runs before each test to prepare fresh data
3. self.assert*() methods - check if conditions are true
4. Test classes organize related tests together
"""

import unittest
from tic_tac_toe import TicTacToe


class TestGameInitialization(unittest.TestCase):
    """Test that the game starts in the correct state.
    
    Purpose: Verify initial conditions are set up properly.
    This ensures the game is ready before any moves are made.
    """
    
    def setUp(self):
        """This runs BEFORE each test method.
        
        Why? We need a fresh, clean game for each test.
        This prevents one test from affecting another.
        """
        self.game = TicTacToe()
    
    def test_board_is_empty_at_start(self):
        """Assert: Board should have 9 empty cells when game starts.
        
        What we're checking:
        - The board list has 9 elements
        - All elements are empty strings ''
        """
        self.assertEqual(self.game.board, ['', '', '', '', '', '', '', '', ''])
        # assertEqual checks if two values are the same

    
    def test_player_x_goes_first(self):
        """Assert: The first player should always be X.
        
        This is a game rule - X always moves first in Tic Tac Toe.
        """
        self.assertEqual(self.game.current_player, 'X')


class TestMakingMoves(unittest.TestCase):
    """Test placing moves on the board.
    
    Purpose: Verify that the make_move() function works correctly.
    """
    
    def setUp(self):
        """Create a fresh game for each test."""
        self.game = TicTacToe()
    
    def test_make_move_places_player_symbol(self):
        """Assert: When a player makes a move, their symbol appears on the board.
        
        Steps:
        1. Player X makes a move at position 0 (top-left)
        2. Check that position 0 now contains 'X'
        
        This tests that make_move() actually modifies the board.
        """
        self.game.make_move(0)  # X plays at position 0
        self.assertEqual(self.game.board[0], 'X')  # Verify X is there


class TestPlayerSwitching(unittest.TestCase):
    """Test switching between players.
    
    Purpose: Verify that players alternate turns correctly.
    Game flow: X plays → switch to O → O plays → switch to X (repeat)
    """
    
    def setUp(self):
        """Create a fresh game for each test."""
        self.game = TicTacToe()
    
    def test_switch_from_x_to_o(self):
        """Assert: After X's turn, switch_player() should set current player to O.
        
        This tests one direction of the switch.
        """
        # Before: current_player should be 'X'
        self.game.switch_player()
        # After: current_player should be 'O'
        self.assertEqual(self.game.current_player, 'O')
    
    def test_switch_from_o_back_to_x(self):
        """Assert: Switching twice should alternate back to X.
        
        This tests that the switch is reversible.
        X → switch → O → switch → X
        """
        self.game.switch_player()  # X becomes O
        self.game.switch_player()  # O becomes X again
        self.assertEqual(self.game.current_player, 'X')


class TestWinDetection(unittest.TestCase):
    """Test detecting winning conditions.
    
    Purpose: Verify that check_winner() correctly identifies when someone wins.
    A win requires 3 of the same symbol in a row (horizontal, vertical, or diagonal).
    """
    
    def setUp(self):
        """Create a fresh game for each test."""
        self.game = TicTacToe()
    
    def test_horizontal_win(self):
        """Assert: Three X's in a row horizontally is a win.
        
        Board visualization (positions 0-8):
        [X, X, X]   <- This is the top row
        [ ,  ,  ]
        [ ,  ,  ]
        
        assertTrue checks if the condition is True (win detected).
        """
        self.game.board = ['X', 'X', 'X', '', '', '', '', '', '']
        self.assertTrue(self.game.check_winner())
    
    def test_diagonal_win(self):
        """Assert: Three symbols on a diagonal is a win.
        
        Board visualization:
        [X,  ,  ]
        [ , X,  ]
        [ ,  , X]
        
        The diagonal from top-left to bottom-right.
        """
        self.game.board = ['X', '', '', '', 'X', '', '', '', 'X']
        self.assertTrue(self.game.check_winner())
    
    def test_no_winner_empty_board(self):
        """Assert: An empty board has no winner.
        
        assertFalse checks if the condition is False (no win).
        """
        self.assertFalse(self.game.check_winner())
    
    def test_no_winner_incomplete_line(self):
        """Assert: Two in a row doesn't count as a win.
        
        Board visualization:
        [X, X,  ]   <- Only 2 X's, not 3
        [ ,  ,  ]
        [ ,  ,  ]
        
        Need exactly 3 to win.
        """
        self.game.board = ['X', 'X', '', '', '', '', '', '', '']
        self.assertFalse(self.game.check_winner())


class TestDrawDetection(unittest.TestCase):
    """Test detecting when the game is a draw.
    
    Purpose: Verify that check_draw() correctly identifies tied games.
    A draw occurs when the board is full but no one has won.
    """
    
    def setUp(self):
        """Create a fresh game for each test."""
        self.game = TicTacToe()
    
    def test_full_board_is_draw(self):
        """Assert: A completely filled board with no winner is a draw.
        
        Board visualization (all 9 positions filled):
        [X, O, X]
        [X, O, O]
        [O, X, X]
        
        No player has 3 in a row, so it's a draw.
        """
        self.game.board = ['X', 'O', 'X',
                          'X', 'O', 'O',
                          'O', 'X', 'X']
        self.assertTrue(self.game.check_draw())
    
    def test_empty_board_not_draw(self):
        """Assert: An empty board is not a draw.
        
        A game hasn't been played yet, so it can't be a draw.
        Draws only happen when the board is completely full.
        """
        self.assertFalse(self.game.check_draw())


# This allows running the tests from the command line
if __name__ == '__main__':
    # verbosity=2 shows detailed output for each test
    # You'll see: test name, what it tests, and PASS/FAIL result
    unittest.main(verbosity=2)