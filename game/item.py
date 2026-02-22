import random

import pygame

from game.settings import ITEM_SIZE, RED, WIDTH


class Item:
    def __init__(self):
        x = random.randint(ITEM_SIZE, WIDTH - ITEM_SIZE)
        self.rect = pygame.Rect(x, -ITEM_SIZE * 2, ITEM_SIZE * 2, ITEM_SIZE * 2)

    def update(self, speed):
        self.rect.y += speed

    def is_off_screen(self, height):
        return self.rect.top > height

    def draw(self, screen):
        pygame.draw.ellipse(screen, RED, self.rect)
