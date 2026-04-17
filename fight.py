from random import randint

grid_states =[
    {
        #Empty
        "symbol": "  "
    },
    {
        #wall
        "symbol": "[]"
    }
]

battle_map = [[0 for j in range(randint(3, 10))] for i in range(randint(3, 10))]
