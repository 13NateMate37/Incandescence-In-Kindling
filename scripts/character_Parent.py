# Parent class for characters

class Character:
    def __init__(self, name="Unnamed Adventurer", class_name=None):
        # Initial constructors
        self.name = name
        self.class_name = class_name
        self.level = 1
        
        # Initalising dictionaries 
        self.ability_scores = {
            "Strength": None,
            "Dexterity": None,
            "Constitution": None,
            "Intelligence": None,
            "Wisdom": None,
            "Charisma": None
        }
        self.skills = {}

    # Stat Modifier Method
    def calculate_modifier(self, ability_score):
        return (ability_score - 10) // 2

    # Setting the Ability Score Method
    def set_ability_score(self, ability_name, score):
        self.ability_scores[ability_name] = score

    # Calls calculate_modifier
    def get_ability_mod(self, ability_name):
        # variable's value is is equal to the self.ability_scores
        # dictionaries key 'abaility_name', 
        ability_value = self.ability_scores[ability_name]
        # Checking if the value is absent
        if ability_value is None:
            return None
        return self.calculate_modifier(ability_value)

# character = Character()
# character.set_ability_score("Strength", 9)
# print(character.get_ability_mod("Strength"))
