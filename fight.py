from random import randint, choice
from colorama import init, Back, Fore
from os import system
from copy import deepcopy

init()
system("cls")

def print_map(m):
    print(f"Lvl {level}")
    for Y in battle_map:
        for X in Y:
            print(X, end="")
        print("")
    print(f"HP: {player['hp']}")
    print(f"Energy: {player['energy']}\n")
    print(m)

def heal():
    player["hp"] += 5
    return True

def dash():
    system("cls")
    while True:
        global message
        print_map(message)
        message = ""
        print("Where would you like to dash?")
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
        direction_choice = input("").lower()
        system("cls")
        distance = 1
        try:
            while True:
                if valid_directions[direction_choice] and direction_choice == "up" and battle_map[player["position"]["Y"] - distance][player["position"]["X"]] != environment["empty"]:
                    distance -= 1
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = environment["empty"]
                    player["position"]["Y"] -= distance
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = player["symbol"]
                    return True
                elif valid_directions[direction_choice] and direction_choice == "down" and battle_map[player["position"]["Y"] + distance][player["position"]["X"]] != environment["empty"]:
                    distance -= 1
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = environment["empty"]
                    player["position"]["Y"] += distance
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = player["symbol"]
                    return True
                elif valid_directions[direction_choice] and direction_choice == "left" and battle_map[player["position"]["Y"]][player["position"]["X"] - distance] != environment["empty"]:
                    distance -= 1
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = environment["empty"]
                    player["position"]["X"] -= distance
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = player["symbol"]
                    return True
                elif valid_directions[direction_choice] and direction_choice == "right" and battle_map[player["position"]["Y"]][player["position"]["X"] + distance] != environment["empty"]:
                    distance -= 1
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = environment["empty"]
                    player["position"]["X"] += distance
                    battle_map[player["position"]["Y"]][player["position"]["X"]] = player["symbol"]
                    return True
                else:
                    distance += 1
        except KeyError:
            if direction_choice == "back":
                return False
            message = "Not a valid direction"

def spin_attack():
    for Y in range(-1, 1):
        for X in range(-1, 1):
            if battle_map[player["position"]["Y"] + Y][player["position"]["X"] + X] not in environment.values() and battle_map[player["position"]["Y"] + Y][player["position"]["X"] + X] != player["symbol"]:
                for enemy in range(len(current_enemies)):
                    if current_enemies[enemy]["position"]["Y"] == player["position"]["Y"] + Y and current_enemies[enemy]["position"]["X"] == player["position"]["X"] + X:
                        current_enemies[enemy]["hp"] -= randint(3, 7)
                        if current_enemies[enemy]["hp"] <= 0:
                            battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                            del current_enemies[enemy]
                        break
    return True

def lifesteal():
    while True:
        global direction_choice
        global message
        print_map(message)
        message = ""
        print("Where would you like to use lifesteal?")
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
        direction_choice = input().lower()
        system("cls")
        try:
            if valid_directions[direction_choice]:
                for enemy in range(len(current_enemies)):
                    if current_enemies[enemy]["position"]["Y"] == player["position"]["Y"] - 1 and current_enemies[enemy]["position"]["X"] == player["position"]["X"] and direction_choice == "up":
                        current_enemies[enemy]["hp"] -= 3
                        if current_enemies[enemy]["hp"] <= 0:
                            battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                            del current_enemies[enemy]
                        return True
                    elif current_enemies[enemy]["position"]["Y"] == player["position"]["Y"] + 1 and current_enemies[enemy]["position"]["X"] == player["position"]["X"] and direction_choice == "down":
                        current_enemies[enemy]["hp"] -= 3
                        if current_enemies[enemy]["hp"] <= 0:
                            battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                            del current_enemies[enemy]
                        return True
                    elif current_enemies[enemy]["position"]["Y"] == player["position"]["Y"] and current_enemies[enemy]["position"]["X"] == player["position"]["X"] - 1 and direction_choice == "left":
                        current_enemies[enemy]["hp"] -= 3
                        if current_enemies[enemy]["hp"] <= 0:
                            battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                            del current_enemies[enemy]
                        return True
                    elif current_enemies[enemy]["position"]["Y"] == player["position"]["Y"] and current_enemies[enemy]["position"]["X"] == player["position"]["X"] + 1 and direction_choice == "right":
                        current_enemies[enemy]["hp"] -= 3
                        if current_enemies[enemy]["hp"] <= 0:
                            battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                            del current_enemies[enemy]
                        return True
            else:
                message = "Not a valid direction"
        except KeyError:
            if direction_choice == "back":
                return False
            message = "Not a valid direction"

