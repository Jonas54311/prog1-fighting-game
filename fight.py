from random import randint
from colorama import init, Back

def print_map():
    for Y in battle_map:
        for X in Y:
            print(object_list[X]["symbol"], end="")
        print("")

object_list = [
    {
        "name": "Empty",
        "symbol": " "
    },
    {
        "name": "Wall",
        "symbol": Back.WHITE + " " + Back.BLACK
    },
    {
        "name": "Player",
        "symbol": "P",
        "base_hp": 10,
        "attacks": {"punch": {"power": 1,
                              "cost": 0},
                    "stab": {"power": 3,
                             "cost": 1}}
    },
    {
        "name": "Skeleton",
        "symbol": "s",
        "cost": 1,
        "base_hp": 10,
        "attacks": {"slap": 2}
    }
]

enemy_buget = 1

X_length = randint(3, 10)
Y_length = randint(3, 10)
battle_map = [[1 for i in range(X_length + 2)]] + [[1] + [0 for i in range(X_length)] + [1] for j in range(Y_length)] + [[1 for i in range(X_length + 2)]]

current_objects = [
    {
        "hp": object_list[2]["base_hp"],
        "position": [randint(1, Y_length), randint(1, X_length)]
    }
]
battle_map[current_objects[0]["position"][0]][current_objects[0]["position"][1]] = 2
while enemy_buget > 0:
    enemy = randint(3, len(object_list) - 1)
    if object_list[enemy]["cost"] <= enemy_buget:
        enemy_buget -= object_list[enemy]["cost"]
        for i in range(X_length * Y_length):
            position = [randint(1, Y_length), randint(1, X_length)]
            for thing in current_objects:
                if thing["position"] == position:
                    break
            else:
                break
        else:
            for Y in range(Y_length):
                for X in range(X_length):
                    if battle_map[Y + 1][X + 1] == 0:
                        position = [ Y + 1, X + 1]
        battle_map[position[0]][position[1]] = enemy
        current_objects.append(
            {
                "hp": object_list[enemy]["base_hp"],
                "position" : position
            }
        )

print(current_objects)
print_map()