from Animal import Animal

class Antelope(Animal):
    def __init__(self, strength=4, initiative=4, age=1):
        super().__init__(strength, initiative, age)
        self.canRunAway = True
        self.symbol = '!'

    def Action(self, organisms, n, m, world):
        steps = 2
        newN = [n]
        newM = [m]
        move = self.GetMove(newN[0], newM[0], steps, world)
        self.MovePlace(newN, newM, move)
        
        if organisms[newN[0]][newM[0]] is None or not self.CheckPositionforLive(newN[0], newM[0], organisms):
            self.Move(organisms, newN[0], newM[0], n, m)
        elif organisms[newN[0]][newM[0]].IfAnimal():
            if organisms[newN[0]][newM[0]].GetSymbol() == self.symbol:
                self.Breed(organisms, newN[0], newM[0], n, m, world)
            else:
                self.Attack(n, m, newN[0], newM[0], organisms, world)
        else:
            self.Eat(n, m, newN[0], newM[0], organisms, world)

    def GetBaby(self):
        return Antelope()