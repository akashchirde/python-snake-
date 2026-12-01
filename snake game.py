
import pygame
from pygame.locals import *
import random

pygame.init()

# Colors
red = (255, 0, 0)
blue = (51, 153, 255)
grey = (192, 192, 192)
green = (51, 102, 0)
white = (255, 255, 255)

# Window settings
window_width = 600
window_height = 400

window = pygame.display.set_mode(
    (window_width, window_height)
)
pygame.display.set_caption("Snake Game")

# Snake settings
snake = 10
snake_speed = 15

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("calibri", 26)
score_font = pygame.font.SysFont("comicsansms", 30)


# Display score
def Your_score(score):
    number = score_font.render(
        "Score: " + str(score), True, red
    )
    window.blit(number, (0, 0))


# Display message
def message(msg, color):
    msg = font.render(msg, True, color)
    window.blit(
        msg,
        (window_width // 10, window_height // 3)
    )


# Draw snake
def game_snake(snake_list):
    for x in snake_list:
        pygame.draw.rect(
            window, green,
            [x[0], x[1], snake, snake]
        )


# Main game
def game_loop():

    game_over = False
    game_close = False

    x1 = window_width // 2
    y1 = window_height // 2

    x1_change = 0
    y1_change = 0

    snake_list = []
    snake_length = 1

    foodx = random.randrange(
        0, window_width - snake, snake
    )
    foody = random.randrange(
        0, window_height - snake, snake
    )

    while not game_over:

        # Game over screen
        while game_close:
            window.fill(grey)

            message(
                "You lost! Press P to play again or Q to quit",
                red
            )
            Your_score(snake_length - 1)

            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False

                    if event.key == pygame.K_p:
                        game_loop()
                        return

        # Keyboard controls
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    x1_change = -snake
                    y1_change = 0

                elif event.key == pygame.K_RIGHT:
                    x1_change = snake
                    y1_change = 0

                elif event.key == pygame.K_UP:
                    y1_change = -snake
                    x1_change = 0

                elif event.key == pygame.K_DOWN:
                    y1_change = snake
                    x1_change = 0

        # Move snake
        x1 += x1_change
        y1 += y1_change

        # Wall collision
        if (
            x1 < 0 or x1 >= window_width
            or y1 < 0 or y1 >= window_height
        ):
            game_close = True

        window.fill(grey)

        # Draw food
        pygame.draw.rect(
            window, red,
            [foodx, foody, snake, snake]
        )

        # Update snake body
        snake_head = [x1, y1]
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        # Self collision
        for part in snake_list[:-1]:
            if part == snake_head:
                game_close = True

        # Draw snake and score
        game_snake(snake_list)
        Your_score(snake_length - 1)

        pygame.display.update()

        # Eat food
        if x1 == foodx and y1 == foody:

            foodx = random.randrange(
                0, window_width - snake, snake
            )
            foody = random.randrange(
                0, window_height - snake, snake
            )

            snake_length += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()


game_loop()
