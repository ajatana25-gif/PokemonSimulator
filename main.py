import random
import copy
import time

#Typing matchups
SUPER_EFFECTIVE = [
    ("Fire", "Grass"), ("Fire", "Ice"), ("Fire", "Bug"), ("Fire", "Steel"),
    ("Water", "Fire"), ("Water", "Ground"), ("Water", "Rock"),
    ("Electric", "Water"), ("Electric", "Flying"),
    ("Grass", "Water"), ("Grass", "Ground"), ("Grass", "Rock"),
    ("Ice", "Grass"), ("Ice", "Ground"), ("Ice", "Flying"), ("Ice", "Dragon"),
    ("Fighting", "Normal"), ("Fighting", "Ice"), ("Fighting", "Rock"), ("Fighting", "Dark"), ("Fighting", "Steel"),
    ("Poison", "Grass"), ("Poison", "Fairy"),
    ("Ground", "Fire"), ("Ground", "Electric"), ("Ground", "Poison"), ("Ground", "Rock"), ("Ground", "Steel"),
    ("Flying", "Grass"), ("Flying", "Fighting"), ("Flying", "Bug"),
    ("Psychic", "Fighting"), ("Psychic", "Poison"),
    ("Bug", "Grass"), ("Bug", "Psychic"), ("Bug", "Dark"),
    ("Rock", "Fire"), ("Rock", "Ice"), ("Rock", "Flying"), ("Rock", "Bug"),
    ("Ghost", "Psychic"), ("Ghost", "Ghost"),
    ("Dragon", "Dragon"),
    ("Dark", "Psychic"), ("Dark", "Ghost"),
    ("Steel", "Ice"), ("Steel", "Rock"), ("Steel", "Fairy"),
    ("Fairy", "Fighting"), ("Fairy", "Dragon"), ("Fairy", "Dark"),
]

NOT_VERY_EFFECTIVE = [
    ("Normal", "Rock"), ("Normal", "Steel"),
    ("Fire", "Fire"), ("Fire", "Water"), ("Fire", "Rock"), ("Fire", "Dragon"),
    ("Water", "Water"), ("Water", "Grass"), ("Water", "Dragon"),
    ("Electric", "Electric"), ("Electric", "Grass"), ("Electric", "Dragon"),
    ("Grass", "Fire"), ("Grass", "Grass"), ("Grass", "Poison"), ("Grass", "Flying"), ("Grass", "Bug"), ("Grass", "Dragon"), ("Grass", "Steel"),
    ("Ice", "Fire"), ("Ice", "Water"), ("Ice", "Ice"), ("Ice", "Steel"),
    ("Fighting", "Poison"), ("Fighting", "Flying"), ("Fighting", "Psychic"), ("Fighting", "Bug"), ("Fighting", "Fairy"),
    ("Poison", "Poison"), ("Poison", "Ground"), ("Poison", "Rock"), ("Poison", "Ghost"),
    ("Ground", "Grass"), ("Ground", "Bug"),
    ("Flying", "Electric"), ("Flying", "Rock"), ("Flying", "Steel"),
    ("Psychic", "Psychic"), ("Psychic", "Steel"),
    ("Bug", "Fire"), ("Bug", "Fighting"), ("Bug", "Poison"), ("Bug", "Flying"), ("Bug", "Ghost"), ("Bug", "Steel"), ("Bug", "Fairy"),
    ("Rock", "Fighting"), ("Rock", "Ground"), ("Rock", "Steel"),
    ("Ghost", "Dark"),
    ("Dragon", "Steel"),
    ("Dark", "Fighting"), ("Dark", "Dark"), ("Dark", "Fairy"),
    ("Steel", "Fire"), ("Steel", "Water"), ("Steel", "Electric"), ("Steel", "Steel"),
    ("Fairy", "Fire"), ("Fairy", "Poison"), ("Fairy", "Steel"),
]


