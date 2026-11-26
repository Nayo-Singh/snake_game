import pygame
from Background import (
    screen, 
    width, 
    height, 
    block, 
    border, 
    draw_background
)
from collision import is_game_over
from game_over_menu import draw_game_over
from fruit import spawn_fruit, draw_fruit
pygame.init()

# Snake settings
snake = [(7,7), (6,7), (5,7)]  # Initial snake position
direction = (1, 0)  # Initial direction: moving right
next_direction = direction  # Direction chosen by player

# Create the first fruit
fruit = spawn_fruit(snake, width, height, block)

snake_color = (250, 50, 50)
head_color = (128, 0, 0) 
eye_color = (255, 255, 255)


MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 150)  # Move snake every 150 milliseconds
import pygame
from Background import (
    screen, 
    width, 
    height, 
    block, 
    border, 
    draw_background
)
from collision import is_game_over
from game_over_menu import draw_game_over
from fruit import spawn_fruit, draw_fruit
pygame.init()

# Snake settings
snake = [(7,7), (6,7), (5,7)]  # Initial snake position
direction = (1, 0)  # Initial direction: moving right
next_direction = direction  # Direction chosen by player

# Create the first fruit
fruit = spawn_fruit(snake, width, height, block)

snake_color = (250, 50, 50)
head_color = (128, 0, 0) 
eye_color = (255, 255, 255)


MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 150)  # Move snake every 150 milliseconds

def draw_heart(surface, x, y, size, color):
    r = size // 2

    pygame.draw.circle(surface, color, (x - r, y - r), r)
    pygame.draw.circle(surface, color, (x + r, y - r), r)

    points = [(x - size, y - r),(x + size, y - r),(x, y + size)]
    pygame.draw.polygon(surface, color, points)

