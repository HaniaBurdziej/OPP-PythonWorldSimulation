from Plant import Plant
import random

class SosnowskysHogweed(Plant):
    def __init__(self):
        super().__init__()
        self.deadly = True
        self.strength = 10
        self.symbol = 'S'

    def Action(self, organisms, n, m, world):
        if random.randint(0, 1) == 0:
            self.TrySow(organisms, n, m, world)

        positions = [(n - 1, m), (n + 1, m), (n, m - 1), (n, m + 1)]
        for pos in positions:
            new_n, new_m = pos
            if world.PlaceAvailable(new_n, new_m) and organisms[new_n][new_m] is not None:
                if organisms[new_n][new_m].IfAnimal() and organisms[new_n][new_m].IfAlive() and not organisms[new_n][new_m].GetSymbol() == 'C':
                    if organisms[new_n][new_m].IfImmortal(world):
                        world.AddComment(6, organisms[n][m].GetSymbol())
                    else:
                        world.AddComment(4, organisms[new_n][new_m].GetSymbol(), organisms[n][m].GetSymbol())
                        organisms[new_n][new_m].Unalive()

    def GetBaby(self):
        baby = SosnowskysHogweed()
        return baby

