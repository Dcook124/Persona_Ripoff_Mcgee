class Fighter(): 
    def __init__(self, fighter_class, name, clan, health, defense, phys_atk, magic_atk, stamina, mana, moves):
        
        # Fighter metadata
        self.fighter_class: str = fighter_class
        self.name: str = name 
        self.clan: str = clan 
        
        # Fighter statistics 
        self.health: int = health 
        self.defense: int = defense 
        self.phys_atk: int = phys_atk
        self.magic_atk: int = magic_atk
        self.stamina: int = stamina
        self.mana: int = mana
        
        # Fighter status effects and moves 
        self.buffs: list[str] = []
        self.debuffs: list[str] = []
        self.moves: list[Move] = moves

    def use_move(self):
        pass

    def print_stats(self):
        pass  