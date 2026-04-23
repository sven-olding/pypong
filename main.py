import logging

import pygame

logger = logging.getLogger(__name__)

BACKGROUND_COLOR = (96, 129, 240)
PADDLE_WIDTH = 20
PADDLE_HEIGTH = 100
PADDLE_SPEED = 500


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

    pygame.display.set_caption("PyPong")
    pygame.display.set_icon(pygame.image.load("assets/logo.png"))

    player_pos = pygame.Vector2(
        screen.get_width() * 0.1, screen.get_height() * 0.5 - PADDLE_HEIGTH
    )
    computer_pos = pygame.Vector2(
        screen.get_width() - player_pos.x + 80,
        screen.get_height() * 0.5 - PADDLE_HEIGTH,
    )

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                logger.info("Quitting game")
                running = False

        screen.fill(BACKGROUND_COLOR)

        pygame.draw.rect(
            screen,
            "white",
            (
                player_pos.x - PADDLE_HEIGTH / 2,
                player_pos.y + PADDLE_HEIGTH / 2,
                PADDLE_WIDTH,
                PADDLE_HEIGTH,
            ),
        )
        pygame.draw.rect(
            screen,
            "white",
            (
                computer_pos.x - PADDLE_HEIGTH / 2,
                computer_pos.y + PADDLE_HEIGTH / 2,
                PADDLE_WIDTH,
                PADDLE_HEIGTH,
            ),
        )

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
