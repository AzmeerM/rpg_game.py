from utils import GameLogger


class Character:
    def __init__(self, name, health, base_damage):
        self.name = name
        self.max_health = health
        self.health = health
        self.base_damage = base_damage
        self.weapon = None

    def equip_weapon(self, weapon):
        self.weapon = weapon
        GameLogger.log_event(f"{self.name} equipped {weapon.name}!")

    def attack(self, target):
        bonus = self.weapon.damage_bonus if self.weapon else 0
        total_damage = self.base_damage + bonus

        GameLogger.log_combat(self.name, target.name, total_damage)
        target.take_damage(total_damage)

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)
        GameLogger.log_event(f"{self.name} has {self.health}/{self.max_health} HP remaining.")

    def is_alive(self):
        return self.health > 0