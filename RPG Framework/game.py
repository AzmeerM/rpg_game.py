import random
from constants import (
    INTRO_MESSAGE, PLAYER_INITIAL_HEALTH, PLAYER_INITIAL_DAMAGE,
    GOBLIN_KING_NAME, GOBLIN_KING_HEALTH, GOBLIN_KING_DAMAGE,
    WEAPON_ROCK_NAME, WEAPON_ROCK_DAMAGE_BONUS
)
from utils import clear_screen, press_enter, print_border
from models import Weapon, Character, Boss


class Game:
    def __init__(self):
        self.player = None
        self.boss = None

    def setup_game(self):
        clear_screen()
        print_border()
        print(INTRO_MESSAGE.strip())
        print_border()

        player_name = input("Enter your hero's name: ") or "Hero"
        self.player = Character(player_name, PLAYER_INITIAL_HEALTH, PLAYER_INITIAL_DAMAGE)

        starting_weapon = Weapon(WEAPON_ROCK_NAME, WEAPON_ROCK_DAMAGE_BONUS)
        self.player.equip_weapon(starting_weapon)

        self.boss = Boss(GOBLIN_KING_NAME, GOBLIN_KING_HEALTH, GOBLIN_KING_DAMAGE, "Ground Slam")
        press_enter()

    def play_turn(self):
        clear_screen()
        print(f"--- {self.player.name} vs {self.boss.name} ---")
        print(f"{self.player.name}: {self.player.health} HP | {self.boss.name}: {self.boss.health} HP\n")

        self.player.attack(self.boss)
        if not self.boss.is_alive():
            return

        press_enter()

        if random.random() > 0.7:
            self.boss.use_ultimate(self.player)
        else:
            self.boss.attack(self.player)

        press_enter()

    def run(self):
        self.setup_game()
        while self.player.is_alive() and self.boss.is_alive():
            self.play_turn()

        clear_screen()
        print_border()
        if self.player.is_alive():
            print(f"🏆 Victory! {self.player.name} has defeated the evil {self.boss.name}! 🏆")
        else:
            print(f"💀 Game Over! {self.player.name} was defeated by {self.boss.name}... 💀")
        print_border()