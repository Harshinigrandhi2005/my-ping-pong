import pygame
import random
import math

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = float(x)
        self.y = float(y)
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = float(random.choice([-5, 5]))
        self.velocity_y = float(random.choice([-3, 3]))

    def move(self):
        """Move ball with sub-steps to prevent tunneling through walls."""
        dx = self.velocity_x
        dy = self.velocity_y

        max_step = 4.0  # pixels per sub-step
        steps = max(1, int(math.ceil(max(abs(dx), abs(dy)) / max_step)))

        for _ in range(steps):
            self.x += dx / steps
            self.y += dy / steps

            # bounce off top/bottom
            if self.y <= 0 or self.y + self.height >= self.screen_height:
                self.velocity_y *= -1
                self.y = max(0, min(self.y, self.screen_height - self.height))

    def check_collision(self, player, ai):
        """Check collision with paddles using sub-steps."""
        rect = self.rect()

        if rect.colliderect(player.rect()):
            self.velocity_x = abs(self.velocity_x)  # bounce right
            self.x = player.rect().right  # prevent sticking

        elif rect.colliderect(ai.rect()):
            self.velocity_x = -abs(self.velocity_x)  # bounce left
            self.x = ai.rect().left - self.width  # prevent sticking

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = float(random.choice([-3, 3]))

    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)
