import pygame

from game.loop import GameLoop
from game.settings import HEIGHT, WIDTH

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch")
clock = pygame.time.Clock()

GameLoop(screen, clock).run()
