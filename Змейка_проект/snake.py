"""Создание и движение змейки."""
def create_snake(start_position):
    """Возвращает тело змейки: голова находится в начале списка."""
    x, y = start_position
    return [(x, y), (x - 1, y), (x - 2, y)]


def change_direction(current_direction, new_direction):
    """Не позволяет змейке развернуться прямо в противоположную сторону."""
    opposites = {
        "UP": "DOWN",
        "DOWN": "UP",
        "LEFT": "RIGHT",
        "RIGHT": "LEFT",
    }
    if new_direction in opposites and opposites[new_direction] != current_direction:
        return new_direction
    return current_direction


def move_snake(body, direction, grow=False):
    """Перемещает змейку на одну клетку."""
    x, y = body[0]
    moves = {
        "UP": (0, -1),
        "DOWN": (0, 1),
        "LEFT": (-1, 0),
        "RIGHT": (1, 0),
    }
    dx, dy = moves[direction]
    new_head = (x + dx, y + dy)

    new_body = [new_head] + body[:]
    if not grow:
        new_body.pop()
    return new_body
