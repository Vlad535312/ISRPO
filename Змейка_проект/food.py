"""Создание еды на свободной клетке."""
import random


def spawn_food(field_width, field_height, occupied_cells):
    free_cells = [
        (x, y)
        for x in range(field_width)
        for y in range(field_height)
        if (x, y) not in occupied_cells
    ]
    if not free_cells:
        return None
    return random.choice(free_cells)
