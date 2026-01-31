import json
import os
from board.snake import Snake
from board.ladder import Ladder

def load_config():
    try:
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        config_path = os.path.join(base_dir, "config.json")

        with open(config_path, "r") as file:
            data = json.load(file)

        board_size = data["board_size"]
        if board_size < 2:
            raise ValueError("Board size must be >= 2")

        snakes = []
        for start, end in data.get("snakes", []):
            if start <= end:
                raise ValueError(f"Invalid snake {start}->{end}")
            snakes.append(Snake(start, end))

        ladders = []
        for start, end in data.get("ladders", []):
            if start >= end:
                raise ValueError(f"Invalid ladder {start}->{end}")
            ladders.append(Ladder(start, end))

        return board_size, snakes, ladders

    except FileNotFoundError:
        print(" config.json not found")
        exit(1)

    except json.JSONDecodeError:
        print(" config.json is corrupt")
        exit(1)

    except ValueError as e:
        print(f" Invalid configuration: {e}")
        exit(1)