#Pokemon blueprint
class Pokemon:
    def __init__(self, name, hp, max_hp, type, moves):
        self.name = name
        self.hp = hp
        self.max_hp = max_hp
        self.type = type
        self.moves = moves
        self.last_move = None
        self.energy = 50

    def get_type(self):
        return self.type

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp = self.hp-amount if self.hp - amount > 0 else 0
        if self.hp > 0:
            print(f"{self.name} takes {amount} damage! {self.hp}/{self.max_hp} hp left.")
        else:
            print(f"{self.name} fainted!")

    def get_moves(self):
        return list(self.moves.keys())

    def use_attack(self, attack, target):
        if not self.is_alive():
            print(f"{self.name} fainted! He can't attack!")

        elif attack not in self.moves:
            print(f"{self.name} doesn't know that attack! You lose your turn!")

        else:
            damage = self.moves[attack]
            typing_tuple = (self.type, target.get_type())
            if typing_tuple in SUPER_EFFECTIVE:
                damage_multiplier = 2.0
                effective_status = "It's super effective!"
            elif typing_tuple in NOT_VERY_EFFECTIVE:
                damage_multiplier = 0.5
                effective_status = "It's not very effective!"
            else:
                damage_multiplier = 1.0
                effective_status = ""

            final_damage = int(damage * damage_multiplier)
            print(f"{self.name} uses {attack}!")
            if effective_status:
                print(effective_status)
            target.take_damage(final_damage)

def create_pokemon(name, hp, max_hp, type, moves):
    class NewPokemon(Pokemon):
        def __init__(self):
            super().__init__(name, hp, max_hp, type, moves)

    NewPokemon.__name__ = name
    return NewPokemon

# Kanto and Orange Islands
Pikachu = create_pokemon("Pikachu", 35, 35, "Electric", {"Quick Attack": 10, "Thunder Shock": 15, "Thunderbolt": 25, "Iron Tail": 22})
Butterfree = create_pokemon("Butterfree", 60, 60, "Bug", {"Tackle": 10, "Gust": 15, "Psybeam": 20, "Bug Buzz": 25})
Pidgeot = create_pokemon("Pidgeot", 83, 83, "Normal", {"Quick Attack": 12, "Wing Attack": 18, "Aerial Ace": 22, "Hurricane": 30})
Bulbasaur = create_pokemon("Bulbasaur", 45, 45, "Grass", {"Tackle": 10, "Vine Whip": 15, "Razor Leaf": 20, "Solar Beam": 32})
Charizard = create_pokemon("Charizard", 78, 78, "Fire", {"Slash": 18, "Flamethrower": 25, "Fire Spin": 20, "Seismic Toss": 30})
Squirtle = create_pokemon("Squirtle", 44, 44, "Water", {"Tackle": 10, "Bubble": 14, "Water Gun": 18, "Hydro Pump": 28})
Kingler = create_pokemon("Kingler", 55, 55, "Water", {"Vice Grip": 15, "Bubble Beam": 20, "Crabhammer": 28, "Hyper Beam": 35})
Primeape = create_pokemon("Primeape", 65, 65, "Fighting", {"Scratch": 12, "Karate Chop": 18, "Thrash": 26, "Seismic Toss": 28})
Muk = create_pokemon("Muk", 105, 105, "Poison", {"Pound": 12, "Sludge": 18, "Body Slam": 22, "Sludge Bomb": 26})
Tauros = create_pokemon("Tauros", 75, 75, "Normal", {"Tackle": 12, "Horn Attack": 18, "Take Down": 24, "Fissure": 35})
Lapras = create_pokemon("Lapras", 130, 130, "Water", {"Water Gun": 15, "Body Slam": 20, "Ice Beam": 26, "Hydro Pump": 30})
Snorlax = create_pokemon("Snorlax", 160, 160, "Normal", {"Headbutt": 18, "Body Slam": 24, "Ice Punch": 22, "Hyper Beam": 35})

# Johto
Heracross = create_pokemon("Heracross", 80, 80, "Bug", {"Tackle": 12, "Horn Attack": 18, "Brick Break": 22, "Megahorn": 32})
Bayleef = create_pokemon("Bayleef", 60, 60, "Grass", {"Tackle": 12, "Vine Whip": 16, "Razor Leaf": 22, "Body Slam": 24})
Quilava = create_pokemon("Quilava", 58, 58, "Fire", {"Quick Attack": 12, "Flame Wheel": 18, "Flamethrower": 25, "Eruption": 32})
Totodile = create_pokemon("Totodile", 50, 50, "Water", {"Scratch": 10, "Bite": 16, "Water Gun": 18, "Hydro Pump": 28})
Noctowl = create_pokemon("Noctowl", 100, 100, "Normal", {"Peck": 12, "Confusion": 18, "Air Slash": 22, "Sky Attack": 30})
Donphan = create_pokemon("Donphan", 90, 90, "Ground", {"Tackle": 12, "Rollout": 20, "Take Down": 24, "Earthquake": 30})

