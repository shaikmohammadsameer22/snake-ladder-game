from board.snake import Snake
from board.ladder import Ladder

class Board:
    def __init__(self, size, snakes=None, ladders=None):
        self.size = size
        self.snakes = snakes if snakes else []
        self.ladders = ladders if ladders else []

    def get_next_position(self, current_position, steps):
        tentative_position = current_position + steps

        if tentative_position > self.size:
            return current_position, None

        for snake in self.snakes:
            if snake.start == tentative_position:
                return snake.end, ("snake", snake.start, snake.end)

        for ladder in self.ladders:
            if ladder.start == tentative_position:
                return ladder.end, ("ladder", ladder.start, ladder.end)

        return tentative_position, None
