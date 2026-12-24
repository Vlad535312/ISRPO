"""Отображение игрового окна."""
import pygame

CELL_SIZE = 20
TOP_PANEL = 40
BACKGROUND = (25, 25, 25)
GRID_COLOR = (45, 45, 45)
SNAKE_COLOR = (70, 190, 90)
HEAD_COLOR = (110, 230, 120)
FOOD_COLOR = (220, 70, 70)
TEXT_COLOR = (245, 245, 245)


def draw_game(screen, snake, food, score, state, field_width, field_height, font):
    screen.fill(BACKGROUND)

    score_text = font.render(f"Счёт: {score}", True, TEXT_COLOR)
    screen.blit(score_text, (10, 8))

    for x in range(field_width):
        for y in range(field_height):
            rect = pygame.Rect(
                x * CELL_SIZE,
                TOP_PANEL + y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )
            pygame.draw.rect(screen, GRID_COLOR, rect, 1)

    if food is not None:
        fx, fy = food
        food_rect = pygame.Rect(
            fx * CELL_SIZE + 2,
            TOP_PANEL + fy * CELL_SIZE + 2,
            CELL_SIZE - 4,
            CELL_SIZE - 4,
        )
        pygame.draw.rect(screen, FOOD_COLOR, food_rect)

    for index, (x, y) in enumerate(snake):
        color = HEAD_COLOR if index == 0 else SNAKE_COLOR
        rect = pygame.Rect(
            x * CELL_SIZE + 1,
            TOP_PANEL + y * CELL_SIZE + 1,
            CELL_SIZE - 2,
            CELL_SIZE - 2,
        )
        pygame.draw.rect(screen, color, rect)

    if state:
        message = font.render(state, True, TEXT_COLOR)
        message_rect = message.get_rect(
            center=(field_width * CELL_SIZE // 2,
                    TOP_PANEL + field_height * CELL_SIZE // 2)
        )
        screen.blit(message, message_rect)

    pygame.display.flip()
