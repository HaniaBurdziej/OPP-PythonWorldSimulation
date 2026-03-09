from Animal import Animal

class Fox(Animal):
    def __init__(self):
        super().__init__(3, 7, 1)
        self.symbol = '%'

    def Action(self, organisms, n, m, world):
        newN = [n]
        newM = [m]
        move = self.GetMove(newN[0], newM[0], 1, world)
        self.MovePlace(newN, newM, move)
        
        if organisms[newN[0]][newM[0]] is None or not self.CheckPositionforLive(newN[0], newM[0], organisms):
            self.Move(organisms, newN[0], newM[0], n, m)
        elif organisms[newN[0]][newM[0]].GetStrength() > self.GetStrength():
            if organisms[n - 1][m].GetStrength() <= self.GetStrength() or organisms[n + 1][m].GetStrength() <= self.GetStrength() or organisms[n][m-1].GetStrength() <= self.GetStrength() or organisms[n][m+1].GetStrength() <= self.GetStrength():
                self.Action(organisms, n, m, world)
        elif organisms[newN[0]][newM[0]].IfAnimal():
            if organisms[newN[0]][newM[0]].GetSymbol() == self.symbol:
                self.Breed(organisms, newN[0], newM[0], n, m, world)
            else:
                self.Attack(n, m, newN[0], newM[0], organisms, world)
        else:
            self.Eat(n, m, newN[0], newM[0], organisms, world)

    def GetBaby(self):
        return Fox()


