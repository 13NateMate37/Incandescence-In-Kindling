CHARACTER_CLASSES = {
    "Fighter": {
        "Hit Die": 10,
        "HP at level 1": 10 + "Con Modifier", 
        "Class Skills": ["Acrobatics", 
                         "Athletics", 
                         "History", 
                         "Intimidation",
                         "Insight",
                         "Perception",
                         "Survival"
                         ],
        "Class Features": {
            1: ["Fighting Style", "Second Wind"],
            2: ["Action Surge"],
            3: ["Fighter Subclass"],
            4: ["Ability Score Improvement"],
            5: ["Extra Attack", "Combat Prowess"],
            6: ["Ability Score Improvement"],
            7: ["Additional Subclass Freature"],
            8: ["Ability Score Improvement"],
            9: ["Indomitable"],
            10: ["Additional Subclass Freature"],
            11: ["Extra Attack 2"],                          
        },
        "Main Equipment": {
            "Armour Choices": [["Full Plate"],["Half Plate"],["Studded Leather"]],
            "Primary Weapon Choices": [["Glaive"], ["Longsword"], ["Scimitar", "Scimitar"]],
            "Secondary Weapon Choices": [["Shield"], ["Longbow"], ["Handaxe", "Handaxe"]],
            },
  
       
    },

    "Rogue": {
            "Hit Die": 8,
            "Class Skills": ["Acrobatics", 
                             "Deception", 
                             "Insight", 
                             "Investigation",
                             "Perception",
                             "Persuasion",
                             "Sleight of Hand",
                             "Stealth"
                            ],
            "Class Features": {
                1: ["Expertise", "Sneak Attack"],
                2: ["Cunning Action"],
                3: ["Rogue Subclass", "Steady Aim"],
                4: ["Ability Score Improvement"],
                5: ["Uncanny Dodge"],
                6: ["Expertise"],
                7: ["Evasion"],
                8: ["Ability Score Improvement"],
                9: ["Additional Subclass Feature"],
                10: ["Ability Score Improvement"],
                11: ["Reliable Talent"],                          
            },
            "Starting Equipment": {
                "Armour Choices": ["Theive's Cloak", "Studded Leather", "Chain Shirt"],
                "Primary Weapon Choices": ["Rapier", "Shortsword", "Light Crossbow"],
                "Secondary Weapon Choices": ["Shield", "Shortbow", "2x Daggers"],
                "Adventuring Pack": [],
                "Toolkit Choice": []
            }, 
        },

        "Cleric": {
            "Hit Die": 8,
            "Class Skills": ["History",
                             "Insight", 
                             "Medicine",
                             "Perception",
                             "Persuasion",
                             "Religion",
                            ],
            "Class Features": {
                1: ["Spellcasting", "Cleric Subclass"],
                2: ["Channel Divinity: Turn Undead","Channel Divinity: Harness Power"],
                3: [""],
                4: ["Ability Score Improvement"],
                5: ["Dead to Dust"],
                6: ["Channel Divinity Uses +1", "Additional Subclass Feature"],
                7: [""],
                8: ["Ability Score Improvement", "Dead to Dust Improvement"],
                9: [],
                10: ["Divine Intervention"],
                11: ["Dead to Dust Improvement"],              
            },
            "Starting Equipment": {
                "Armour Choices": ["Half Plate", "Studded Leather"],
                "Primary Weapon Choices": ["Mace", "Warhammer"],
                "Secondary Weapon Choices": ["Shield", "Light Crossbow"],
            },
        },

    "Sorcerer": {
                "Hit Die": 6,
                "Class Skills": ["Arcana",
                                "Deception", 
                                "Insight",
                                "Intimidation",
                                "Persuasion",
                                "Religion",
                                ],
                "Class Features": {
                    1: ["Spellcasting", "Sorcerer Subclass"],
                    2: ["Font of Magic"],
                    3: ["Metamagic"],
                    4: ["Ability Score Improvement"],
                    5: ["Dead to Dust"],
                    6: ["Clerical Prowess Uses +1", "Additional Subclass Feature"],
                    7: [""],
                    8: ["Ability Score Improvement", "Dead to Dust Improvement"],
                    9: [],
                    10: ["Hymn of Aid"],
                    11: ["Dead to Dust Improvement"],              
                },
                "Starting Equipment": {
                    "Armour Choices": ["Full Plate", "Half Plate", "Studded Leather"],
                    "Primary Weapon Choices": ["Glaive", "Longsword", "2x Schimitars"],
                    "Secondary Weapon Choices": ["Shield", "Longbow", "2x Handaxes"],

                },
            },
}


