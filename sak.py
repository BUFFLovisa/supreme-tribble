import random

attacker = ["Slag", "Spark", "Eldklot"]
skador = [10, 15, 20] 

hp_spelare = 100
hp_monster = 100

print("--- FIGHT START ---")

while hp_spelare > 0 and hp_monster > 0:
    val = random.choice([0, 1, 2])
    
    skada = skador[val]
    hp_monster -= skada
    print(f"Du använder {attacker[val]}! Monstern tar {skada} skada.")

    if hp_monster > 0:
        monster_skada = random.choice([10, 15])
        hp_spelare -= monster_skada
        print(f"Monstret biter dig! Du tar {monster_skada} skada.")
    
    print(f"Din HP: {hp_spelare} | Monster HP: {hp_monster}\n")

if hp_spelare > 0:
    print("Du vann!")
else:
    print("Du dog...")