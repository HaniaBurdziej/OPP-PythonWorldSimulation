from Plant import Plant

class SowThistle(Plant):
    def __init__(self):
        super().__init__()
        self.symbol = '^'

    def Action(self, organisms, n, m, world):
        self.TrySow(organisms, n, m, world)
        self.TrySow(organisms, n, m, world)
        self.TrySow(organisms, n, m, world)

    def GetBaby(self):
        baby = SowThistle()
        return baby