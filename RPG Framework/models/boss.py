from .character import Character
from utils import GameLogger

class Boss(Character):
    def __init__(self, name, health, base_damage, ultimate_name):
        super().__init__(name, health, base_damage)
        self.ultimate_name = ultimate_name

    def use_ultimate(self, target):
        ultimate_damage = self.base_damage * 2
        GameLogger.log_event(f"🔥 {self.name} UNLEASHES THEIR ULTIMATE: {self.ultimate_name}! 🔥")
        GameLogger.log_combat(self.name, target.name, ultimate_damage)
        target.take_damage(ultimate_damage)