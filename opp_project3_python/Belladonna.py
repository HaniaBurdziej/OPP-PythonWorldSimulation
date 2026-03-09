from Plant import Plant

class Belladonna(Plant):
    def __init__(self):
        super().__init__()
        self.symbol = 'B'
        self.poisonous = True
        self.strength = 99

    def GetBaby(self):
        baby = Belladonna()
        return baby