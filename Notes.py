class Hero:
    """A brave RPG hero character."""
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
        self.is_alive = True

    def __str__(self):
        return (f"Name: {self.name}" ,
                f"health {self.health}" ,
                f"attack: {self.attack}",
                f"is_alive: {self.is_alive}")

hero_leia = Hero("Leia", 100, 150)
hero_lando = Hero("Lando", 95, 175)
hero_aria = Hero("Aria", 200, 200)

print(hero_leia.name)
print(hero_lando.name)
print(hero_aria.name)

print(hero_leia.health)
print(hero_leia.attack)
print(hero_leia.is_alive)

class Monster:
    def __init__(self, name, type, health):
        self.name = name
        self.type = type
        self.health = health

monster_goblin = Monster("Goblin", "Thief",25)
monster_orc = Monster("Orc", "Pig",100)
print(f"Name: {monster_goblin.name}, Health {monster_goblin.health}, Type: {monster_goblin.type}")
print(f"Name: {monster_orc.name}, Health {monster_orc.health}, Type: {monster_orc.type}")