def draw_snake():
    for segment in snake[1:]:
        x, y = segment
        rect = pygame.Rect(x * block + border, y * block + border, block, block)
        pygame.draw.rect(screen, snake_color, rect, border_radius=2)  # Rounded corners for snake segments

    # Draw the head
    head_x, head_y = snake[0]
    center_x = head_x * block + border + block // 2
    center_y = head_y * block + border + block // 2
    draw_heart(screen, center_x, center_y, block // 2, head_color)
    
    
    # Draw eyes on the head
    eye_radius = 4
    eye_offset = 5
    
    # Eye positions based on the direction of movement
    center_x = head_x * block + border + block // 2
    center_y = head_y * block + border + block // 2
    
    if direction == (1, 0):  # Moving right
        left_eye = (center_x + eye_offset, center_y - eye_offset)
        right_eye = (center_x + eye_offset, center_y + eye_offset)
    elif direction == (-1, 0):  # Moving left
        left_eye = (center_x - eye_offset, center_y - eye_offset)
        right_eye = (center_x - eye_offset, center_y + eye_offset)
    elif direction == (0, 1):  # Moving down
        left_eye = (center_x - eye_offset, center_y + eye_offset)
        right_eye = (center_x + eye_offset, center_y + eye_offset)
    else:  # Moving up
        left_eye = (center_x - eye_offset, center_y - eye_offset)
        right_eye = (center_x + eye_offset, center_y - eye_offset)
    
    pygame.draw.circle(screen, eye_color, left_eye, eye_radius)
    pygame.draw.circle(screen, eye_color, right_eye, eye_radius)



def move_snake():
    global snake, direction, next_direction, fruit

    direction = next_direction
    head_x, head_y = snake[0]

    new_head = (
        head_x + direction[0],
        head_y + direction[1]
    )

    snake.insert(0, new_head)

    if new_head == fruit:
        fruit = spawn_fruit(snake, width, height, block)
    else:
        snake.pop()

def handle_keys(event):
    global next_direction
    
    """ 
    Prevent the snake from reversing, and turning
    the snake based on the arrow key.  
    """
    if event.key == pygame.K_UP and direction != (0, 1): 
    # Neg y changes to up direction, only when the snake is not moving down
        next_direction = (0, -1)
    elif event.key == pygame.K_DOWN and direction != (0, -1):
    # Pos y changes to down direction, only when the snake is not moving up
        next_direction = (0, 1)
    elif event.key == pygame.K_LEFT and direction != (1, 0):
    # Neg x changes to left direction, only when the snake is not moving right
        next_direction = (-1, 0)
    elif event.key == pygame.K_RIGHT and direction != (-1, 0):
    # Pos x changes to right direction, only when the snake is not moving left
        next_direction = (1, 0)

game_over = False
running = True
try_again_button = None
quit_button = None

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        elif game_over:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if try_again_button is not None and try_again_button.collidepoint(event.pos):
                    snake = [(7,7), (6,7), (5,7)]
                    direction = (1, 0)
                    next_direction = direction
                     # Create a new fruit
                    fruit = spawn_fruit(snake, width, height, block)
                    game_over = False
                    pygame.event.clear(MOVE_EVENT)
                    pygame.time.set_timer(MOVE_EVENT, 150)
                    break
                elif quit_button is not None and quit_button.collidepoint(event.pos):
                    running = False
                    break
        elif event.type == pygame.KEYDOWN:
            handle_keys(event)
        elif event.type == MOVE_EVENT and not game_over:
            move_snake()
            game_over = is_game_over(snake, width, height, block)
            if game_over:
                pygame.time.set_timer(MOVE_EVENT, 0)

    draw_background()
    draw_fruit(screen, fruit, block, border)
    draw_snake()
   
    if game_over:
        try_again_button, quit_button = draw_game_over(screen)
    pygame.display.update()

pygame.quit()

def draw_snake():
    for segment in snake[1:]:
        x, y = segment
        rect = pygame.Rect(x * block + border, y * block + border, block, block)
        pygame.draw.rect(screen, snake_color, rect, border_radius=2)  # Rounded corners for snake segments

    # Draw the head
    head_x, head_y = snake[0]
    head_rect = pygame.Rect(head_x * block + border, head_y * block + border, block, block)
    pygame.draw.rect(screen, head_color, head_rect, border_radius=5)  # The head has a slightly larger border radius for distinction
    
    # Draw eyes on the head
    eye_radius = 4
    eye_offset = 5
    
    # Eye positions based on the direction of movement
    center_x = head_rect.centerx
    center_y = head_rect.centery
    
    if direction == (1, 0):  # Moving right
        left_eye = (center_x + eye_offset, center_y - eye_offset)
        right_eye = (center_x + eye_offset, center_y + eye_offset)
    elif direction == (-1, 0):  # Moving left
        left_eye = (center_x - eye_offset, center_y - eye_offset)
        right_eye = (center_x - eye_offset, center_y + eye_offset)
    elif direction == (0, 1):  # Moving down
        left_eye = (center_x - eye_offset, center_y + eye_offset)
        right_eye = (center_x + eye_offset, center_y + eye_offset)
    else:  # Moving up
        left_eye = (center_x - eye_offset, center_y - eye_offset)
        right_eye = (center_x + eye_offset, center_y - eye_offset)
    
    pygame.draw.circle(screen, eye_color, left_eye, eye_radius)
    pygame.draw.circle(screen, eye_color, right_eye, eye_radius)



def move_snake():
    global snake, direction, next_direction, fruit

    direction = next_direction
    head_x, head_y = snake[0]

    new_head = (
        head_x + direction[0],
        head_y + direction[1]
    )

    snake.insert(0, new_head)

    if new_head == fruit:
        fruit = spawn_fruit(snake, width, height, block)
    else:
        snake.pop()

def handle_keys(event):
    global next_direction
    
    """ 
    Prevent the snake from reversing, and turning
    the snake based on the arrow key.  
    """
    if event.key == pygame.K_UP and direction != (0, 1): 
    # Neg y changes to up direction, only when the snake is not moving down
        next_direction = (0, -1)
    elif event.key == pygame.K_DOWN and direction != (0, -1):
    # Pos y changes to down direction, only when the snake is not moving up
        next_direction = (0, 1)
    elif event.key == pygame.K_LEFT and direction != (1, 0):
    # Neg x changes to left direction, only when the snake is not moving right
        next_direction = (-1, 0)
    elif event.key == pygame.K_RIGHT and direction != (-1, 0):
    # Pos x changes to right direction, only when the snake is not moving left
        next_direction = (1, 0)

game_over = False
running = True
try_again_button = None
quit_button = None
def play_game():
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
            elif game_over:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if try_again_button is not None and try_again_button.collidepoint(event.pos):
                        snake = [(7,7), (6,7), (5,7)]
                        direction = (1, 0)
                        next_direction = direction
                         # Create a new fruit
                        fruit = spawn_fruit(snake, width, height, block)
                        game_over = False
                        pygame.event.clear(MOVE_EVENT)
                        pygame.time.set_timer(MOVE_EVENT, 150)
                        break
                    elif quit_button is not None and quit_button.collidepoint(event.pos):
                        running = False
                        break
            elif event.type == pygame.KEYDOWN:
                handle_keys(event)
            elif event.type == MOVE_EVENT and not game_over:
                move_snake()
                game_over = is_game_over(snake, width, height, block)
                if game_over:
                    pygame.time.set_timer(MOVE_EVENT, 0)

        draw_background()
        draw_fruit(screen, fruit, block, border)
        draw_snake()
   
        if game_over:
            try_again_button, quit_button = draw_game_over(screen)
        pygame.display.update()

    pygame.quit()

