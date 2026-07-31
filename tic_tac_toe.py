#!/usr/bin/env python3
"""
Tic Tac Toe - Terminal Version
A retro terminal-styled tic-tac-toe game for two players.
"""

from typing import List, Tuple


class TicTacToe:
    """A tic-tac-toe game with terminal UI."""
    
    # ANSI color codes for retro terminal aesthetic
    GREEN = '\033[92m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    
    def __init__(self):
        """Initialize the game."""
        self.board: List[str] = ['', '', '', '', '', '', '', '', '']
        self.current_player = 'X'
        self.game_active = True
        
        # All winning combinations (indices)
        self.winning_conditions = [
            [0, 1, 2],  # Top row
            [3, 4, 5],  # Middle row
            [6, 7, 8],  # Bottom row
            [0, 3, 6],  # Left column
            [1, 4, 7],  # Middle column
            [2, 5, 8],  # Right column
            [0, 4, 8],  # Diagonal top-left to bottom-right
            [2, 4, 6]   # Diagonal top-right to bottom-left
        ]
    
    def display_board(self) -> None:
        """Display the current board state."""
        print(f"\n{self.GREEN}{self.BOLD}  Tic Tac Toe{self.RESET}\n")
        
        for i in range(3):
            row_start = i * 3
            row_cells = []
            
            for j in range(3):
                cell_index = row_start + j
                cell_value = self.board[cell_index] or str(cell_index + 1)
                
                # Color X and O green
                if self.board[cell_index]:
                    cell_value = f"{self.GREEN}{self.BOLD}{cell_value}{self.RESET}"
                
                row_cells.append(f" {cell_value} ")
            
            print(f"{self.GREEN}{'│'.join(row_cells)}{self.RESET}")
            
            if i < 2:
                print(f"{self.GREEN}───┼───┼───{self.RESET}")
        
        print()
    
    def get_player_move(self) -> int:
        """Get and validate player's move."""
        while True:
            try:
                choice = input(f"{self.GREEN}Player {self.current_player}'s turn (1-9): {self.RESET}")
                cell_index = int(choice) - 1
                
                if cell_index < 0 or cell_index > 8:
                    print(f"{self.GREEN}Invalid! Choose 1-9.{self.RESET}")
                    continue
                
                if self.board[cell_index] != '':
                    print(f"{self.GREEN}Cell already taken!{self.RESET}")
                    continue
                
                return cell_index
            
            except ValueError:
                print(f"{self.GREEN}Invalid input! Enter a number 1-9.{self.RESET}")
    
    def check_winner(self) -> bool:
        """Check if the current player has won."""
        for condition in self.winning_conditions:
            a, b, c = condition
            
            # All three cells must be filled
            if self.board[a] == '' or self.board[b] == '' or self.board[c] == '':
                continue
            
            # All three cells must match the current player
            if self.board[a] == self.board[b] == self.board[c]:
                return True
        
        return False
    
    def check_draw(self) -> bool:
        """Check if the board is full (draw)."""
        return '' not in self.board
    
    def make_move(self, cell_index: int) -> None:
        """Make a move on the board."""
        self.board[cell_index] = self.current_player
    
    def switch_player(self) -> None:
        """Switch to the other player."""
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def play_turn(self) -> None:
        """Execute one full turn."""
        self.display_board()
        cell_index = self.get_player_move()
        self.make_move(cell_index)
        
        if self.check_winner():
            self.display_board()
            print(f"{self.GREEN}{self.BOLD}🎮 Player {self.current_player} Wins!{self.RESET}\n")
            self.game_active = False
        elif self.check_draw():
            self.display_board()
            print(f"{self.GREEN}{self.BOLD}🤝 It's a Draw!{self.RESET}\n")
            self.game_active = False
        else:
            self.switch_player()
    
    def reset(self) -> None:
        """Reset the game."""
        self.board = ['', '', '', '', '', '', '', '', '']
        self.current_player = 'X'
        self.game_active = True
    
    def run(self) -> None:
        """Main game loop."""
        print(f"\n{self.GREEN}{self.BOLD}Welcome to Tic Tac Toe{self.RESET}")
        print(f"{self.GREEN}Type a number (1-9) to make your move{self.RESET}\n")
        
        while self.game_active:
            self.play_turn()
        
        # Ask if they want to play again
        while True:
            again = input(f"{self.GREEN}Play again? (y/n): {self.RESET}").lower().strip()
            if again in ['y', 'yes']:
                self.reset()
                self.run()
                break
            elif again in ['n', 'no']:
                print(f"{self.GREEN}Thanks for playing!{self.RESET}\n")
                break
            else:
                print(f"{self.GREEN}Please type 'y' or 'n'{self.RESET}")


def main():
    """Entry point for the game."""
    game = TicTacToe()
    game.run()


if __name__ == '__main__':
    main()