# Hoenn
Swellow = create_pokemon("Swellow", 60, 60, "Normal", {"Quick Attack": 12, "Wing Attack": 18, "Aerial Ace": 22, "Brave Bird": 32})
Sceptile = create_pokemon("Sceptile", 70, 70, "Grass", {"Quick Attack": 12, "Bullet Seed": 18, "Leaf Blade": 26, "Leaf Storm": 34})
Corphish = create_pokemon("Corphish", 43, 43, "Water", {"Vice Grip": 14, "Bubble Beam": 18, "Crabhammer": 26})
Torkoal = create_pokemon("Torkoal", 70, 70, "Fire", {"Ember": 14, "Body Slam": 20, "Flamethrower": 25, "Overheat": 34})
Glalie = create_pokemon("Glalie", 80, 80, "Ice", {"Headbutt": 16, "Icy Wind": 18, "Ice Beam": 26, "Sheer Cold": 35})

# Sinnoh
Staraptor = create_pokemon("Staraptor", 85, 85, "Normal", {"Quick Attack": 12, "Wing Attack": 18, "Aerial Ace": 22, "Close Combat": 30})
Torterra = create_pokemon("Torterra", 95, 95, "Grass", {"Bite": 16, "Razor Leaf": 20, "Energy Ball": 25, "Leaf Storm": 32})
Infernape = create_pokemon("Infernape", 76, 76, "Fire", {"Mach Punch": 15, "Flame Wheel": 20, "Flamethrower": 26, "Flare Blitz": 34})
Buizel = create_pokemon("Buizel", 55, 55, "Water", {"Quick Attack": 12, "Aqua Jet": 16, "Water Pulse": 20, "Ice Punch": 22})
Gliscor = create_pokemon("Gliscor", 75, 75, "Ground", {"Sand Attack": 10, "X-Scissor": 22, "Fire Fang": 20, "Giga Impact": 34})
Gible = create_pokemon("Gible", 58, 58, "Dragon", {"Tackle": 12, "Dragon Pulse": 22, "Dig": 22, "Draco Meteor": 34})

# Unova
Unfezant = create_pokemon("Unfezant", 80, 80, "Normal", {"Quick Attack": 12, "Gust": 15, "Air Cutter": 20, "Aerial Ace": 24})
Oshawott = create_pokemon("Oshawott", 55, 55, "Water", {"Tackle": 10, "Water Gun": 16, "Razor Shell": 22, "Aqua Jet": 18})
Pignite = create_pokemon("Pignite", 90, 90, "Fire", {"Tackle": 12, "Flame Charge": 18, "Flamethrower": 25, "Fire Pledge": 28})
Snivy = create_pokemon("Snivy", 45, 45, "Grass", {"Vine Whip": 15, "Leaf Blade": 24, "Leaf Storm": 32})
Scraggy = create_pokemon("Scraggy", 50, 50, "Dark", {"Headbutt": 16, "Low Kick": 18, "High Jump Kick": 28, "Focus Blast": 30})
Leavanny = create_pokemon("Leavanny", 75, 75, "Bug", {"Razor Leaf": 18, "X-Scissor": 24, "Energy Ball": 25})
Palpitoad = create_pokemon("Palpitoad", 75, 75, "Water", {"Mud Shot": 18, "Hydro Pump": 28, "Supersonic": 10})
Boldore = create_pokemon("Boldore", 70, 70, "Rock", {"Rock Blast": 20, "Flash Cannon": 24, "Rock Smash": 16})
Krookodile = create_pokemon("Krookodile", 95, 95, "Ground", {"Bite": 18, "Dig": 22, "Crunch": 25, "Stone Edge": 28})

# Kalos
Greninja = create_pokemon("Greninja", 72, 72, "Water", {"Cut": 15, "Double Team": 10, "Aerial Ace": 22, "Water Shuriken": 28})
Talonflame = create_pokemon("Talonflame", 78, 78, "Fire", {"Peck": 12, "Flame Charge": 18, "Steel Wing": 22, "Brave Bird": 32})
Hawlucha = create_pokemon("Hawlucha", 78, 78, "Fighting", {"Karate Chop": 16, "X-Scissor": 22, "High Jump Kick": 28, "Flying Press": 30})
Goodra = create_pokemon("Goodra", 90, 90, "Dragon", {"Bide": 15, "Dragon Breath": 20, "Ice Beam": 26, "Dragon Pulse": 28})
Noivern = create_pokemon("Noivern", 85, 85, "Flying", {"Supersonic": 10, "Acrobatics": 22, "Dragon Claw": 25, "Boomburst": 34})

