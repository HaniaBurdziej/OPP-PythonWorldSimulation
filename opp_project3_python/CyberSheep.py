from Animal import Animal

class CyberSheep(Animal):
    def __init__(self, strength=11, initiative=4, age=1):
        super().__init__(strength, initiative, age)
        self.symbol = 'C'

    def GetBaby(self):
        baby = CyberSheep()
        return baby

    def __GetCyberMove(self, organisms, n, m):
        firstHogweed = True
        chosenMove = -1
        for i in range (len(organisms)):
            for j in range (len(organisms[0])):
                if organisms[i][j].IfAlive() and organisms[i][j].GetSymbol() == 'S':
                    distanceX = abs(i - n[0])
                    distanceY = abs(j - m[0])
                    if distanceX >= distanceY :
                        if i < n[0]:
                            move = 0
                        elif i > n[0]:
                            move = 1
                    else:
                        if j < m[0]:
                            move = 2
                        elif j > m[0]:
                            move = 3
                    if firstHogweed:
                        chosenMove = move
                        firstHogweed = False
                        chosenDistance = distanceY + distanceX
                    elif chosenDistance > distanceY + distanceX:
                        chosenDistance = distanceX + distanceY
                        chosenMove = move
        return chosenMove

    def Eat(self, n, m, newN, newM, organisms, world):
        world.AddComment(0, organisms[newN][newM].GetSymbol(), organisms[n][m].GetSymbol())
        if organisms[newN][newM].IfPoisonous():
            if self.IfImmortal(world):
                world.AddComment(6, organisms[newN][newM].GetSymbol())
                self.Move(organisms, newN, newM, n, m)
            else:
                world.AddComment(4, organisms[n][m].GetSymbol(), organisms[newN][newM].GetSymbol())
                organisms[newN][newM].Unalive()
                self.Unalive()
        elif organisms[newN][newM].IfGivesStrength():
            organisms[n][m].AddStrength(3)
            self.Move(organisms, newN, newM, n, m)
        else:
            self.Move(organisms, newN, newM, n, m)

    def Action(self, organisms, n, m, world):
        newN = [n]
        newM = [m]
        move = -1
        move = self.__GetCyberMove(organisms, newN, newM)
        if move == -1:
            move = self.GetMove(newN[0], newM[0], 1, world)
        self.MovePlace(newN, newM, move)      
        if organisms[newN[0]][newM[0]] is not None and not self.CheckPositionforLive(newN[0], newM[0], organisms):
            self.Move(organisms, newN[0], newM[0], n, m)
        elif isinstance(organisms[newN[0]][newM[0]], Animal):
            self.Attack(n, m, newN[0], newM[0], organisms, world)
        else:
            self.Eat(n, m, newN[0], newM[0], organisms, world)