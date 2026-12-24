class Fighter(): 
    def __init__(self, fighter_class, name, clan, 
                 health, defense, phys_atk, magic_atk, 
                 stamina, mana, fitness, moves):
        
        # Fighter metadata
        self.fighter_class: str = fighter_class # Fighter class provides certain base level boosts to stats dependent on the class
        self.name: str = name # The fighters name. Mostly superfluous and for individuality 
        self.clan: str = clan # The clan the fighter is in. Again mostly superfluous for individuality 
        
        # Fighter statistics 
        self.health: int = health # The fighters health. When it hits 0 their dead 
        self.defense: int = defense # The fighters defense. Defense subtracts incoming damage by the fighters defense 
        self.phys_atk: int = phys_atk # The fighters physical attack stat. This impacts damage done by physical moves 
        self.magic_atk: int = magic_atk # The fighters magical attack stat. This impacts damage done by magic moves 
        self.stamina: int = stamina # Fighters current stamina. Fighters need stamina to perform physical moves. No stamina = No physical moves 
        self.mana: int = mana # Fighters fitness stat. This impacts how much stamina a fighter needs to perform physical moves. Worse fitness = more stamina cost. 
        self.fitness: int = fitness # Fighters current mana value. Fighters need mana to perform magic attack. 
        # Magic doesn't currently have an equivalent of fitness and for now I think it will stay that way as I want magic to be somewhat different from physical attack
        
        # Fighter status effects and moves 
        self.buffs: list[str] = [] # Current status buffs the fighter has applied to them 
        self.debuffs: list[str] = [] # Current status debuffs the fighter has applied to them 
        self.moves: list[Move] = moves # The fighters moveset. Currently I think 5 moves total but subject to change for sure 
        # Currently not sure if I want status effects to be objects or not 
        # Moves will be there objects usable by Fighter objects 
        
    def use_physical_move(self, move, target):
        """
        Instance method for using physical moves
        """

        if self.stamina > move.stamina_cost: 

            self.stamina -= (move.stamina_cost - self.fitness) 
            target.health -= ((move.damage * self.phys_atk) - target.defense)

        print(f"{self.name} attacks {target.name} for {move.damage} damage")
        print(f"{target.name} loses {move.damage} health")
        print(f"{target.name}'s health is now {target.health}")


    def use_magical_move(self, move, target):
        """
        Instance method for using magical moves
        """
        if self.mana > move.mana_cost:

            self.mana -= move.mana_cost
            target.health -= ((move.damage * self.magic_atk) - target.defense)

        print(f"{self.name} attacks {target.name} for {move.damage} damage")
        print(f"{target.name} loses {move.damage} health")
        print(f"{target.name}'s health is now {target.health}")
        
    def use_buff_move(self, move, target):
        """
        Instance method for using moves that buff the target
        """
        pass

    def use_debuff_move(self, move, target):
        """
        Instance method for using moves that debuff the target 
        """
        pass
    def use_move(self, move, target):
        """
        Catch-all instance method for using moves that don't fall into the other categories. Not sure if this is neccessary right now 
        """
        pass 

    def print_stats(self):

        print(f"This heroes name is {self.name}. They are apart of the clan: {self.clan}")
        print(f"{self.name}'s Statistics: ")
        print(f"Health: {self.health}")
        print(f"Defense: {self.defense}")
        print(f"Physical attack: {self.phys_atk}")
        print(f"Magic attack: {self.magic_atk}")
        print(f"Stamina: {self.stamina}")
        print(f"Fitness: {self.fitness}")
        print(f"Mana: {self.mana}")
        print(f"Current buffs: {self.buffs}")
        print(f"Current debuffs: {self.debuffs}")
        print(f"Available moves: {self.moves}")