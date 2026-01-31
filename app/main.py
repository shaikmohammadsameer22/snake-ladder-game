from player.player import Player
from game.game import Game

while True:
    num_players = int(input("Enter number of players (min 2): "))
    if num_players >= 2:
        break
    print("At least 2 players are required.")

players = []

for i in range(num_players):
    name = input(f"Enter name of player {i+1}: ")
    players.append(Player(name))

game = Game(players)
game.start()
