from util import create_dice
from units import Unit, Model
from weapons import WeaponProfile, MeleeWeapon, RangedWeapon, create_weapon_table

# weapon profiles
# melee weapon profiles
gaping_maw_profile = WeaponProfile("Gaping Maw", 0, 1, 2, 5, 0, create_dice("d3+2"), ["Extra Attacks", "Devestating Wounds", "Precision"])
scything_talons_profile = WeaponProfile("Scything Talons", 0, 12, 2, 7, -2, 2)
close_combat_weapon_profile = WeaponProfile("Close combat weapon", 0, 1, 4, 3, 0, 1)
chainsword_profile = WeaponProfile("Chainsword", 0, 3, 4, 3, 0, 1)
mace_of_the_righteous_profile = WeaponProfile("Mace Of The Righteous", 0, 4, 3, 5, -2, 2)

# ranged weapon profiles
ministorum_hand_flamer_profile = WeaponProfile("Ministorum hand flamer", 12, create_dice("d6"), 0, 4, 0, 1, ["Ignores Cover", "Pistol", "Torrent", "Assault"])
bolt_pistol_profile = WeaponProfile("Bolt pistol", 12, 1, 3, 4, 0, 1, ["Pistol", "Assault"])
boltgun_profile = WeaponProfile("Boltgun", 24, 1, 3, 4, 0, 1, ["Rapid Fire 1", "Assault"])
ministorum_heavy_flamer_profile = WeaponProfile("Ministorum heavy flamer", 12, create_dice("d6"), 0, 6, -1, 1, ["Ignores Cover", "Torrent", "Assault"])
ministorum_flamer_profile = WeaponProfile("Ministorum flamer", 12, create_dice("d6"), 0, 5, 0, 1, ["Ignores Cover", "Torrent", "Assault"])
neuroparasite_profile = WeaponProfile("Neuroparasite", 18, 2, 2, 8, -2, create_dice("D3"), ["Precision", "Psychic", "Anti-Character 2+"])
neurolance_profile = WeaponProfile("Neurolance", 18, 2, 2, 12, -3, create_dice("D6"), ["Melta 2", "Psychic", "Anti-Character 2+"])
neuroblast_profile = WeaponProfile("Neuroblast",18, create_dice("2d6"), 2, 6, -2, 1, ["Blast", "Psychic", "Anti-Character 2+"])

# melee weapons
gaping_maw = MeleeWeapon("Gaping Maw", [gaping_maw_profile])
scything_talons = MeleeWeapon("Scything Talons", [scything_talons_profile])
close_combat_weapon = MeleeWeapon("Close combat weapon", [close_combat_weapon_profile])
chainsword = MeleeWeapon("Chainsword", [chainsword_profile])
mace_of_the_righteous = MeleeWeapon("Mace Of The Righteous", [mace_of_the_righteous_profile])

# ranged weapons
ministorum_hand_flamer = RangedWeapon("Ministorum hand flamer", [ministorum_hand_flamer_profile])
bolt_pistol = RangedWeapon("Bolt pistol", [bolt_pistol_profile])
boltgun = RangedWeapon("Boltgun", [boltgun_profile])
ministorum_heavy_flamer = RangedWeapon("Ministorum heavy flamer", [ministorum_heavy_flamer_profile])
ministorum_flamer = RangedWeapon("Ministorum flamer", [ministorum_flamer_profile])
psychic_tendril = RangedWeapon("Psychic Tendril", [neuroparasite_profile, neurolance_profile, neuroblast_profile])

# models
red_terror_model = Model("The Red Terror", 10, 8, 3, 9, 8, 3, None, [], [gaping_maw, scything_talons], [])
sister_superior_model = Model("Sister Superior", 6, 3, 3, 1, 7, 2, 6, [ministorum_hand_flamer], [close_combat_weapon, chainsword]) # , 
battle_sister_model = Model("Battle sister", 6, 3, 3, 1, 7, 2, 6, [bolt_pistol, boltgun], [close_combat_weapon])
battle_sister_with_special_or_heavy_weapon_model = Model("Battle sister w/ special or heavy weapon", 6, 3, 3, 1, 7, 2, 6, [bolt_pistol, ministorum_heavy_flamer], [close_combat_weapon])
battle_sister_with_special_weapon_model = Model("Battle sister w/ special weapon", 6, 3, 3, 1, 7, 2, 6, [bolt_pistol, ministorum_flamer], [close_combat_weapon])
dogmata_model = Model("Dogmata", 6, 3, 3, 3, 6, 2, 6, [bolt_pistol], [mace_of_the_righteous])

# units
dogmata = Unit("Dogmata", [dogmata_model], core_abilities = ["Support"], faction_abilities = ["Acts of faith"], detatchment_rules = ["Fervent purgation"], datasheet_abilities = ["Executioner of heretics (aura)", "Unflinching determination"], 
                     tags = ["Character", "Dogmata", "Faction: Adepta Sororitas", "Grenades", "Imperium", "Infantry"])
red_terror = Unit("The Red Terror", [red_terror_model], [], ["Deep Strike"], ["Synapse"], ["Mindhunger", "Higher Imperatives"], ["Swallow Whole", "Subterranean Hunter"], 
                        ["Burrowers", "Character", "Epic Hero", "Faction: Tyranids", "Great Devourer", "Mobile", "Monster", "The Red Terror", "Vanguard Invader"])
battle_sisters_squad = Unit("Battle sisters squad", [sister_superior_model, battle_sister_with_special_or_heavy_weapon_model, battle_sister_with_special_weapon_model] + [battle_sister_model for _ in range(7)], [dogmata], 
                                  faction_abilities = ["Acts of faith"], detatchment_rules = ["Fervent purgation"], datasheet_abilities = ["Defenders of the faith", "Cherub"])

print(battle_sisters_squad)