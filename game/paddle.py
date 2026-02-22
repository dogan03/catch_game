import pygame

from game.settings import (
    BLUE,
    PADDLE_HEIGHT,
    PADDLE_SPEED,
    PADDLE_WIDTH,
    PADDLE_Y,
    WIDTH,
)


class Paddle:
    def __init__(self):
        self.rect = pygame.Rect(
            WIDTH // 2 - PADDLE_WIDTH // 2, PADDLE_Y, PADDLE_WIDTH, PADDLE_HEIGHT
        )

    def move(self, direction):
        if direction == -1 and self.rect.left > 0:
            self.rect.x -= PADDLE_SPEED
        if direction == 1 and self.rect.right < WIDTH:
            self.rect.x += PADDLE_SPEED

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.move(-1)
        if keys[pygame.K_RIGHT]:
            self.move(1)

    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)
