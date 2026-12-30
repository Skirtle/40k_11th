from dataclasses import dataclass, field
from util import Die, create_dice

@dataclass
class WeaponProfile():
    name: str
    range: int # Range of 0 means melee
    attacks: int | Die
    skill: int
    strength: int
    armor_piercing: int
    damage: int | Die
    tags: list[str] = field(default_factory = list)
    
    def __hash__(self) -> int: return self.name.__hash__() 
    
    

@dataclass
class RangedWeapon():
    name: str
    profiles: list[WeaponProfile] = field(default_factory = list)
    selected_profile: WeaponProfile | None = None
    
    def __hash__(self) -> int: return self.name.__hash__() 

    def __post_init__(self) -> None:
        if (len(self.profiles) == 1): self.selected_profile = self.profiles[0]
    
@dataclass
class MeleeWeapon():
    name: str
    profiles: list[WeaponProfile] = field(default_factory = list)
    selected_profile: WeaponProfile | None = None
    
    def __hash__(self) -> int: return self.name.__hash__() 

    def __post_init__(self) -> None:
        if (len(self.profiles) == 1): self.selected_profile = self.profiles[0]

def create_weapon_table(weapons: list[RangedWeapon] | list[MeleeWeapon], indent_length: int = 0, indent_count: int = 0) -> str:
    if (len(weapons) == 0): return ""
    if (isinstance(weapons[0], RangedWeapon)): is_ranged_weapon = True
    else: is_ranged_weapon = False
    
    names = ["Ranged Weapon"] if is_ranged_weapon else ["Melee Weapon"]
    ranges = ["Range"]
    attacks = ["A"]
    skills = ["BS"] if is_ranged_weapon else ["WS"]
    strengths = ["S"]
    armor_piercings = ["AP"]
    damages = ["D"]
    tags = [""]
    
    for weapon in weapons:
        for profile in weapon.profiles:
            if (profile.name in names): continue
            names.append(str(profile.name))
            
            if (is_ranged_weapon): ranges.append(str(profile.range))
            else: ranges.append("Melee")
            attacks.append(str(profile.attacks))
            skills.append(str(profile.skill))
            strengths.append(str(profile.strength))
            armor_piercings.append(str(profile.armor_piercing))
            damages.append(str(profile.damage))
            tags.append(", ".join(map(str, profile.tags)))
        
    sorted_data = sorted(
    zip(names[1:], ranges[1:], attacks[1:], skills[1:], strengths[1:], armor_piercings[1:], damages[1:], tags[1:]),  key=lambda x: x[0].lower())
    (names[1:], ranges[1:], attacks[1:], skills[1:], strengths[1:], armor_piercings[1:], damages[1:], tags[1:]) = map(list, zip(*sorted_data))
    
    extra_padding = 2
    name_width = max(len(x) for x in names) + extra_padding
    range_width = max([len(x) for x in ranges]) + extra_padding
    attack_width = max([len(x) for x in attacks]) + extra_padding
    skill_width = max([len(x) for x in skills]) + extra_padding
    strength_width = max([len(x) for x in strengths]) + extra_padding
    armor_piercing_width = max([len(x) for x in armor_piercings]) + extra_padding
    damage_width = max([len(x) for x in damages]) + extra_padding
    
    s = ""
    for index in range(len(names)):
        s += f"{' ' * indent_length * indent_count}{' ' * indent_count * indent_length}|{names[index].center(name_width)}|"
        s += f"{ranges[index].center(range_width)}|"
        s += f"{attacks[index].center(attack_width)}|"
        s += f"{skills[index].center(skill_width)}|"
        s += f"{strengths[index].center(strength_width)}|"
        s += f"{armor_piercings[index].center(armor_piercing_width)}|"
        s += f"{damages[index].center(damage_width)}|"
        s += " " + tags[index]
        s += "\n"

    return s


def main():
    neuroparasite = WeaponProfile("Neuroparasite (Destabalising Predation)", 18, 2, 2, 8, -2, create_dice("d3"), ["Precision", "Psychic", "Anti-Character 2+"])
    neurolance = WeaponProfile("Neurolance (Destabalising Predation)", 18, 2, 2, 12, -3, create_dice("d6"), ["Melta 2", "Psychic", "Anti-Character 2+"])
    neuroblast = WeaponProfile("Neuroblast (Destabalising Predation)", 18, create_dice("2d6"), 2, 6, -2, 1, ["Blast", "Psychic", "Anti-Character 2+"])
    psychic_tendril = RangedWeapon("Psychic Tendril", [neuroparasite, neurolance, neuroblast])
    
if __name__ == "__main__":
    main()