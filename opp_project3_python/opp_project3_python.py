from Organism import Organism
from World import World
from Comment import Comment
from Interface import Interface
import pygame

def main():
    n = int(input("Give first size of the board: "))
    m = int(input("Give second size of the board: "))
    pygame.init()
    display = pygame.display.set_mode((400 + 50 * m, 50 + 50 * n))
    pygame.display.set_caption("Hanna Burdziej, s197971 - world simulator")
    organisms = [[Organism() for _ in range(m)] for _ in range(n)]
    world = World(n, m, organisms)
    inter = Interface(world, organisms, n, m)
    world.DrawWorld(display)
    while not inter.GetUsersChoice(display):
        world.MakeTurn(display)

if __name__ == "__main__":
    main()