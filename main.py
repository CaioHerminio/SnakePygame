# Importing the pygame library and aliasing it as pg for easier reference
import pygame as pg
# Importing the randrange function to generate random positions
from random import randrange

# Setting the dimensions of the game window (600x600 pixels)
WINDOW = 600
# Size of each tile or block (used for snake and food)
TILE_SIZE = 30
# RANGE is used to determine the valid positions on the grid
# (start at half a tile, end at window - half a tile, with steps of TILE_SIZE)
RANGE = (TILE_SIZE // 2, WINDOW - TILE_SIZE // 2, TILE_SIZE)

# A lambda function to return a random valid position on the grid
get_random_position = lambda: [randrange(*RANGE), randrange(*RANGE)]

# Create a rectangle for the snake using pygame Rect
# It will be slightly smaller than the TILE_SIZE for visual spacing
snake = pg.rect.Rect([0, 0, TILE_SIZE - 2, TILE_SIZE - 2])
# Set the initial position of the snake to a random grid position
snake.center = get_random_position()

# Initial length of the snake
length = 1
# List to store each segment of the snake
segments = [snake.copy()]
# Direction of the snake's movement, initially stationary
snake_dir = (0, 0)

# Timing variables to control snake movement speed
time, time_step = 0, 110  # Snake moves every 110 milliseconds

# Create a rectangle for the food, same size as the snake
food = snake.copy()
# Place the food at a random grid position
food.center = get_random_position()

# Create the game window
screen = pg.display.set_mode([WINDOW] * 2)
# Clock object to control frame rate
clock = pg.time.Clock()

# Dictionary to restrict movement direction (prevents moving in the opposite direction)
# Initially, all directions are allowed
dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}

# Game loop - runs indefinitely
while True:
    # Handle all events (keyboard input, closing window)
    for event in pg.event.get():
        # If the window close button is clicked, exit the game
        if event.type == pg.QUIT:
            exit()
        # If a key is pressed
        if event.type == pg.KEYDOWN:
            # Move up if 'W' is pressed and allowed
            if event.key == pg.K_w and dirs[pg.K_w]:
                snake_dir = (0, -TILE_SIZE)
                # Prevent moving directly down
                dirs = {pg.K_w: 1, pg.K_s: 0, pg.K_a: 1, pg.K_d: 1}
            # Move down if 'S' is pressed and allowed
            elif event.key == pg.K_s and dirs[pg.K_s]:
                snake_dir = (0, TILE_SIZE)
                # Prevent moving directly up
                dirs = {pg.K_w: 0, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}
            # Move left if 'A' is pressed and allowed
            elif event.key == pg.K_a and dirs[pg.K_a]:
                snake_dir = (-TILE_SIZE, 0)
                # Prevent moving directly right
                dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 0}
            # Move right if 'D' is pressed and allowed
            elif event.key == pg.K_d and dirs[pg.K_d]:
                snake_dir = (TILE_SIZE, 0)
                # Prevent moving directly left
                dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 0, pg.K_d: 1}

    # Fill the screen with black color to erase previous frame
    screen.fill('black')

    # Check for collision with self (excluding the last segment to avoid false positives)
    self_eating = pg.Rect.collidelist(snake, segments[:-1]) != -1
    # Check for collisions with walls or self
    if (
        snake.left < 0 or snake.right > WINDOW or
        snake.top < 0 or snake.bottom > WINDOW or
        self_eating
    ):
        # Reset game if collision happens
        snake.center, food.center = get_random_position(), get_random_position()
        length, snake_dir = 1, (0, 0)
        segments = [snake.copy()]

    # Check if the snake has eaten the food
    if snake.center == food.center:
        food.center = get_random_position()  # Move food to new random location
        length += 1  # Increase snake length

    # Draw the food on the screen as a yellow rectangle
    pg.draw.rect(screen, 'yellow', food)

    # Draw each segment of the snake as a blue rectangle
    [pg.draw.rect(screen, 'blue', segment) for segment in segments]

    # Get the current time in milliseconds
    time_now = pg.time.get_ticks()
    # Only move the snake if enough time has passed
    if time_now - time > time_step:
        time = time_now  # Update the last move time
        snake.move_ip(snake_dir)  # Move the snake in its current direction
        segments.append(snake.copy())  # Add the new head position to the segment list
        segments = segments[-length:]  # Keep only the latest 'length' segments

    # Update the display to show changes
    pg.display.flip()
    # Cap the frame rate to 60 FPS
    clock.tick(60)
