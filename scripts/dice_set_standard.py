from dice_class import Dice as D

class Coin(D):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =2, die_amount=die_amount)

class D4(D):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =4, die_amount=die_amount)

class D6(D):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =6, die_amount=die_amount)

class D8(D):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =8, die_amount=die_amount)

class D10(D):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =10, die_amount=die_amount)

class D12(D):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =12, die_amount=die_amount)

class D20(D):
    def __init__(self,  die_amount: int =1):
        super().__init__(sides =20, die_amount=die_amount)

class CustomDie(D):
    def __init__(self, sides: int, die_amount: int =1):
            super().__init__(sides = sides, die_amount=die_amount)