from random import randint



class Dice:

    # Dunder init for initialising an instance of Dice class,
    # with its number of sides and die_amount in total.
    # Taking sides and die_amount as paramaters 
    def __init__(self, sides: int, die_amount: int):

        # Runtime validation check to make sure that whole numbers have been 
        # fed in for the parameters, and to check that they're of the minimum  
        # value requirement
        if not isinstance(sides, int) or sides < 2:
            raise ValueError("'Sides' value must be at least 2")
        if not isinstance(die_amount, int) or die_amount < 1:
            raise ValueError("'die_amount' value must be at least 1")

        # Assigning the self attribute values
        self.sides = sides
        self.die_amount = die_amount


    # Roll method of the Dice class
    def roll(self):

        return [
            randint(1, self.sides) 
            for _ in range(self.die_amount) 
        ]


    # Totaler
    def total(self):
      return sum(self.roll())