def make_spider_baby():
    global enemy
    global current_enemies
    if randint(0, 4) == 4:
        current_enemies.append(deepcopy(enemies[4]))
        for Y in range(-1, 1):
            for X in range(-1, 1):
                if battle_map[enemy["position"]["Y"] + Y][enemy["position"]["X"] + X] == environment["empty"]:
                    current_enemies[len(current_enemies) - 1]["position"] = {"Y": enemy["position"]["Y"] + Y, "X": enemy["position"]["X"] + X}
                    battle_map[current_enemies[len(current_enemies) - 1]["position"]["Y"]][current_enemies[len(current_enemies) - 1]["position"]["X"]] = current_enemies[len(current_enemies) - 1]["symbol"]
                    return True
        current_enemies.pop()
    return False

def unlock_attack():
    attack = randint(0, len(unlockable_attacks) - 1)
    player["attacks"][unlockable_attacks[attack]["key"]] = unlockable_attacks[attack]["value"]
    print(f"you unlocked {unlockable_attacks[attack]["key"]}")
    del unlockable_attacks[attack]
    if len(unlockable_attacks) == 0:
        del upgrades[upgrades.index(unlock_attack)]
    if lower_attack_cost not in upgrades:
        upgrades.append(lower_attack_cost)

def unlock_ability():
    ability = randint(0, len(unlockable_abilitys) - 1)
    player["abilitys"][unlockable_abilitys[ability]["key"]] = unlockable_abilitys[ability]["value"]
    print(f"you unlocked {unlockable_abilitys[ability]["key"]}")
    del unlockable_abilitys[ability]
    if len(unlockable_abilitys) == 0:
        del upgrades[upgrades.index(unlock_ability)]
    if lower_ability_cost not in upgrades:
        upgrades.append(lower_ability_cost)

def lower_ability_cost():
    for ability in player["abilitys"]:
        if player["abilitys"][ability]["cost"] > 0:
            break
    else:
        del upgrades[upgrades.index(lower_ability_cost)]
        upgrade_attack()
        return
    
    while True:
        ability = choice(list(player["abilitys"].keys()))
        if player["abilitys"][ability]["cost"] > 0:
            player["abilitys"][ability]["cost"] -= 1
            print(f"{ability} costs less")
            break

def upgrade_attack():
    attack = choice(list(player["attacks"].keys()))
    player["attacks"][attack]["power"] += 1
    print(f"{attack} now costs less")

def lower_attack_cost():
    for attack in player["attacks"]:
        if player["attacks"][attack]["cost"] > 0:
            break
    else:
        del upgrades[upgrades.index(lower_attack_cost)]
        upgrade_attack()
        return
    
    while True:
        attack = choice(list(player["attacks"].keys()))
        if player["attacks"][attack]["cost"] > 0:
            player["attacks"][attack]["cost"] -= 1
            print(f"{attack} now costs less")
            break

unlockable_attacks = [
    {"key": "knife",
     "value": {"power": 5,
               "cost": 2}},
    {"key": "table",
     "value": {"power": 8,
               "cost": 3}}
]

unlockable_abilitys = [
    {"key": "spin attack",
     "value": {"cost": 4,
               "function": spin_attack}},
    {"key": "lifesteal",
     "value": {"cost": 2,
               "function": lifesteal}}
]

upgrades = [
    unlock_attack,
    unlock_ability,
    lower_ability_cost,
    lower_attack_cost,
    upgrade_attack
]

player = {
    "symbol": "P",
    "hp": 10,
    "energy": 0,
    "attacks": {
        "punch": {"power": 1,
                  "cost": 0},
        "drop kick": {"power": 3,
                      "cost": 1}
    },
    "abilitys": {
        "heal": {"cost": 3,
                 "function": heal},
        "dash": {"cost": 2,
                 "function": dash}
    }
}

environment = {
    "empty": " ",
    "wall": Back.WHITE + " " + Back.BLACK
}

