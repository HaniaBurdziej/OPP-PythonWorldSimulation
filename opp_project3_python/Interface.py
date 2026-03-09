import random
import pygame
from Antelope import Antelope
from Fox import Fox
from Human import Human
from Sheep import Sheep
from Turtle import Turtle
from Wolf import Wolf
from Belladonna import Belladonna
from Grass import Grass
from Guarana import Guarana
from SosnowskysHogweed import SosnowskysHogweed
from SowThistle import SowThistle
from CyberSheep import CyberSheep

class Interface:
    def __init__(self, world, organisms, n, m):
        self.world = world
        self.n = n
        self.m = m

        for i in range(n):
            for j in range(m):
                ent = Grass()
                ent.Unalive()
                organisms[i][j] = ent

        self.SetGame(organisms)

    def GetUsersChoice(self, display):
        choice = False
        end = False
        while not choice:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: 
                    pygame.quit() 
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_n:
                        choice = True
                    elif event.key == pygame.K_e:
                        choice = True
                        end =True
                        pygame.quit()
                        exit()
                    elif event.key == pygame.K_s:
                        self.world.SaveToFile()
                        print("world saved")
                        choice = True
                    elif event.key == pygame.K_l:
                        print("game will be loaded from the file")
                        self.world.LoadFromFile()
                        choice = True
                    elif event.key == pygame.K_a:
                        if self.world.AbilityState() == 0:
                            self.world.ActivateAbility()
                            print("ability activated")
                    else:
                        print("option not available")
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse = pygame.mouse.get_pos()
                    if mouse[0] > 20 and mouse[0] < 20 + self.world.GetMSize() * 40 and mouse[1] > 80 and mouse[1] < 80 + self.world.GetNSize() * 40:
                        n = int((mouse[1] - 80)/40)
                        m = int((mouse[0] - 20)/40)
                        self.world.Spawn(n, m, display)               
        return end

    def SetChoice(self, choice):
        self.choice = choice

    def GetPlaceToSpawn(self, organisms):
        spawn_n = random.randint(0, self.n - 1)
        spawn_m = random.randint(0, self.m - 1)

        if not self.world.PlaceAvailable(spawn_n, spawn_m) or organisms[spawn_n][spawn_m].IfAlive():
            return self.GetPlaceToSpawn(organisms)
        else:
            return [spawn_n, spawn_m]

    def SetGame(self, organisms):
        spawn_place = self.GetPlaceToSpawn(organisms)
        human = Human()
        organisms[spawn_place[0]][spawn_place[1]] = human
        self.world.SetHumansPosition(spawn_place[0], spawn_place[1])
        spawn_place = self.GetPlaceToSpawn(organisms)
        organisms[spawn_place[0]][spawn_place[1]] = CyberSheep()
        for _ in range(3):
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Wolf()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Sheep()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Fox()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Antelope()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Turtle()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Grass()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = SowThistle()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Guarana()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = Belladonna()
            spawn_place = self.GetPlaceToSpawn(organisms)
            organisms[spawn_place[0]][spawn_place[1]] = SosnowskysHogweed()
