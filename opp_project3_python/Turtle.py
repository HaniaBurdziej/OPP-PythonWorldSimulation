import random
from Animal import Animal


class Turtle(Animal):
    def __init__(self, strength=2, initiative=1, age=1):
        super().__init__(strength, initiative, age)
        self.canReflectAttack = True
        self.symbol = ']'

    def Action(self, organisms, n, m, world):
        if random.randint(0, 3) == 0:
            super().Action(organisms, n, m, world)

    def GetBaby(self):
        return Turtle()


