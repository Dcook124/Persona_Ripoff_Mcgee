Fighter class specs 
Instance variables 
- Fighter class. self.class = class 
- Health. self.health = health
- Defense. self.defense = defense  
- Physical attack. self.phys_atk = phys_atk
- Magical attack. self.magic_atk = magic_atk
- Stamina. self.stamina = stamina
- Mana. self.mana = mana 
- Name. self.name = name
- Moves. self.moves = {
    1 : "move_name"
    2 : "move_name"
    etc 
}
- Clan. self.clan = clan
- Buffs. self.buffs = []
- Debuffs. self.debuffs = []


Player class specs 
Instance variables 
All inherited from fighter 

Enemy
All inherited from fighter 

Move class specs
- Name. self.move_name = move_name
- Damage. self.dmg = dmg 
- Type. self.type = type 
- Effect. self.effect = effect 
- Description. self.description = description

Buffs 
- Boldended. Fighter feels braver boosting phys atk, def, stamina 
- Enlightend. Fighter feels smarter boosting magic atk
- Regenaration. Fighter regains health every turn 
- Strengthend. Fighter deals more phys atk and lowers stamina cost 
- 

Debuffs
- Frightend. Fighter is afraid lowering phys atk, def, stamina
- Benighted. Fighter is stupider lowering magic atk
- Crippled. Fighter is crippled increasing stamina cost of physical moves
- Withered. Fighter is withering away lowering health and phys atk every turn until cured 
- Poisoned. Fighter is poisoned and loses health every turn 