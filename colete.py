from dataclasses import dataclass
import random
@dataclass
class character:
    name: str
    ability: str
    health: float = 100.0
    attack: float = 0.0
    defense: float = 0.0


    def __post_init__(self):
        self.attack = float(random.randint(15,20))
        self.defense = float(random.randint(10,15))


def power_strike(attacker):
    if attacker.ability == "Power_Strike" and random.randint(1,100) <= 25:
        print(f"***Character {attacker.name} activates Power Power_Strike***")
        return 1.5
    else:
        return 1

def damage_reduction(defender,incoming_damage):
    if defender.ability == "Damage_Reduction" and random.randint(1,100) <= 25:
        print(f"***Character {defender.name} activates Damage Reduction***")
        return incoming_damage * 0.5
    else:
        return incoming_damage

def second_wind(character):
    if character.ability == "Second_Wind" and character.health < 30:
        if random.randint(1,100) <=25:
            print(f"Character {character.name} activates Second Wind")
            character.health = character.health +5

def duel_game():
    abilities = ["Power_Strike","Damage_Reduction","Second_Wind"]
    character1 = character(name="guts", ability = random.choice(abilities))
    character2 = character(name="griffith", ability = random.choice(abilities))

    print(f"{character1.name} learned {character1.ability}")
    print(f"{character2.name} learned {character2.ability}\n")

    current_attacker = random.choice([character1,character2])
    current_defender = character1 if current_attacker == character2 else character2

    print(f"duel start: {character1.name} vs {character2.name}")
    print(f"{current_attacker.name} goes first")
    print(f"{character1.name} : attack:{character1.attack}, defense:{character1.defense}")
    print(f"{character2.name} : attack:{character2.attack}, defense:{character2.defense}\n")


    round_number = 1
    while character1.health > 0 and character2.health > 0:
        print(f"runda{round_number}: {current_attacker.name}'s turn\n")

        attack_multiplier = power_strike(current_attacker)
        current_attack = current_attacker.attack * attack_multiplier

        raw_damage: float = current_attack - current_defender.defense
        if raw_damage < 0:
            raw_damage = 0

        final_damage = damage_reduction(current_defender,raw_damage)
        current_defender.health = current_defender.health - final_damage
        print(f"{current_attacker.name} deals {final_damage} to {current_defender.name}")

        second_wind(current_attacker)

        if current_defender.health < 0:
            current_defender.health = 0
        print(f"{current_attacker.name} has {current_attacker.health} left and {current_defender.name} has {current_defender.health} left\n")

        if  current_defender.health < 0:
            break

        current_attacker , current_defender = current_defender , current_attacker
        round_number = round_number + 1

    winner = character1.name if character1.health > 0 else character2.name
    print(f"winner {winner}")

if __name__ == "__main__":
    duel_game()





