"""Обработка клавиш управления."""
import pygame


def process_input(current_direction, paused):
    """Возвращает новое направление, состояние паузы и команду."""
    new_direction = current_direction
    new_paused = paused
    command = None

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            command = "QUIT"

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                command = "QUIT"
            elif event.key == pygame.K_p:
                new_paused = not new_paused
            elif event.key == pygame.K_UP:
                new_direction = "UP"
            elif event.key == pygame.K_DOWN:
                new_direction = "DOWN"
            elif event.key == pygame.K_LEFT:
                new_direction = "LEFT"
            elif event.key == pygame.K_RIGHT:
                new_direction = "RIGHT"

    return new_direction, new_paused, command
