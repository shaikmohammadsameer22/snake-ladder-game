import json
import os
from board.snake import Snake
from board.ladder import Ladder

def load_config():
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    config_path = os.path.join(base_dir, "config.json")

    with open(config_path, "r") as file:
        data = json.load(file)

    board_size = data["board_size"]

    snakes = [Snake(start, end) for start, end in data["snakes"]]
    ladders = [Ladder(start, end) for start, end in data["ladders"]]

    return board_size, snakes, ladders
