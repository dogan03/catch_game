import pygame

from game.settings import WHITE, WIDTH


class HUD:
    def __init__(self):
        self.font = pygame.font.SysFont(None, 36)

    def draw(self, screen, score, lives):
        screen.blit(self.font.render(f"Score: {score}", True, WHITE), (10, 10))
        screen.blit(self.font.render(f"Lives: {lives}", True, WHITE), (WIDTH - 120, 10))

    def draw_game_over(self, screen, score, width, height):
        msg = self.font.render(f"Game Over — Score: {score}", True, WHITE)
        screen.blit(msg, (width // 2 - msg.get_width() // 2, height // 2))
