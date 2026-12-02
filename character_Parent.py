# Parent class for characters

class Character:
    def __init__(self, name="Unamed Adventurer", class_name="Choose a Class"):
        # Initial constructors
        self.name = name
        self.class_name = class_name
        self.level = 1
        
        # Initalising dictionaries 
        self.ability_scores = {
            "Strength": None,
            "Dexterity": None,
            "Consitution": None,
            "Intelligence": None,
            "Wisdom": None,
            "Charisma": None
        }
        self.skills = {}

    # Stat Modider Method
    def calculate_modifier(self, ability_value):
        return (ability_value - 10) // 2