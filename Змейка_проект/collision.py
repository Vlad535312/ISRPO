"""Проверка столкновений."""
def check_collision(head, body, field_width, field_height):
    x, y = head

    # Столкновение с границами поля.
    if x < 0 or x >= field_width or y < 0 or y >= field_height:
        return True

    # Столкновение с собственным телом.
    if head in body[1:]:
        return True

    return False
