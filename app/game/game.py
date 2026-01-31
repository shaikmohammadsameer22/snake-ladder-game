from dice.dice import Dice
from player.player import Player
from board.board import Board
from board.snake import Snake
from board.ladder import Ladder
from config.config_loader import load_config
class Game:
    
    def __init__(self,players):
        self.players= players
        self.dice = Dice()
        board_size, snakes, ladders = load_config()
        self.board = Board(board_size, snakes, ladders)
        self.game_over = False
        self.current_turn = 0
    def turn(self):
        self.current_player = self.players[self.current_turn]
        steps = self.dice.generate()
        print(f"{self.current_player.name} got {steps}")
        
        result = self.board.get_next_position(
            self.current_player.position,
            steps
        )

        newposition = result[0]
        event = result[1]

        if event:
                if event[0] == "snake":
                    print(f"Snake bite! {event[1]} → {event[2]}")
                elif event[0] == "ladder":
                    print(f"Ladder! {event[1]} → {event[2]}")
        self.current_player.position=newposition
        if self.current_player.position == self.board.size:
            print(f"{self.current_player.name} WON the game!")
            self.game_over = True
            return
        self.current_turn = (self.current_turn + 1) % len(self.players)
    def start(self):
        while not self.game_over:
            self.turn()
            for player in self.players:
                print(f"{player.name} is at position {player.position}")




