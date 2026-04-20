from random import randint
from random import choice
from colorama import init, Back

init()

def print_map():
    for Y in battle_map:
        for X in Y:
            print(X["symbol"], end="")
        print("")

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
message = ""

print_map()
print(f"{message}\n")
print("What would you like to do?")
print("-Move")
print("-Attack")
