import random

pokemons = [
    {
        "name": "Espurr",
        "type": ["Pyschic"],
        "hp": 62,
        "attacks": [
            {"name": "Tackle", "power": 40},
            {"name": "Disarming Voice", "power": 45}
        ],
        "defense": 54
    },
    {
        "name": "Honedge",
        "type": ["Steel", "Ghost"],
        "hp": 45,
        "attacks": [
            {"name": "Shadow Sneak", "power": 40},
            {"name": "Aerial Ace", "power": 60}
        ],
        "defense": 100
    }
    {
        "name": "Fletching",
        "type": ["Normal", "Flying"],
        "hp": 45,
        "attacks": [
            {"name": "peck", "power": 35}
            {"name": "Quick Attack", "power": 40}
        ]
        "defense": 43
    }
    {
        "name": "Hawlucha",
        "type": ["Fighting", "Flying"],
        "hp": 78
        "attacks": [
            {"name": "Wing Attack", "power": 60}
            {"name": "Brick Break", "power": 75}
        ]
        "defense": 75
    }
]

pokemon = random.choice(pokemons)
print(f"A wild {pokemon['name']} appeared!")
print(f"Type: {pokemon['type']}")
print(f"HP: {pokemon['hp']}")
print("Attacks:")
for attack in pokemon['attacks']:
    print(f"- {attack['name']} (Power: {attack['power']})")
print(f"Defense: {pokemon['defense']}")

attack_choice = random.choice(pokemon['attacks'])
print(f"The pokemon used {attack_choice['name']}!")