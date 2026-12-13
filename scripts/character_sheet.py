# Parent class for characters

class Character:
    SIZE_MODIFIERS = {
        # Fine
        "F": {"ac": 8, "maneuver": -8},
        # Diminuitive
        "D": {"ac": 4, "maneuver": -4},
        # Tiny
        "T": {"ac": 2, "maneuver": -2},
        # Small
        "S": {"ac": 1, "maneuver": -1},
        # Medium
        "M": {"ac": 0, "maneuver": 0},
        # Large
        "L": {"ac": -1, "maneuver": 1},
        # Huge
        "H": {"ac": -2, "maneuver": 2},
        # Gargantuan
        "G": {"ac": -4, "maneuver": 4},
        # Colossal
        "C": {"ac": -8, "maneuver": 8},
    }

    def __init__(self, name="", class_name=None):
        # Initial constructors
        self.name = name
        self.class_name = class_name
        self.level = 1
        self.size = "M"

        # Armour Attributes
        self.armour_bonus = 0
        self.shield_bonus = 0
        self.natural_armour = 0
        self.misc_modifer = 0

        # Initalising dictionaries 
        self.ability_scores = {
            "Strength": None,
            "Dexterity": None,
            "Constitution": None,
            "Intelligence": None,
            "Wisdom": None,
            "Charisma": None
        }
        self.base_saves = {
            "Fortitude": 0,
            "Reflex": 0,
            "Will": 0
        }
        self.save_modifiers = {
            "Fortitude": 0,
            "Reflex": 0,
            "Will": 0
        }
        self.skills = {}

        self.modifiers = []

        self.base_attack_bonus = 0 
        self.magic_resistance = 0
         
        
    

        
    # Stat Modifier Method
    def _calculate_modifier(self, ability_score):
        return (ability_score - 10) // 2

    # Setting the Ability Score Method
    def set_ability_score(self, ability_name, score):
        self.ability_scores[ability_name] = score

    # Calls calculate_modifier
    def _get_ability_mod(self, ability_name):
        # variable's value is is equal to the self.ability_scores
        # dictionaries key 'abaility_name', 
        ability_value = self.ability_scores[ability_name]
        # Checking if the value is absent
        if ability_value is None:
            return None
        return self._calculate_modifier(ability_value)

    @property
    def ac_size_modifier(self):
        return self.SIZE_MODIFIERS[self.size]["ac"]

    @property
    def maneuver_size_modifier(self):
        return self.SIZE_MODIFIERS[self.size]["maneuver"]

    @property
    def armour_class(self):
        dex_modifier = self._get_ability_mod("Dexterity")

        if dex_modifier is None:
            return None

        return (
            10
            + dex_modifier
            + self.armour_bonus
            + self.shield_bonus
            + self.ac_size_modifier
            + self.natural_armour
            + self.misc_modifer)
   
   
    @property
    def touch_ac(self):
        dex_modifier = self._get_ability_mod("Dexterity")

        if dex_modifier is None:
            return None

        return (
            10
            + dex_modifier
            + self.ac_size_modifier
            + self.misc_modifer)


    @property
    def flat_footed_ac(self):

        return (
            10
            + self.armour_bonus
            + self.shield_bonus
            + self.ac_size_modifier
            + self.natural_armour
            + self.misc_modifer)


    @property
    def initiative(self):
        dex_modifier = self._get_ability_mod("Dexterity")

        if dex_modifier is None:
            return None

        return (
            dex_modifier
            + self.misc_modifer
        )


    @property
    def fortitude_save(self):
        constitution_modifier = self._get_ability_mod("Constitution")
        if constitution_modifier is None:
            return None

        return (
            self.base_saves["Fortitude"]
            + constitution_modifier
            + self.save_modifiers["Fortitude"]
        )


    @property
    def reflex_save(self):
        dexterity_modifier = self._get_ability_mod("Dexterity")
        if dexterity_modifier is None:
            return None

        return (
            self.base_saves["Reflex"]
            + dexterity_modifier
            + self.save_modifiers["Reflex"]
        )


    @property
    def will_save(self):
        wisdom_modifier = self._get_ability_mod("Wisdom")
        if wisdom_modifier is None:
            return None

        return (
            self.base_saves["Will"]
            + wisdom_modifier
            + self.save_modifiers["Will"]
        )


    @property
    def combat_maneuver_bonus(self):
        strength_modifier = self._get_ability_mod("Strength")
        if strength_modifier is None:
            return None

        return (
            self.base_attack_bonus
            + self.maneuver_size_modifier
            + strength_modifier
        )


    @property
    def combat_maneuver_defense(self):
        strength_modifier = self._get_ability_mod("Strength")
        dexterity_modifier = self._get_ability_mod("Dexterity")
        if strength_modifier is None or dexterity_modifier is None:
            return None

        return (
            10
            + self.base_attack_bonus
            + self.maneuver_size_modifier
            + strength_modifier
            + dexterity_modifier
        )
    


    def add_modifier(self, stat, bonus_type, bonus, source):
        self.modifiers.append(
            {"stat": stat,
             "type": bonus_type,
             "bonus": bonus,
             "source": source})

        