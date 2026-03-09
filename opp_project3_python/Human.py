from Animal import Animal

class Human(Animal):

    def __init__(self, strength=5, initiative=4, age=18):
        super().__init__(strength, initiative, age)
        self.symbol = '&'

    def Action(self, organisms, n, m, world):
        newN = [n]
        newM = [m]
        print("Waiting for human's move...")
        move = -1
        move = world.GetHumansMove(n, m)
        self.MovePlace(newN, newM, move)      
        if organisms[newN[0]][newM[0]] is not None and not self.CheckPositionforLive(newN[0], newM[0], organisms):
            self.Move(organisms, newN[0], newM[0], n, m)
        elif organisms[newN[0]][newM[0]].IfAnimal():
            self.Attack(n, m, newN[0], newM[0], organisms, world)
        else:
            self.Eat(n, m, newN[0], newM[0], organisms, world)

        world.SetHumansPosition(newN[0], newM[0])
