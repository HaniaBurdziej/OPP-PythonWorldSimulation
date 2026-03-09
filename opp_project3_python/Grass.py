from Plant import Plant

class Grass(Plant):
    def __init__(self):
        super().__init__()
        self.symbol = '.'

    def GetBaby(self):
        baby = Grass()
        return baby

