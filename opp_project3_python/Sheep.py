from Animal import Animal

class Sheep(Animal):
    def __init__(self, strength=4, initiative=4, age=1):
        super().__init__(strength, initiative, age)
        self.symbol = '@'

    def GetBaby(self):
        baby = Sheep()
        return baby