import sys

import pygame

from game.hud import HUD
from game.item import Item
from game.paddle import Paddle
from game.settings import (
    BLACK,
    FPS,
    HEIGHT,
    ITEM_SPEED_INCREMENT,
    ITEM_SPEED_INIT,
    LIVES,
    SPAWN_INTERVAL_INIT,
    SPAWN_INTERVAL_MIN,
    WIDTH,
)


class GameLoop:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.hud = HUD()
        self.reset()

    def reset(self):
        self.paddle = Paddle()
        self.items = [Item()]
        self.score = 0
        self.lives = LIVES
        self.item_speed = ITEM_SPEED_INIT
        self.spawn_timer = 0
        self.spawn_interval = SPAWN_INTERVAL_INIT

    def run(self):
        while True:
            self.clock.tick(FPS)
            self._handle_events()
            self._update()
            self._draw()

            if self.lives <= 0:
                self._game_over()
                self.reset()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

    def _update(self):
        self.paddle.handle_input()
        self.item_speed += ITEM_SPEED_INCREMENT

        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.items.append(Item())
            self.spawn_timer = 0
            self.spawn_interval = max(SPAWN_INTERVAL_MIN, self.spawn_interval - 1)

        for item in self.items[:]:
            item.update(self.item_speed)
            if item.rect.colliderect(self.paddle.rect):
                self.score += 1
                self.items.remove(item)
                self.items.append(Item())
            elif item.is_off_screen(HEIGHT):
                self.lives -= 1
                self.items.remove(item)
                self.items.append(Item())

    def _draw(self):
        self.screen.fill(BLACK)
        self.paddle.draw(self.screen)
        for item in self.items:
            item.draw(self.screen)
        self.hud.draw(self.screen, self.score, self.lives)
        pygame.display.flip()

    def _game_over(self):
        self.screen.fill(BLACK)
        self.hud.draw_game_over(self.screen, self.score, WIDTH, HEIGHT)
        pygame.display.flip()
        pygame.time.wait(3000)
