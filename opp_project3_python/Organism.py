import random

class Organism:
    def __init__(self, strength=0, initiative=0, age=1):
        self.alive = True if strength or initiative else False
        self.strength = strength
        self.initiative = initiative
        self.age = age
        self.madeMove = False
        self.canRunAway = False
        self.canReflectAttack = False
        self.symbol = 'o'
        self.ifAnimal = False
        self.givesStrength = False
        self.deadly = False
        self.poisonous = False
        self.rand = random.Random()

    def Action(self, organisms, n, m, world):
        pass

    def GetSymbol(self):
        return self.symbol

    def GetStrength(self):
        return self.strength

    def GetInitiative(self):
        return self.initiative

    def GetAge(self):
        return self.age

    def IfAlive(self):
        return self.alive

    def InQueueBefore(self, initiative, age):
        if self.initiative > initiative:
            return True
        elif self.initiative == initiative and self.age > age:
            return True
        return False

    def SetStrength(self, strength):
        self.strength = strength

    def SetInitiative(self, initiative):
        self.initiative = initiative

    def GetOlder(self):
        self.age += 1

    def SetMoved(self, move):
        self.madeMove = move

    def IfMadeMove(self):
        return self.madeMove

    def IfAnimal(self):
        return self.ifAnimal

    def Unalive(self):
        self.alive = False

    def CheckPositionforLive(self, n, m, organisms):
        if organisms[n][m] is None:
            return False
        return organisms[n][m].IfAlive()

    def AddStrength(self, toAdd):
        self.strength += toAdd

    def MovePlace(self, n, m, move):
        if move == 0:
            n[0] -= 1
        elif move == 1:
            n[0] += 1
        elif move == 2:
            m[0] -= 1
        elif move == 3:
            m[0] += 1

    def GetMove(self, n, m, steps, world):
        move = self.rand.randint(0, 3)
        newNM = [n, m]
        if move == 0:
            newNM[0] = n - steps
        elif move == 1:
            newNM[0] = n + steps
        elif move == 2:
            newNM[1] = m - steps
        elif move == 3:
            newNM[1] = m + steps
        if world.PlaceAvailable(newNM[0], newNM[1]):
            n, m = newNM
        else:
            move = self.GetMove(n, m, 1, world)
        return move

    def GetMoveForEmptyPlace(self, n, m, organisms, world):
        movesPossible = 0
        move = [0, 0, 0, 0]
        if world.PlaceAvailable(n - 1, m) and not self.CheckPositionforLive(n - 1, m, organisms):
            move[movesPossible] = 0
            movesPossible += 1
        elif world.PlaceAvailable(n + 1, m) and not self.CheckPositionforLive(n + 1, m, organisms):
            move[movesPossible] = 1
            movesPossible += 1
        elif world.PlaceAvailable(n, m - 1) and not self.CheckPositionforLive(n, m - 1, organisms):
            move[movesPossible] = 2
            movesPossible += 1
        elif world.PlaceAvailable(n, m + 1) and not self.CheckPositionforLive(n, m + 1, organisms):
            move[movesPossible] = 3
            movesPossible += 1
        if movesPossible == 0:
            return -1
        moveChoice = move[self.rand.randint(0, movesPossible - 1)]
        return moveChoice

    def RunAway(self, n, m, organisms, world):
        newN = [n]
        newM = [m]
        move = self.GetMoveForEmptyPlace(newN[0], newM[0], organisms, world)
        self.MovePlace(newN, newM, move)
        world.ChangePositionInQueue(n, m, newN[0], newM[0])
        self.Move(organisms, newN[0], newM[0], n, m)

    def IfCanReflectAttack(self):
        return self.canReflectAttack

    def SetAge(self, age):
        self.age = age

    def Move(self, organisms, newN, newM, n, m):
        organisms[newN][newM].Unalive()
        temp = organisms[newN][newM]
        organisms[newN][newM] = self
        organisms[n][m] = temp

    def IfGivesStrength(self):
        return self.givesStrength

    def IfDeadly(self):
        return self.deadly

    def IfPoisonous(self):
        return self.poisonous

    def IfImmortal(self, world):
        return self.symbol == '&' and world.Immortal()

    def GetBaby(self):
        return None

    def IfCanRunAway(self):
        return self.canRunAway

