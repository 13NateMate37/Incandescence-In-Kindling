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


class Coin(Dice):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =2, die_amount=die_amount)

class D4(Dice):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =4, die_amount=die_amount)

class D6(Dice):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =6, die_amount=die_amount)

class D8(Dice):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =8, die_amount=die_amount)

class D10(Dice):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =10, die_amount=die_amount)

class D12(Dice):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =12, die_amount=die_amount)

class D20(Dice):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =20, die_amount=die_amount)

class CustomDie(Dice):
    def __init__(self, sides: int, die_amount: int =1):
            super().__init__(sides = sides, die_amount=die_amount)


def roll_4d6d1():
    # Roll four d6 
    dice = D6(4).roll()
    # Sorts them ascending, slices index 0 out,
    # sums the rest 
    result = sum(sorted(dice)[1:])
    return dice, result


# print(roll_4d6d1())
# print(roll_4d6d1())
# print(roll_4d6d1())
# print(roll_4d6d1())
# print(roll_4d6d1())
# print(roll_4d6d1())
