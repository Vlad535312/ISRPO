"""Основной игровой процесс."""
import pygame

from snake import create_snake, change_direction, move_snake
from food import spawn_food
from collision import check_collision
from input_handler import process_input
from score import create_score, add_points
from renderer import draw_game, CELL_SIZE, TOP_PANEL

FIELD_WIDTH = 30
FIELD_HEIGHT = 20
WINDOW_WIDTH = FIELD_WIDTH * CELL_SIZE
WINDOW_HEIGHT = FIELD_HEIGHT * CELL_SIZE + TOP_PANEL
FPS = 10


def new_game():
    snake = create_snake((FIELD_WIDTH // 2, FIELD_HEIGHT // 2))
    food = spawn_food(FIELD_WIDTH, FIELD_HEIGHT, snake)
    return snake, food, "RIGHT", create_score(), False, False


def run_game():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Змейка")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)

    snake, food, direction, score, paused, game_over = new_game()
    next_direction = direction
    running = True

    while running:
        if game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        snake, food, direction, score, paused, game_over = new_game()
                        next_direction = direction
            draw_game(
                screen, snake, food, score,
                "Игра окончена. R — заново, Esc — выход",
                FIELD_WIDTH, FIELD_HEIGHT, font
            )
            clock.tick(FPS)
            continue

        next_direction, paused, command = process_input(next_direction, paused)
        if command == "QUIT":
            running = False
            continue

        direction = change_direction(direction, next_direction)

        if not paused:
            # Если голова попадает на еду, змейка растёт.
            new_head_x, new_head_y = snake[0]
            moves = {
                "UP": (0, -1), "DOWN": (0, 1),
                "LEFT": (-1, 0), "RIGHT": (1, 0)
            }
            dx, dy = moves[direction]
            new_head = (new_head_x + dx, new_head_y + dy)
            eating = new_head == food

            updated_snake = move_snake(snake, direction, eating)

            if check_collision(
                updated_snake[0], updated_snake,
                FIELD_WIDTH, FIELD_HEIGHT
            ):
                game_over = True
            else:
                snake = updated_snake
                if eating:
                    score = add_points(score, 1)
                    food = spawn_food(FIELD_WIDTH, FIELD_HEIGHT, snake)
                    if food is None:
                        game_over = True

        if paused:
            state = "Пауза. Нажмите P, чтобы продолжить"
        else:
            state = ""

        draw_game(
            screen, snake, food, score, state,
            FIELD_WIDTH, FIELD_HEIGHT, font
        )
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    run_game()
