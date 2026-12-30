from dataclasses import dataclass, field
from random import randint

@dataclass
class Die:
    count: int = 1
    sides: int = 6
    modifiers: int = 0
    
    def __str__(self) -> str: 
        if (self.count > 1): s = f"{self.count}D{self.sides}"
        else: s = f"D{self.sides}"
        if (self.modifiers != 0): s += f"+{self.modifiers}"
        return s
    
    def roll(self) -> int: return sum([randint(1, self.sides) for _ in range(self.count)]) + self.modifiers

def create_dice(n: str) -> Die:
    split_die = n.upper().replace(" ", "").split("D")
    sides_mods = split_die[1].split("+")
    if (len(sides_mods) == 1): sides_mods.append("0") # No modifier
    if (split_die[0]): count = int(split_die[0])
    else: count = 1
    sides = int(sides_mods[0])
    modifier = int(sides_mods[1])
    return Die(count, sides, modifier)
