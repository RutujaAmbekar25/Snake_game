import pygame
import random

# Initialize pygame
pygame.init()

# Screen size
width = 600
height = 400

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)
gray = (200, 200, 200)   # grid lines color

# Create screen
dis = pygame.display.set_mode((width, height))
pygame.display.set_caption('Snake Game in Python 🐍')

# Clock
clock = pygame.time.Clock()

snake_block = 20   # make it bigger so it aligns with grid
snake_speed = 10

font = pygame.font.SysFont("bahnschrift", 25)

def message(msg, color, x, y):
    mesg = font.render(msg, True, color)
    dis.blit(mesg, [x, y])

def draw_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, black, [x[0], x[1], snake_block, snake_block])

def show_score(score):
    value = font.render("Score: " + str(score), True, white)
    dis.blit(value, [10, 10])

def draw_grid():
    # vertical lines
    for x in range(0, width, snake_block):
        pygame.draw.line(dis, gray, (x, 0), (x, height))
    # horizontal lines
    for y in range(0, height, snake_block):
        pygame.draw.line(dis, gray, (0, y), (width, y))

def gameLoop():
    game_over = False
    game_close = False

    x1 = width / 2
    y1 = height / 2

    x1_change = 0
    y1_change = 0

    snake_list = []
    length_of_snake = 1

    foodx = round(random.randrange(0, width - snake_block) / snake_block) * snake_block
    foody = round(random.randrange(0, height - snake_block) / snake_block) * snake_block

    while not game_over:

        while game_close == True:
            dis.fill(blue)
            draw_grid()
            message("You Lost! Press Q-Quit or C-Play Again", red, 100, height / 3)
            final_score = length_of_snake - 1
            message("Your Score: " + str(final_score), white, 200, height / 2)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = snake_block
                    x1_change = 0

        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change
        dis.fill(blue)
        draw_grid()  # draw block-like grid

        # Draw food
        pygame.draw.rect(dis, green, [foodx, foody, snake_block, snake_block])

        # Update snake body
        snake_head = [x1, y1]
        snake_list.append(snake_head)
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        # Snake collision with itself
        for x in snake_list[:-1]:
            if x == snake_head:
                game_close = True

        draw_snake(snake_block, snake_list)
        show_score(length_of_snake - 1)

        pygame.display.update()

        # Snake eats food
        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, width - snake_block) / snake_block) * snake_block
            foody = round(random.randrange(0, height - snake_block) / snake_block) * snake_block
            length_of_snake += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

gameLoop()
