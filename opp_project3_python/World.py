import os
import pygame
from Antelope import Antelope
from Fox import Fox
from Human import Human
from Sheep import Sheep
from CyberSheep import CyberSheep
from Turtle import Turtle
from Wolf import Wolf
from Belladonna import Belladonna
from Grass import Grass
from Guarana import Guarana
from SosnowskysHogweed import SosnowskysHogweed
from SowThistle import SowThistle
from Comment import Comment

GRID_COLOR = (0, 0, 0)
BACKGROUND_COLOR = (255, 255, 255)
TEXT_COLOR = (0, 0, 0)
ACTIVE_COLOR = (255, 0, 0)
CELL_SIZE = 40
FONT_SIZE = 20

class World:

    def __init__(self, n, m, organisms):
        self.n = n
        self.m = m
        self.organisms = organisms
        self.comment = Comment()
        self.day = 0
        self.abilityActive = 0
        self.abilityCooldown = 0
        self.organismsCount = 0
        self.move = -1
        self.humansPosition = [0, 0]
        self.queue = [[0] * (n * m) for _ in range(2)]

    def GetNSize(self):
        return self.n

    def GetMSize(self):
        return self.m

    def DrawWorld(self, display, chosen=None):
        display.fill(BACKGROUND_COLOR)
        font = pygame.font.Font(None, FONT_SIZE)
        day_surface = font.render(f"DAY {self.day}", True, TEXT_COLOR)
        display.blit(day_surface, (20, 60))
        info_surface = font.render(f"n - next round, e - exit game, s - save game, l - load saved game, a - activate ability", True, TEXT_COLOR)
        display.blit(info_surface, (20, 10))
        if self.abilityActive > 0 and self.abilityCooldown == 0:
            immortality_surface = font.render(f"Ability active, round {self.abilityActive}", True, TEXT_COLOR)
            display.blit(immortality_surface, (20, 40))
        elif self.abilityCooldown > 0 and self.abilityActive == 0:
            immortality_surface = font.render(f"loading ability, round {self.abilityActive}", True, TEXT_COLOR)
            display.blit(immortality_surface, (20, 40))

        rows = len(self.organisms)
        cols = len(self.organisms[0])

        for i in range(rows):
            for j in range(cols):
                x = j * CELL_SIZE + 20
                y = i * CELL_SIZE + 80
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(display, GRID_COLOR, rect, 1)

                organism = self.organisms[i][j]
                if organism.IfAlive():
                    symbol = organism.GetSymbol()
                else:
                    symbol = ' '

                if chosen and (i, j) == chosen:
                    pygame.draw.rect(display, ACTIVE_COLOR, rect, 2)

                text_surface = font.render(symbol, True, TEXT_COLOR)
                text_rect = text_surface.get_rect(center=rect.center)
                display.blit(text_surface, text_rect)
        pygame.display.flip()


    def Spawn(self, n, m, display):
        if self.organisms[n][m].IfAlive():
            print("Place not available")
            return 

        self.DrawWorld(display, (n, m))
        font = pygame.font.Font(None, FONT_SIZE)
        marginY = 80      
        info_surface = font.render(f"choose to spawn:", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"0: Turtle", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"1: Wolf", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"2: Sheep", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"3: Antelope", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"4: Fox", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"5: Belladonna", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"6: Grass", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"7: Guarana", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"8: SosnowskysHogweed", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"9: SowThistle", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        marginY += 25
        info_surface = font.render(f"c: CyberSheep", True, TEXT_COLOR)
        display.blit(info_surface, (self.m * 40 + 25, marginY))
        pygame.display.flip()
        entity = -1
        choice = False
        while not choice:
            for event in pygame.event.get():
                    if event.type == pygame.QUIT: 
                        pygame.quit() 
                    if event.type == pygame.KEYDOWN:
                        choice = True
                        if event.key == pygame.K_0:
                            entity = 0
                        elif event.key == pygame.K_1:
                            entity = 1
                        elif event.key == pygame.K_2:
                            entity = 2
                        elif event.key == pygame.K_3:
                            entity = 3
                        elif event.key == pygame.K_4:
                            entity = 4
                        elif event.key == pygame.K_5:
                            entity = 5
                        elif event.key == pygame.K_6:
                            entity = 6
                        elif event.key == pygame.K_7:
                            entity = 7
                        elif event.key == pygame.K_8:
                            entity = 8   
                        elif event.key == pygame.K_9:
                            entity = 9 
                        elif event.key == pygame.K_c:
                            entity = 10 
        organisms_map = {
            0: Turtle(),
            1: Wolf(),
            2: Sheep(),
            3: Antelope(),
            4: Fox(),
            5: Belladonna(),
            6: Grass(),
            7: Guarana(),
            8: SosnowskysHogweed(),
            9: SowThistle(),
            10: CyberSheep()
        }
        if entity >=0 and entity < 11:
            self.organisms[n][m] = organisms_map.get(entity)
        self.DrawWorld(display)

    def MakeTurn(self, display):
        self.day += 1
        self.DrawWorld(display)
        self.comment.ResetCommentCount()
        self.MakeQueue()

        for i in range(self.organismsCount):
            organism = self.organisms[self.queue[0][i]][self.queue[1][i]]
            organism.GetOlder()
            if organism.IfAlive() and not organism.IfMadeMove():
                organism.SetMoved(True)
                organism.Action(self.organisms, self.queue[0][i], self.queue[1][i], self)

        self.DrawWorld(display)
        self.comment.MakeComment(display, self.m * 40 + 25)

        if self.abilityCooldown == 5:
            self.abilityCooldown = 0

        if self.abilityActive == 5 or self.abilityCooldown > 0:
            self.abilityActive = 0
            self.abilityCooldown += 1

        if self.abilityActive > 0:
            self.abilityActive += 1

    def finalize(self):
        for i in range(self.n):
            for j in range(self.m):
                self.organisms[i][j] = None
        self.organisms = None
        self.queue[0] = None
        self.queue[1] = None
        
    def MakeQueue(self):
        self.organismsCount = 0
        for i in range(self.n):
            for j in range(self.m):
                if self.organisms[i][j] is None:
                    self.organisms[i][j] = Grass()
                    self.organisms[i][j].Unalive()
                if self.organisms[i][j] is not None and self.organisms[i][j].IfAlive():
                    self.queue[0][self.organismsCount] = i
                    self.queue[1][self.organismsCount] = j
                    self.organismsCount += 1
                    self.organisms[i][j].SetMoved(False)

        for i in range(self.organismsCount):
            for j in range(self.organismsCount - i - 1):
                if not self.organisms[self.queue[0][j]][self.queue[1][j]].InQueueBefore(
                    self.organisms[self.queue[0][j + 1]][self.queue[1][j + 1]].GetInitiative(),
                    self.organisms[self.queue[0][j]][self.queue[1][j]].GetAge()
                ):
                    temp_n = self.queue[0][j]
                    temp_m = self.queue[1][j]
                    self.queue[0][j] = self.queue[0][j + 1]
                    self.queue[1][j] = self.queue[1][j + 1]
                    self.queue[0][j + 1] = temp_n
                    self.queue[1][j + 1] = temp_m

    def ChangePositionInQueue(self, initial_n, initial_m, n, m):
        for i in range(self.organismsCount):
            if self.queue[0][i] == initial_n and self.queue[1][i] == initial_m:
                self.queue[0][i] = n
                self.queue[1][i] = m

    def PlaceAvailable(self, n, m):
        return 0 <= n < self.n and 0 <= m < self.m

    def Immortal(self):
        return 0 < self.abilityActive < 6

    def GetHumansPosition(self):
        return self.humansPosition

    def SetHumansPosition(self, n, m):
        self.humansPosition[0] = n
        self.humansPosition[1] = m

    def SetHumansMove(self, move):
        self.move = move

    def GetHumansMove(self, n, m):
        while self.move == -1:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: 
                    pygame.quit() 
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        if self.PlaceAvailable(n - 1, m):
                            self.move = 0
                        else:
                            print("choose Different move ")
                    elif event.key == pygame.K_DOWN:
                        if self.PlaceAvailable(n + 1, m):
                            self.move = 1
                        else:
                            print("choose Different move ")
                    elif event.key == pygame.K_RIGHT:
                        if self.PlaceAvailable(n, m + 1):
                            self.move = 3
                        else:
                            print("choose Different move ")
                    elif event.key == pygame.K_LEFT:
                        if self.PlaceAvailable(n, m - 1):
                            self.move = 2
                        else:
                            print("choose Different move ")
        return_move = self.move
        self.move = -1
        return return_move

    def AbilityState(self):
        if self.abilityActive == 0 and self.abilityCooldown == 0:
            return 0  # READY
        elif self.abilityActive > 0 and self.abilityCooldown == 0:
            return 1  # IN_USE
        else:
            return 2  # ON_WAIT

    def ActivateAbility(self):
        self.abilityActive = 1

    def AddComment(self, type_, org1, org2=None):
        if org2 is None:
            self.comment.AddComment(type_, org1)
        else:
            self.comment.AddComment(type_, org1, org2)
            
    def SaveToFile(self):
        with open("savedGame.txt", "w") as writer:
            writer.write(f"{self.n}\n")
            writer.write(f"{self.m}\n")
            writer.write(f"{self.day}\n")
            writer.write(f"{self.abilityActive}\n")
            writer.write(f"{self.abilityCooldown}\n")
            for i in range(self.n):
                for j in range(self.m):
                    if self.organisms[i][j] is not None and self.organisms[i][j].IfAlive():
                        writer.write(self.organisms[i][j].GetSymbol())
                    else:
                        writer.write('.')
                    writer.write("\n")
                    if self.organisms[i][j] is not None and self.organisms[i][j].IfAlive():
                        writer.write(f"{self.organisms[i][j].GetStrength()}\n")
                    else:
                        writer.write('0\n')
                    if self.organisms[i][j] is not None and self.organisms[i][j].IfAlive():
                        writer.write(f"{self.organisms[i][j].GetAge()}\n")
                    else:
                        writer.write('1\n')
                    if self.organisms[i][j] is None:
                        writer.write('0\n')
                    else:
                        writer.write(f"{1 if self.organisms[i][j].IfAlive() else 0}\n")

    def LoadFromFile(self):
        try:
            with open("savedGame.txt", "r") as reader:
                self.n = int(reader.readline())
                self.m = int(reader.readline())
                self.day = int(reader.readline())
                self.abilityActive = int(reader.readline())
                self.abilityCooldown = int(reader.readline())

                organismsN = [[None for _ in range(self.m)] for _ in range(self.n)]

                for i in range(self.n):
                    for j in range(self.m):
                        symbol = reader.readline().strip()
                        organismsN[i][j] = self.GetLoadedAnimal(symbol)
                        strength = int(reader.readline())
                        organismsN[i][j].SetStrength(strength)
                        age = int(reader.readline())
                        organismsN[i][j].SetAge(age)
                        alive = int(reader.readline()) == 1
                        if not alive:
                            organismsN[i][j].Unalive()

                self.queue[0] = [0] * (self.n * self.m)
                self.queue[1] = [0] * (self.n * self.m)
                self.organisms = organismsN
        except Exception as e:
            print("An error occurred while loading the game.")
            print(e)

    def GetLoadedAnimal(self, symbol):
        if symbol == '&':
            return Human()
        elif symbol == '#':
            return Wolf()
        elif symbol == '@':
            return Sheep()
        elif symbol == '%':
            return Fox()
        elif symbol == '!':
            return Antelope()
        elif symbol == ']':
            return Turtle()
        elif symbol == '.':
            return Grass()
        elif symbol == '^':
            return SowThistle()
        elif symbol == '*':
            return Guarana()
        elif symbol == 'B':
            return Belladonna()
        elif symbol == 'S':
            return SosnowskysHogweed()
        else:
            return Grass()