# Alola
Rowlet = create_pokemon("Rowlet", 68, 68, "Grass", {"Tackle": 10, "Peck": 14, "Razor Leaf": 20, "Brave Bird": 30})
Lycanroc = create_pokemon("Lycanroc", 75, 75, "Rock", {"Bite": 18, "Accelerock": 18, "Stone Edge": 28, "Counter": 24})
Incineroar = create_pokemon("Incineroar", 95, 95, "Fire", {"Flame Charge": 18, "Fire Fang": 20, "Revenge": 24, "Blast Burn": 35})
Solgaleo = create_pokemon("Solgaleo", 137, 137, "Psychic", {"Metal Claw": 18, "Zen Headbutt": 25, "Flamethrower": 26, "Sunsteel Strike": 35})
Naganadel = create_pokemon("Naganadel", 73, 73, "Poison", {"X-Scissor": 22, "Sludge Bomb": 26, "Dragon Pulse": 28, "Thunderbolt": 26})
Melmetal = create_pokemon("Melmetal", 135, 135, "Steel", {"Headbutt": 18, "Flash Cannon": 25, "Brutal Swing": 22, "Double Iron Bash": 34})

# Galar/Masters 8
Dragonite = create_pokemon("Dragonite", 91, 91, "Dragon", {"Dragon Dance": 12, "Dragon Claw": 25, "Hurricane": 30, "Draco Meteor": 34})
Gengar = create_pokemon("Gengar", 60, 60, "Ghost", {"Night Shade": 18, "Ice Punch": 22, "Sludge Bomb": 26, "Shadow Ball": 28})
Lucario = create_pokemon("Lucario", 70, 70, "Fighting", {"Double Team": 10, "Bullet Punch": 16, "Reversal": 24, "Aura Sphere": 30})
Sirfetchd = create_pokemon("Sirfetch'd", 62, 62, "Fighting", {"Fury Cutter": 16, "Brutal Swing": 22, "Detect": 10, "Meteor Assault": 35})
Dracovish = create_pokemon("Dracovish", 90, 90, "Water", {"Water Gun": 16, "Ice Fang": 20, "Dragon Rush": 28, "Fishious Rend": 34})

# Kanto and Orange Islands
pikachu = Pikachu()
butterfree = Butterfree()
pidgeot = Pidgeot()
bulbasaur = Bulbasaur()
charizard = Charizard()
squirtle = Squirtle()
kingler = Kingler()
primeape = Primeape()
muk = Muk()
tauros = Tauros()
lapras = Lapras()
snorlax = Snorlax()

# Johto
heracross = Heracross()
bayleef = Bayleef()
quilava = Quilava()
totodile = Totodile()
noctowl = Noctowl()
donphan = Donphan()

# Hoenn
swellow = Swellow()
sceptile = Sceptile()
corphish = Corphish()
torkoal = Torkoal()
glalie = Glalie()

# Sinnoh
staraptor = Staraptor()
torterra = Torterra()
infernape = Infernape()
buizel = Buizel()
gliscor = Gliscor()
gible = Gible()

# Unova
unfezant = Unfezant()
oshawott = Oshawott()
pignite = Pignite()
snivy = Snivy()
scraggy = Scraggy()
leavanny = Leavanny()
palpitoad = Palpitoad()
boldore = Boldore()
krookodile = Krookodile()

# Kalos
greninja = Greninja()
talonflame = Talonflame()
hawlucha = Hawlucha()
goodra = Goodra()
noivern = Noivern()

# Alola
rowlet = Rowlet()
lycanroc = Lycanroc()
incineroar = Incineroar()
solgaleo = Solgaleo()
naganadel = Naganadel()
melmetal = Melmetal()

# Galar/Masters 8
dragonite = Dragonite()
gengar = Gengar()
lucario = Lucario()
sirfetchd = Sirfetchd()
dracovish = Dracovish()

all_pokemon = [
    pikachu, butterfree, pidgeot, bulbasaur, charizard, squirtle,
    kingler, primeape, muk, tauros, lapras, snorlax,
    heracross, bayleef, quilava, totodile, noctowl, donphan,
    swellow, sceptile, corphish, torkoal, glalie,
    staraptor, torterra, infernape, buizel, gliscor, gible,
    unfezant, oshawott, pignite, snivy, scraggy, leavanny,
    palpitoad, boldore, krookodile,
    greninja, talonflame, hawlucha, goodra, noivern,
    rowlet, lycanroc, incineroar, solgaleo, naganadel, melmetal,
    dragonite, gengar, lucario, sirfetchd, dracovish
]


