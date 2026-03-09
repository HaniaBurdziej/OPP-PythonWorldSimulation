from Animal import Animal

class Wolf(Animal):
    def __init__(self, strength=9, initiative=5, age=1):
        super().__init__(strength, initiative, age)
        self.symbol = '#'

    def GetBaby(self):
        baby = Wolf()
        return baby