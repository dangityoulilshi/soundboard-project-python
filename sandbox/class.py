class EnemyConstruct:
    def __init__(self, name: str, hp: int, attack_power: int):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
    def attack(self, target_name: str) -> str:
        return f"{self.name} атакует {target_name} и наносит {self.attack_power} урона"
Goblin = EnemyConstruct("Goblin", 100, 10)
print(f"Имя противника: {Goblin.name} \nЗдоровье противника: {Goblin.hp} \nСила противника: {Goblin.attack_power}")
print(Goblin.attack("Player"))

