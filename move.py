class Move():
    def __init__(self, name, description, 
                 attack_type, damage, 
                 defense_fx, phys_atk_fx, magic_atk_fx, 
                 stamina_fx, mana_fx, fitness_fx,  
                 stamina_cost, mana_cost, 
                 buff_fx, debuff_fx):
        
        # Move metadata
        self.name: str = name # The attaks name e.g. Hit, Block, jab etc
        self.description: str = description # A more detailed description of the attack 
        self.attack_type: str = attack_type # The attack type of the move. Physical or magical 

        # Move statistics effects
        # If a move has no effect on a certain stat then it is 0 
        self.damage: int = damage # The amount of damage the move does. 
        self.defense_fx: int = defense_fx # The amount the move changes the fighters defense
        self.phys_atk_fx: int = phys_atk_fx # The amount the move changes the fighters phys_atk
        self.magic_atk_fx: int = magic_atk_fx # The amount the move changes the fighters magic_atk
        self.stamina_fx: int = stamina_fx # The amount the move changes the fighters stamina 
        self.mana_fx: int = mana_fx # The amount the move changes the fighters mana
        self.fitness_fx: int = fitness_fx # The amount the move changes the fighters fitness 

        # Move costs 
        self.stamina_cost: int = stamina_cost # Stamina cost of the move if its a physical attack 
        self.mana_cost: int = mana_cost # Mana cost of the move if its a magical attack 

        # Move status effects 
        self.buff_fx: list[str]  = buff_fx # Buffs the move applies or takes away 
        self.debuff_fx: list[str] = debuff_fx # Debuffs the move applies or takes away 

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name