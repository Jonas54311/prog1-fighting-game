from random import randint
from random import choice
from colorama import init, Back
from os import system

init()
system("cls")

def print_map(m):
    for Y in battle_map:
        for X in Y:
            print(X["symbol"], end="")
        print("")
    print(f"{m}\n")

player = {
    "symbol": "P",
    "hp": 10,
    "attacks": {
        "punch": {"power": 1,
                  "cost": 0},
        "stab": {"power": 3,
                 "cost": 1}
    }
}

environment = {
    "empty": {"symbol": " "},
    "wall": {"symbol": Back.WHITE + " " + Back.BLACK}
}

enemies = [
    {
        "symbol": "s",
        "name": "Lesser skeleton",
        "cost": 1,
        "hp": 5,
        "attacks": [
            {"name": "Punch",
             "power": 1},
            {"name": "Kick",
             "power": 2}
        ]
    },
    {
        "symbol": "S",
        "name": "Greater skeleton",
        "cost": 2,
        "hp": 10,
        "attacks": [
            {"name": "Punch",
             "power": 1},
            {"name": "Kick",
             "power": 2},
            {"name": "Bone baton",
             "power": 4}
        ]
    }
]

weakest_enemy = 1
enemy_buget = 1
valid_movements = {}
message = ""

while True:
    X_length = randint(5, 20)
    Y_length = randint(3, 10)
    battle_map = [[environment["wall"] for i in range(X_length + 2)]] + [[environment["wall"]] + [environment["empty"] for i in range(X_length)] + [environment["wall"]] for j in range(Y_length)] + [[environment["wall"] for i in range(X_length + 2)]]
    player["position"] = {"Y": randint(1, Y_length),
                        "X": randint(1, X_length)}
    battle_map[player["position"]["Y"]][player["position"]["X"]] = player

    current_enemies = []
    while enemy_buget / weakest_enemy >= X_length * Y_length / 2:
        weakest_enemy += 1
    while enemy_buget >= weakest_enemy:
        enemy = choice(enemies)
        if enemy["cost"] <= enemy_buget and enemy["cost"] >= weakest_enemy:
            enemy_buget -= enemy["cost"]
            while True:
                position = {"Y": randint(1, Y_length),
                            "X": randint(1, X_length)}
                if battle_map[position["Y"]][position["X"]] == environment["empty"]:
                    battle_map[position["Y"]][position["X"]] = enemy
                    current_enemies.append(position)
                    break

    while True:
        print_map(message)
        message = ""
        print("What would you like to do?")
        print("-Move")
        print("-Attack")
        action_choice = input("").lower()
        system("cls")
        if action_choice == "move":
            moving = True
            while moving:
                print_map(message)
                message = ""
                print("Where would you like to move? (\"Back\" to go back)")
                if battle_map[player["position"]["Y"] - 1][player["position"]["X"]] == environment["empty"]:
                    print("-Up")
                    valid_movements["up"] = True
                else:
                    valid_movements["up"] = False
                if battle_map[player["position"]["Y"] + 1][player["position"]["X"]] == environment["empty"]:
                    print("-Down")
                    valid_movements["down"] = True
                else:
                    valid_movements["down"] = False
                if battle_map[player["position"]["Y"]][player["position"]["X"] - 1] == environment["empty"]:
                    print("-Left")
                    valid_movements["left"] = True
                else:
                    valid_movements["left"] = False
                if battle_map[player["position"]["Y"]][player["position"]["X"] + 1] == environment["empty"]:
                    print("-Right")
                    valid_movements["right"] = True
                else:
                    valid_movements["right"] = False
                action_choice = input("").lower()
                system("cls")
                try:
                    if valid_movements[action_choice]:
                        player = battle_map[player["position"]["Y"]][player["position"]["X"]]
                        battle_map[player["position"]["Y"]][player["position"]["X"]] = environment["empty"]
                        if action_choice == "up":
                            player["position"]["Y"] -= 1
                        elif action_choice == "down":
                            player["position"]["Y"] += 1
                        elif action_choice == "left":
                            player["position"]["X"] -= 1
                        else:
                            player["position"]["X"] += 1
                        battle_map[player["position"]["Y"]][player["position"]["X"]] = player
                        break
                except KeyError:
                    if action_choice == "back":
                        moving = False
                    message = "Not a valid direction"
            else:
                continue

        for enemy in current_enemies:
            if 