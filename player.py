from fighter import Fighter

class Player(Fighter):
    def __init__(self, fighter_class, name, clan, 
                 health, defense, phys_atk, magic_atk, 
                 stamina, mana, fitness, moves):
        
        super().__init__(fighter_class, name, clan, 
                         health, defense, phys_atk, magic_atk, 
                         stamina, mana, fitness, moves)
