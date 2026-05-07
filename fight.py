from random import randint, choice
from colorama import init, Back
from os import system

init()
system("cls")

def print_map(m):
    for Y in battle_map:
        for X in Y:
            print(X, end="")
        print("")
    print(f"{m}\n")

player = {
    "symbol": "P",
    "hp": 10,
    "energy": 0,
    "attacks": {
        "punch": {"name": "punch",
                  "power": 1,
                  "cost": 0},
        "stab": {"name": "stab",
                 "power": 3,
                 "cost": 1}
    }
}

environment = {
    "empty": " ",
    "wall": Back.WHITE + " " + Back.BLACK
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
valid_directions = {}
message = ""

while True:
    X_length = randint(5, 20)
    Y_length = randint(3, 10)
    battle_map = [[environment["wall"] for i in range(X_length + 2)]] + [[environment["wall"]] + [environment["empty"] for i in range(X_length)] + [environment["wall"]] for j in range(Y_length)] + [[environment["wall"] for i in range(X_length + 2)]]
    player["position"] = {"Y": randint(1, Y_length),
                        "X": randint(1, X_length)}
    battle_map[player["position"]["Y"]][player["position"]["X"]] = player["symbol"]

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
                    battle_map[position["Y"]][position["X"]] = enemy["symbol"]
                    enemy["position"] = position
                    current_enemies.append(enemy)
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
            doing_action = True
            while doing_action:
                print_map(message)
                message = ""
                print("Where would you like to move?")
                if battle_map[player["position"]["Y"] - 1][player["position"]["X"]] == environment["empty"]:
                    print("-Up")
                    valid_directions["up"] = True
                else:
                    valid_directions["up"] = False
                if battle_map[player["position"]["Y"] + 1][player["position"]["X"]] == environment["empty"]:
                    print("-Down")
                    valid_directions["down"] = True
                else:
                    valid_directions["down"] = False
                if battle_map[player["position"]["Y"]][player["position"]["X"] - 1] == environment["empty"]:
                    print("-Left")
                    valid_directions["left"] = True
                else:
                    valid_directions["left"] = False
                if battle_map[player["position"]["Y"]][player["position"]["X"] + 1] == environment["empty"]:
                    print("-Right")
                    valid_directions["right"] = True
                else:
                    valid_directions["right"] = False
                print("\n-Back")
                action_choice = input("").lower()
                system("cls")
                try:
                    if valid_directions[action_choice]:
                        battle_map[player["position"]["Y"]][player["position"]["X"]] = environment["empty"]
                        if action_choice == "up":
                            player["position"]["Y"] -= 1
                        elif action_choice == "down":
                            player["position"]["Y"] += 1
                        elif action_choice == "left":
                            player["position"]["X"] -= 1
                        else:
                            player["position"]["X"] += 1
                        battle_map[player["position"]["Y"]][player["position"]["X"]] = player["symbol"]
                        break
                    else:
                        print("Not a valid direction")
                except KeyError:
                    if action_choice == "back":
                        doing_action = False
                    else:
                        message = "Not a valid direction"
            else:
                continue

        elif action_choice == "attack":
            doing_action = True
            while doing_action:
                print_map(message)
                message = ""
                print("Where would you like to attack?")
                if battle_map[player["position"]["Y"] - 1][player["position"]["X"]] not in environment.values():
                    print("-Up")
                    valid_directions["up"] = True
                else:
                    valid_directions["up"] = False
                if battle_map[player["position"]["Y"] + 1][player["position"]["X"]] not in environment.values():
                    print("-Down")
                    valid_directions["down"] = True
                else:
                    valid_directions["down"] = False
                if battle_map[player["position"]["Y"]][player["position"]["X"] - 1] not in environment.values():
                    print("-Left")
                    valid_directions["left"] = True
                else:
                    valid_directions["left"] = False
                if battle_map[player["position"]["Y"]][player["position"]["X"] + 1] not in environment.values():
                    print("-Right")
                    valid_directions["right"] = True
                else:
                    valid_directions["right"] = False
                print("\n-Back")
                action_choice = input("").lower()
                system("cls")
                try:
                    if valid_directions[action_choice]:
                        direction_choice = action_choice
                        break
                    else:
                        message = "Not a valid direction"
                except KeyError:
                    if action_choice == "back":
                        doing_action = False
                    else:
                        message = "Not a valid direction"
            else:
                continue
            
            doing_action = True
            while doing_action:
                print_map(message)
                message = ""
                print("What attack would you like to do?")
                for attack in player["attacks"]:
                    if player["attacks"][attack]["cost"] <= player["energy"]:
                        print(player["attacks"][attack]["name"])
                print("\n-Back")
                action_choice = input("").lower()
                system("cls")
                try:
                    if player["attacks"][action_choice]["cost"] <= player["energy"]:
                        if direction_choice == "up":
                            for enemy in range(len(current_enemies)):
                                if player["position"]["Y"] - 1 == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] == current_enemies[enemy]["position"]["X"]:
                                    current_enemies[enemy]["hp"] -= player["attacks"][action_choice]["power"]
                                    player["energy"] -= player["attacks"][action_choice]["cost"]
                                    if current_enemies[enemy]["hp"] <= 0:
                                        battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                                        del current_enemies[enemy]
                                    break
                        elif direction_choice == "down":
                            for enemy in range(len(current_enemies)):
                                if player["position"]["Y"] + 1 == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] == current_enemies[enemy]["position"]["X"]:
                                    current_enemies[enemy]["hp"] -= player["attacks"][action_choice]["power"]
                                    player["energy"] -= player["attacks"][action_choice]["cost"]
                                    if current_enemies[enemy]["hp"] <= 0:
                                        battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                                        del current_enemies[enemy]
                                    break
                        elif direction_choice == "left":
                            for enemy in range(len(current_enemies)):
                                if player["position"]["Y"] == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] - 1 == current_enemies[enemy]["position"]["X"]:
                                    current_enemies[enemy]["hp"] -= player["attacks"][action_choice]["power"]
                                    player["energy"] -= player["attacks"][action_choice]["cost"]
                                    if current_enemies[enemy]["hp"] <= 0:
                                        battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                                        del current_enemies[enemy]
                                    break
                        else:
                            for enemy in range(len(current_enemies)):
                                if player["position"]["Y"] == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] + 1 == current_enemies[enemy]["position"]["X"]:
                                    current_enemies[enemy]["hp"] -= player["attacks"][action_choice]["power"]
                                    player["energy"] -= player["attacks"][action_choice]["cost"]
                                    if current_enemies[enemy]["hp"] <= 0:
                                        battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                                        del current_enemies[enemy]
                                    break
                        break
                    else:
                        message = "Not enough energy"
                except KeyError:
                    if action_choice == "back":
                        doing_action = False
                    else:
                        message = "Not a valid attack"
            else:
                continue

        if len(current_enemies) >= 1:
            for enemy in current_enemies:
                if enemy["position"]["Y"] == player["position"]["Y"] - 1 and enemy["position"]["X"] == player["position"]["X"] or enemy["position"]["Y"] == player["position"]["Y"] + 1 and enemy["position"]["X"] == player["position"]["X"] or enemy["position"]["Y"] == player["position"]["Y"] and enemy["position"]["X"] == player["position"]["X"] - 1 or enemy["position"]["Y"] == player["position"]["Y"] and enemy["position"]["X"] == player["position"]["X"] + 1:
                    player["hp"] -= choice(enemy["attacks"])["power"]
                elif enemy["position"]["Y"] > player["position"]["Y"] and battle_map[enemy["position"]["Y"] - 1][enemy["position"]["X"]] == environment["empty"]:
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                    enemy["position"]["Y"] -= 1
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]
                elif enemy["position"]["Y"] < player["position"]["Y"] and battle_map[enemy["position"]["Y"] + 1][enemy["position"]["X"]] == environment["empty"]:
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                    enemy["position"]["Y"] += 1
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]
                elif enemy["position"]["X"] > player["position"]["X"] and battle_map[enemy["position"]["Y"]][enemy["position"]["X"] - 1] == environment["empty"]:
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                    enemy["position"]["X"] -= 1
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]
                elif enemy["position"]["X"] < player["position"]["Y"] and battle_map[enemy["position"]["Y"]][enemy["position"]["X"] + 1] == environment["empty"]:
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                    enemy["position"]["X"] += 1
                    battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]