enemies = [
    {
        "symbol": "s",
        "name": "Skeleton",
        "cost": 1,
        "hp": 5,
        "attacks": [
            {"name": "Punch",
             "power": 1},
            {"name": "Kick",
             "power": 2}
        ],
        "flavor-text": ["A real BONEhead",
                        "This charecter isn't that FLESHed out",
                        "Nothing gets under his skin",
                        "Bad at ORGANisation"]
    },
    {
        "symbol": "Z",
        "name": "Zombie",
        "cost": 2,
        "hp": 10,
        "attacks": [
            {"name": "Punch",
             "power": 1},
            {"name": "Kick",
             "power": 2},
            {"name": "Bite",
             "power": 4}
        ],
        "flavor-text": ["Dont worry, he doesn't bite",
                        "Afraid of flowers",
                        "Suprisingly, his favorite food is garlic bread"]
    },
    {
        "symbol": Fore.BLACK + " " + Fore.WHITE,
        "name": "Ghost",
        "cost": 3,
        "hp": 1,
        "attacks": [
            {"name": "Haunt",
             "power": 5},
            {"name": "Cause accident",
             "power": 7}
        ],
        "flavor-text": ["What ghost? I dont see a ghost",
                        "Only drinks beetle juice",
                        "\"My name's not fucking casper, that's racist\""]
    },
    {
        "symbol": "S",
        "name": "Giant spider",
        "cost": 4,
        "hp": 20,
        "attacks": [
            {"name": "Bite",
             "power": 3},
        ],
        "abilitys": [
            {"name": "Make spider baby",
             "function": make_spider_baby}
        ],
        "flavor-text": ["Proud mother",
                        "Somehow in a constant state of pregnancy",
                        "Weak to sandals"]
    },
    {
        "symbol": ".",
        "name": "Spider baby",
        "cost": 0,
        "hp": 1,
        "attacks": [
            {"name": "Bite",
             "power": 1},
        ],
        "flavor-text": ["The most dangerus enemy in the game",
                        "While it may seem stupid, it wasn't born yesterday"]
    }
]