class Trainer:
    def __init__(self, name, team):
        self.name = name
        self.team = team
        self.active = team[0]

    def has_alive_pokemon(self):
        return any(pokemon.is_alive() for pokemon in self.team)

    def switch_pokemon(self):
        alive = [pokemon for pokemon in self.team if pokemon.is_alive() and pokemon != self.active]

        if len(alive) == 0:
            print("No available pokemon to switch to.")

        else:
            print("Your alive pokemon are:")
            for i, pokemon in enumerate(alive):
                print(f"{i + 1}. {pokemon.name}: {pokemon.hp}/{pokemon.max_hp} HP left.")

            while True:
                switch_choice = input("Enter the number of the pokemon you want to switch to: ")
                if switch_choice.isdigit() and 1 <= int(switch_choice) <= len(alive):
                    self.active = alive[int(switch_choice) - 1]
                    print(f"{self.active.name}, I choose you!")
                    break
                else:
                    print("Please enter a valid choice. Try again.")

    def choose_attack(self, target):
        attacks = self.active.get_moves()
        print("Your moves:")
        for i, move in enumerate(attacks, start=1):
            print(f"{i}. {move}: {self.active.moves[move]} damage.")
        while True:
            attack_choice = input("Enter the number of the attack you wish to perform.")
            if attack_choice.isdigit() and 1 <= int(attack_choice) <= len(attacks):
                chosen_attack = attacks[int(attack_choice) - 1]
                if chosen_attack == self.active.last_move:
                    print(f"{self.active.name} just used {chosen_attack}! Pick a different move.")
                    continue
                cost = self.active.moves[chosen_attack]
                if cost > self.active.energy:
                    print(f"{self.active.name} does not have enough energy! Try a different attack.")
                    continue
                if self.active.energy < self.active.moves[self.active.get_moves()[0]]:
                    print(f"{self.active.name} cannot attack. You must switch your Pokemon. {self.active.name} will get his energy back once you switch.")
                    self.active.energy = 60
                    self.switch_pokemon()

                self.active.last_move = chosen_attack
                self.active.use_attack(chosen_attack, target)
                self.active.energy -= cost
                self.active.energy += 10
                print("")
                print(f"{self.active.name} has {self.active.energy}/50 energy left.")
                break
            else:
                print("Not a valid attack. Try again.")

class Battle:
    def __init__(self, player, rival):
        self.player = player
        self.rival = rival

    def battle(self):
        print("Your pokemon are:")
        for pokemon in self.player.team:
            print(pokemon.name)
        print("***************************")
        time.sleep(2)
        print("Rival's pokemon are:")
        for pokemon in self.rival.team:
            print(pokemon.name)
        time.sleep(2)
        print(f"Your first pokemon is {self.player.active.name}")
        print(f"Your rival's first pokemon is {self.rival.active.name}")

        while self.player.has_alive_pokemon() and self.rival.has_alive_pokemon():
            if self.player.active.is_alive():
                choice = input("Do you want to: 1. Attack, or 2. Switch (type the number)")
                while choice.isdigit() and 1 <= int(choice) <= 2:
                    if choice == "1":
                        self.player.choose_attack(self.rival.active)
                        break
                    elif choice == "2":
                        self.player.switch_pokemon()
                        break
            else:
                self.player.switch_pokemon()
                continue
            time.sleep(2)
            if self.rival.active.is_alive():
                self.rival.active.use_attack(random.choice(self.rival.active.get_moves()), self.player.active)
            else:
                rival_alive = [pokemon for pokemon in self.rival.team if pokemon.is_alive() and pokemon != self.rival.active]
                if len(rival_alive) == 0:
                    break
                else:
                    self.rival.active = random.choice(rival_alive)
                    print(f"Rival sent out {self.rival.active.name}.")

        if self.player.has_alive_pokemon():
            print("You win!")
        else:
            print("You lost!")

try:
    while True:
        your_pokemon = [copy.deepcopy(pokemon) for pokemon in random.sample(all_pokemon, 6)]
        rival_pokemon = [copy.deepcopy(rivpokemon) for rivpokemon in random.sample(all_pokemon, 6)]
        You = Trainer("You", your_pokemon)
        Rival = Trainer("Rival", rival_pokemon)

        battle = Battle(You, Rival)
        battle.battle()
        pass
except KeyboardInterrupt:
    print("\nBattle stopped by user.")







