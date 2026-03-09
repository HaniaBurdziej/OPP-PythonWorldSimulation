import random
from Organism import Organism

class Plant(Organism):
    SOW_PROBABILITY = 6

    def __init__(self):
        super().__init__()
        self.alive = True

    def TrySow(self, organisms, n, m, world):
        babyN = [n]
        babyM = [m]
        if random.randint(0, self.SOW_PROBABILITY - 1) != 0:
            return
        else:
            move = self.GetMoveForEmptyPlace(babyN[0], babyM[0], organisms, world)
            if move != -1:
                self.MovePlace(babyN, babyM, move)
                baby = self.GetBaby()
                organisms[babyN[0]][babyM[0]] = baby
                world.AddComment(5, organisms[n][m].GetSymbol())

    def Action(self, organisms, n, m, world):
        self.TrySow(organisms, n, m, world)