weakest_enemy = 1
enemy_buget = 1
valid_directions = {}
message = ""
level = 1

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
        current_enemies.append(deepcopy(choice(enemies)))
        if current_enemies[len(current_enemies) - 1]["cost"] > enemy_buget or current_enemies[len(current_enemies) - 1]["cost"] < weakest_enemy:
            current_enemies.pop()
            continue
        enemy_buget -= current_enemies[len(current_enemies) - 1]["cost"]
        while True:
            current_enemies[len(current_enemies) - 1]["position"] = {"Y": randint(1, Y_length), "X": randint(1, X_length)}
            if battle_map[current_enemies[len(current_enemies) - 1]["position"]["Y"]][current_enemies[len(current_enemies) - 1]["position"]["X"]] == environment["empty"]:
                battle_map[current_enemies[len(current_enemies) - 1]["position"]["Y"]][current_enemies[len(current_enemies) - 1]["position"]["X"]] = current_enemies[len(current_enemies) - 1]["symbol"]
                break

    while True:
        print_map(message)
        message = ""
        print("What would you like to do?")
        print("-Move")
        print("-Attack")
        print("-Ability")
        print("-Rest")
        print("-Info")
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
            
            while doing_action:
                print_map(message)
                message = ""
                print("What attack would you like to do?")
                for attack in player["attacks"]:
                    if player["attacks"][attack]["cost"] <= player["energy"]:
                        print(attack)
                print("\n-Back")
                action_choice = input("").lower()
                system("cls")
                try:
                    if player["attacks"][action_choice]["cost"] <= player["energy"]:
                        for enemy in range(len(current_enemies)):
                            if player["position"]["Y"] - 1 == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] == current_enemies[enemy]["position"]["X"] and direction_choice == "up":
                                current_enemies[enemy]["hp"] -= player["attacks"][action_choice]["power"]
                                player["energy"] -= player["attacks"][action_choice]["cost"]
                                if current_enemies[enemy]["hp"] <= 0:
                                    battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                                    del current_enemies[enemy]
                                break
                            elif player["position"]["Y"] + 1 == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] == current_enemies[enemy]["position"]["X"] and direction_choice == "down":
                                current_enemies[enemy]["hp"] -= player["attacks"][action_choice]["power"]
                                player["energy"] -= player["attacks"][action_choice]["cost"]
                                if current_enemies[enemy]["hp"] <= 0:
                                    battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                                    del current_enemies[enemy]
                                break
                            elif player["position"]["Y"] == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] - 1 == current_enemies[enemy]["position"]["X"] and direction_choice == "left":
                                current_enemies[enemy]["hp"] -= player["attacks"][action_choice]["power"]
                                player["energy"] -= player["attacks"][action_choice]["cost"]
                                if current_enemies[enemy]["hp"] <= 0:
                                    battle_map[current_enemies[enemy]["position"]["Y"]][current_enemies[enemy]["position"]["X"]] = environment["empty"]
                                    del current_enemies[enemy]
                                break
                            if player["position"]["Y"] == current_enemies[enemy]["position"]["Y"] and player["position"]["X"] + 1 == current_enemies[enemy]["position"]["X"] and direction_choice == "right":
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
        
        elif action_choice == "ability":
            doing_action = True
            while doing_action:
                print_map(message)
                message = ""
                print("What ability would you like to use?")
                for ability in player["abilitys"]:
                    if player["abilitys"][ability]["cost"] <= player["energy"]:
                        print(ability)
                print("\n-Back")
                action_choice = input("").lower()
                system("cls")
                try:
                    if player["abilitys"][action_choice]["cost"] <= player["energy"]:
                        if player["abilitys"][action_choice]["function"]():
                            player["energy"] -= player["abilitys"][action_choice]["cost"]
                            break
                except KeyError:
                    if action_choice == "back":
                        doing_action = False
                    else: 
                        message = "Not a valid action"
            else:
                continue

        elif action_choice == "rest":
            player["energy"] += 1

        elif action_choice == "info":
            for enemy in current_enemies:
                print(enemy["name"])
                print(f"Symbol: {enemy["symbol"]}")
                print(f"HP: {enemy["hp"]}")
                print("Attacks:")
                for attack in enemy["attacks"]:
                    print(f"-{attack["name"]}: {attack["power"]} power")
                if "abilitys" in enemy.keys():
                    print("Abilitys:")
                    for ability in enemy["abilitys"]:
                        print(f"-{ability}")
                print(choice(enemy["flavor-text"]))
                print("")
            input("Press [ENTER] to continue")
            system("cls")
            continue

        else:
            message = "Not a valid action"
            continue

        if len(current_enemies) >= 1:
            for enemy in current_enemies:
                if battle_map[enemy["position"]["Y"] - 1][enemy["position"]["X"]] == player["symbol"] or battle_map[enemy["position"]["Y"] + 1][enemy["position"]["X"]] == player["symbol"] or battle_map[enemy["position"]["Y"]][enemy["position"]["X"] - 1] == player["symbol"] or battle_map[enemy["position"]["Y"]][enemy["position"]["X"] + 1] == player["symbol"]:
                    player["hp"] -= choice(enemy["attacks"])["power"]
                    if player["hp"] <= 0:
                        player["hp"] = 0
                        battle_map[player["position"]["Y"]][player["position"]["X"]] = environment["empty"]
                        break
                else:
                    try:
                        if choice(enemy["abilitys"])["function"]():
                            continue
                    except KeyError:
                        pass
                    if enemy["position"]["Y"] < player["position"]["Y"] and battle_map[enemy["position"]["Y"] + 1][enemy["position"]["X"]] == environment["empty"]:
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                        enemy["position"]["Y"] += 1
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]
                    elif enemy["position"]["Y"] > player["position"]["Y"] and battle_map[enemy["position"]["Y"] - 1][enemy["position"]["X"]] == environment["empty"]:
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                        enemy["position"]["Y"] -= 1
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]
                    elif enemy["position"]["X"] < player["position"]["X"] and battle_map[enemy["position"]["Y"]][enemy["position"]["X"] + 1] == environment["empty"]:
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                        enemy["position"]["X"] += 1
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]
                    elif enemy["position"]["X"] > player["position"]["X"] and battle_map[enemy["position"]["Y"]][enemy["position"]["X"] - 1] == environment["empty"]:
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = environment["empty"]
                        enemy["position"]["X"] -= 1
                        battle_map[enemy["position"]["Y"]][enemy["position"]["X"]] = enemy["symbol"]
            else:
                continue
            message = "You died"
            break
        else:
            message = "You won!"
            break
    print_map(message)
    message = ""
    if player["hp"] == 0:
        break
    choice(upgrades)()
    input("Press [ENTER] to continue")
    level += 1
    enemy_buget = round(level * 1.5)
    player["energy"] = 0
    player["hp"] += 2 * level
    system("cls")