from player.player import Player
from game.game import Game

while True:
    try:
        num_players = int(input("Enter number of players (min 2): "))
        if num_players < 2:
            print("At least 2 players required.")
            continue
        break
    except ValueError:
        print("Please enter a valid number.")


players = []

for i in range(num_players):
    name = input(f"Enter name of player {i+1}: ")
    players.append(Player(name))

game = Game(players)
game.start()
