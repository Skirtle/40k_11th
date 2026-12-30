from dataclasses import dataclass, field
import weapons

INDENTS = 2

@dataclass
class Model():
    name: str
    movement: int
    toughness: int
    save: int
    wounds: int
    leadership: int
    objective_control: int
    invulv_save: int | None
    
    ranged_weapons: list[weapons.RangedWeapon] = field(default_factory = list)
    melee_weapons: list[weapons.MeleeWeapon] = field(default_factory = list)
    wargear: list[str] = field(default_factory = list)
    
    def __str__(self) -> str: return self.name
    def __repr__(self) -> str: return self.name
    def __hash__(self) -> int: return self.name.__hash__() 
    
    
@dataclass
class Unit():
    name: str
    models: list[Model] = field(default_factory = list)
    attached_units: list[Unit] = field(default_factory = list)
    core_abilities: list[str] = field(default_factory = list)
    faction_abilities: list[str] = field(default_factory = list)
    detatchment_rules: list[str] = field(default_factory = list)
    datasheet_abilities: list[str] = field(default_factory = list)
    tags: list[str] = field(default_factory = list)
    
    def __str__(self) -> str:
        uniqie_models: dict[Model, int] = {}
        s = f"{self.name}\n"
        for model in self.models:
            if (model not in uniqie_models): uniqie_models[model] = 1
            else: uniqie_models[model] += 1
        
        
        for individual_model, count in uniqie_models.items():
            s += f"{' ' * INDENTS}x{count} {individual_model.name}\n"
            s += weapons.create_weapon_table(individual_model.ranged_weapons, INDENTS, 2)
            s += "\n"
            s += weapons.create_weapon_table(individual_model.melee_weapons, INDENTS, 2)
            s += "\n"
            
        if (len(self.attached_units) != 0):
            s += f"{' ' * INDENTS}Supported by\n"
            for support_model in self.attached_units:
                s += f"{' ' * INDENTS * 2}x{len(support_model.models)} {support_model.name}\n"
                s += weapons.create_weapon_table([weapon for model in support_model.models for weapon in model.ranged_weapons], INDENTS, 3)
                s +="\n"
                s += weapons.create_weapon_table([weapon for model in support_model.models for weapon in model.melee_weapons], INDENTS, 3)
                s +="\n"
        
        return s[:-1]
    
    def __repr__(self) -> str: return self.name