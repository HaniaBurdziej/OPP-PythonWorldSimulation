import random
from Organism import Organism

class Animal(Organism):
    def __init__(self, strength, initiative, age):
        super().__init__(strength, initiative, age)
        self.ifAnimal = True

    def __del__(self):
        self.alive = False

    def Action(self, organisms, n, m, world):
        newN = [n]
        newM = [m]
        move = self.GetMove(newN[0], newM[0], 1, world)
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

    def Breed(self, organisms, n1, m1, n2, m2, world):
        mom = random.randint(0, 1)
        babyN = [n2]
        babyM = [m2]
        if mom == 0:
            babyN[0] = n1
            babyM[0] = m1
        move = self.GetMoveForEmptyPlace(babyN[0], babyM[0], organisms, world)
        if move != -1:
            self.MovePlace(babyN, babyM, move)
            baby = self.GetBaby()
            organisms[babyN[0]][babyM[0]] = baby
            world.AddComment(3, self.symbol)
        else:
            mom = (mom + 1) % 2
            if mom == 0:
                babyN[0] = n1
                babyM[0] = m1
            else:
                babyN[0] = n2
                babyM[0] = m2
            move = self.GetMoveForEmptyPlace(babyN[0], babyM[0], organisms, world)
            if move != -1:
                self.MovePlace(babyN, babyM, move)
                baby = self.GetBaby()
                organisms[babyN[0]][babyM[0]] = baby
                world.AddComment(3, self.symbol)

    def Attack(self, n, m, newN, newM, organisms, world):
        if organisms[newN][newM].IfCanRunAway():
            if random.randint(0, 1) == 0:
                world.AddComment(2, organisms[newN][newM].GetSymbol(), organisms[n][m].GetSymbol())
                organisms[newN][newM].RunAway(newN, newM, organisms, world)
                self.Move(organisms, newN, newM, n, m)
        elif organisms[newN][newM].IfCanReflectAttack() and self.GetStrength() < 5:
            world.AddComment(1, organisms[newN][newM].GetSymbol(), organisms[n][m].GetSymbol())
        else:
            if organisms[newN][newM].GetStrength() > self.GetStrength():
                if self.IfImmortal(world):
                    world.AddComment(6, organisms[newN][newM].GetSymbol())
                else:
                    world.AddComment(4, organisms[n][m].GetSymbol(), organisms[newN][newM].GetSymbol())
                    self.Unalive()
            else:
                if organisms[newN][newM].IfImmortal(world):
                    world.AddComment(6, organisms[n][m].GetSymbol())
                else:
                    world.AddComment(4, organisms[newN][newM].GetSymbol(), organisms[n][m].GetSymbol())
                    self.Move(organisms, newN, newM, n, m)

    def Eat(self, n, m, newN, newM, organisms, world):
        world.AddComment(0, organisms[newN][newM].GetSymbol(), organisms[n][m].GetSymbol())
        if organisms[newN][newM].IfDeadly():
            if self.IfImmortal(world):
                world.AddComment(6, organisms[newN][newM].GetSymbol())
                self.Move(organisms, newN, newM, n, m)
            else:
                world.AddComment(4, organisms[n][m].GetSymbol(), organisms[newN][newM].GetSymbol())
                organisms[newN][newM].Unalive()
                self.Unalive()
        elif organisms[newN][newM].IfPoisonous():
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



