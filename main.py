import logging
import random

import pygame

logger = logging.getLogger(__name__)

BACKGROUND_COLOR = (96, 129, 240)
PADDLE_WIDTH = 20
PADDLE_HEIGTH = 100
PADDLE_SPEED = 500
BALL_SPEED = 200
BALL_RADIUS = 10


def draw_paddle(screen, pos):
    pygame.draw.rect(
        screen,
        "white",
        (
            pos.x - PADDLE_HEIGTH / 2,
            pos.y + PADDLE_HEIGTH / 2,
            PADDLE_WIDTH,
            PADDLE_HEIGTH,
        ),
    )


def main():
    logging.basicConfig(
        level=logging.DEBUG, format="%(asctime)s - %(levelname)s - %(message)s"
    )

    # pygame setup
    logger.info("Initializing pygame")
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    dt = 0

    computer_score = 0
    player_score = 0

    pygame.display.set_caption("PyPong")
    pygame.display.set_icon(pygame.image.load("assets/logo.png"))

    # initial positions
    player_pos = pygame.Vector2(
        screen.get_width() * 0.1, screen.get_height() * 0.5 - PADDLE_HEIGTH
    )
    computer_pos = pygame.Vector2(
        screen.get_width() - player_pos.x + 80,
        screen.get_height() * 0.5 - PADDLE_HEIGTH,
    )
    ball_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
    ball_velocity = pygame.Vector2()

    kick_off = True

    # game loop
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                logger.info("Quitting game")
                running = False

        screen.fill(BACKGROUND_COLOR)

        # player paddle
        draw_paddle(screen, player_pos)

        # computer paddle
        draw_paddle(screen, computer_pos)

        # ball
        pygame.draw.circle(screen, "white", ball_pos, BALL_RADIUS)
        if kick_off:
            ball_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
            # start moving the ball into random direction
            ball_velocity = (
                pygame.Vector2(
                    random.choice([-1, 1]), random.choice([-1, 1])
                ).normalize()
                * BALL_SPEED
            )
            kick_off = False

        ball_pos += ball_velocity * dt

        # ball collision detection
        if ball_pos.y - BALL_RADIUS <= 0:
            ball_pos.y = BALL_RADIUS
            ball_velocity.y *= -1
        elif ball_pos.y + BALL_RADIUS >= screen.get_height():
            ball_pos.y = screen.get_height() - BALL_RADIUS
            ball_velocity.y *= -1

        if ball_pos.x - BALL_RADIUS <= 0:
            computer_score += 1
            logger.info(
                f"Computer scored! New Score (PLAYER/CPU): {player_score}/{computer_score}"
            )
            kick_off = True
        elif ball_pos.x + BALL_RADIUS >= screen.get_width():
            player_score += 1
            logger.info(
                f"Player scored! New Score (PLAYER/CPU): {player_score}/{computer_score}"
            )
            kick_off = True

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            player_pos.y -= PADDLE_SPEED * dt
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            player_pos.y += PADDLE_SPEED * dt

        player_pos.y = max(-PADDLE_HEIGTH / 2, player_pos.y)
        player_pos.y = min(
            screen.get_height() - PADDLE_HEIGTH - PADDLE_HEIGTH / 2, player_pos.y
        )

        # flip() the display to put your work on screen
        pygame.display.flip()

        # limits FPS to 60
        # dt is delta time in seconds since last frame, used for framerate-
        # independent physics.
        dt = clock.tick(60) / 1000

    pygame.quit()


if __name__ == "__main__":
    main()
