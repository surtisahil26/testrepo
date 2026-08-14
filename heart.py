import math
import random
import pygame
import pygame.gfxdraw

WIDTH = 800
HEIGHT = 800

FPS = 60           # Increase to speed up animation
SCALE = 18          # Heart size
ANGLE_STEP = 2      # Smaller = smoother heart
STAR_SIZE = 6       # Size of star rays
CENTER = (WIDTH // 2, HEIGHT // 2 - 40)

BACKGROUND = (0, 0, 0)

COLOR_LIST = [
    (255, 0, 0),        # red
    (0, 0, 255),        # blue
    (0, 255, 0),        # lime
    (255, 255, 0),      # yellow
    (0, 255, 255),      # cyan
    (255, 0, 255),      # magenta
    (255, 165, 0),      # orange
    (255, 105, 180),    # pink
]

# ------------------------------------------------------------

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Heart Animation")

clock = pygame.time.Clock()

# Draw everything on a separate surface so the heart remains
# permanently visible after each frame.
canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill(BACKGROUND)


def heart_point(angle_deg):
    """Returns x, y coordinates using the heart equation."""

    t = math.radians(angle_deg)

    x = 16 * (math.sin(t) ** 3)

    y = (
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )

    # Convert mathematical coordinates to screen coordinates
    screen_x = CENTER[0] + x * SCALE
    screen_y = CENTER[1] - y * SCALE

    return screen_x, screen_y


# ============================================================
# Draw Anti-aliased Line
# ============================================================

def aa_line(surface, color, start, end):
    pygame.draw.aaline(surface, color, start, end)


# ============================================================
# Draw Turtle-style 8 Point Star
#
# Turtle logic equivalent:
#
# repeat 8:
#     forward(size)
#     backward(size)
#     right(45)
#
# ============================================================

def draw_star(surface, x, y, size, color):

    for i in range(8):

        angle = math.radians(i * 45)

        x2 = x + math.cos(angle) * size
        y2 = y - math.sin(angle) * size

        pygame.draw.aaline(surface, color, (x, y), (x2, y2))


# ============================================================
# Prepare Heart Points
# ============================================================

heart_points = []

for angle in range(0, 361, ANGLE_STEP):
    heart_points.append(heart_point(angle))


# ============================================================
# Animation
# ============================================================

running = True

index = 0
finished = False
finish_time = None

while running:

    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --------------------------------------------------------
    # Draw next heart point
    # --------------------------------------------------------

    if not finished:

        if index < len(heart_points):

            px, py = heart_points[index]

            color = random.choice(COLOR_LIST)

            # Draw line from center
            aa_line(canvas, color, CENTER, (px, py))

            # Draw star at endpoint
            draw_star(canvas, px, py, STAR_SIZE, color)

            index += 1

        else:
            finished = True
            finish_time = pygame.time.get_ticks()

    else:

        # Close after 5 seconds
        if pygame.time.get_ticks() - finish_time > 5000:
            running = False

    # --------------------------------------------------------

    screen.blit(canvas, (0, 0))
    pygame.display.flip()

pygame.quit()