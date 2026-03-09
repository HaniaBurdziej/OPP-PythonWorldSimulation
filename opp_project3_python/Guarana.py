from Plant import Plant

class Guarana(Plant):
    def __init__(self):
        super().__init__()
        self.symbol = '*'
        self.givesStrength = True

    def GetBaby(self):
        baby = Guarana()
        return baby
