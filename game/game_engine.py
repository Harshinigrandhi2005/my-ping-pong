import pygame
from .paddle import Paddle
from .ball import Ball

# Game Engine

WHITE = (255, 255, 255)

import pygame

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.player = Paddle(30, height // 2 - 60)
        self.ai = Paddle(width - 50, height // 2 - 60)
        self.ball = Ball(width // 2, height // 2)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 36)

        self.WINNING_SCORE = 5
        self.winner = None   # "Player" or "AI"


    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        if self.winner:  # Stop game logic once game is over
            return

        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()

        # Check for winner
        if self.player_score >= self.WINNING_SCORE:
            self.winner = "Player"
        elif self.ai_score >= self.WINNING_SCORE:
            self.winner = "AI"

        self.ai.auto_track(self.ball, self.height)


    def render(self, screen):
    # Draw scores
        player_text = self.font.render(str(self.player_score), True, (255, 255, 255))
        ai_text = self.font.render(str(self.ai_score), True, (255, 255, 255))
        screen.blit(player_text, (50, 20))
        screen.blit(ai_text, (self.width - 80, 20))

        # Draw paddles & ball
        self.player.draw(screen)
        self.ai.draw(screen)
        self.ball.draw(screen)

        # Draw winner if game is over
        if self.winner:
            msg = f"{self.winner} Wins!"
            text = self.font.render(msg, True, (255, 0, 0))
            screen.blit(text, (self.width // 2 - text.get_width() // 2,
                            self.height // 2 - text.get_height() // 2))

