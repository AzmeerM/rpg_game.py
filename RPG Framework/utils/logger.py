from .console import print_border

class GameLogger:
    @staticmethod
    def log_event(message):
        print(f"[EVENT] {message}")

    @staticmethod
    def log_combat(attacker, defender, damage):
        print_border("-")
        print(f"⚔️  {attacker} attacks {defender} for {damage} damage!")
        print_border("-")