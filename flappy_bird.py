import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen setup (Full HD)
WIDTH, HEIGHT = 1920, 1080
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird 🐦 1080p Edition")

# Colors
WHITE = (255, 255, 255)
SKY_BLUE = (135, 206, 250)
PIPE_GREEN = (34, 177, 76)
GROUND_BROWN = (194, 178, 128)
BIRD_YELLOW = (255, 221, 51)
BEAK_ORANGE = (255, 165, 0)
BLACK = (0, 0, 0)

# Scaling factors (relative to 400x600 original)
SCALE_X = WIDTH / 400
SCALE_Y = HEIGHT / 600

# Game variables
gravity = 0.6 * SCALE_Y
bird_movement = 0
bird_size = int(34 * SCALE_X)
bird = pygame.Rect(int(50 * SCALE_X), HEIGHT // 2, bird_size, bird_size)
pipes = []
score = 0
high_score = 0
font = pygame.font.SysFont("Arial Rounded MT Bold", int(64 * SCALE_Y))
small_font = pygame.font.SysFont("Arial Rounded MT Bold", int(42 * SCALE_Y))

# Ground
ground_height = int(100 * SCALE_Y)
ground_y = HEIGHT - ground_height

# Clock
clock = pygame.time.Clock()

def draw_bird():
    pygame.draw.circle(WIN, BIRD_YELLOW, bird.center, bird.width // 2)
    eye_center = (bird.centerx + int(10 * SCALE_X), bird.centery - int(8 * SCALE_Y))
    pygame.draw.circle(WIN, WHITE, eye_center, int(10 * SCALE_X))
    pygame.draw.circle(WIN, BLACK, eye_center, int(5 * SCALE_X))
    beak = [(bird.right, bird.centery),
            (bird.right + int(20 * SCALE_X), bird.centery - int(6 * SCALE_Y)),
            (bird.right + int(20 * SCALE_X), bird.centery + int(6 * SCALE_Y))]
    pygame.draw.polygon(WIN, BEAK_ORANGE, beak)
    pygame.draw.ellipse(WIN, (255, 200, 0),
                        (bird.centerx - int(16 * SCALE_X), bird.centery,
                         int(26 * SCALE_X), int(16 * SCALE_Y)))

def draw_pipes():
    for pipe in pipes:
        pygame.draw.rect(WIN, PIPE_GREEN, pipe, border_radius=12)
        pygame.draw.rect(WIN, (100, 255, 100),
                         (pipe.x + 8, pipe.y, int(10 * SCALE_X), pipe.height), border_radius=6)

def draw_ground():
    pygame.draw.rect(WIN, GROUND_BROWN, (0, ground_y, WIDTH, ground_height))

def check_collision():
    if bird.top <= 0 or bird.bottom >= ground_y:
        return False
    for pipe in pipes:
        if bird.colliderect(pipe):
            return False
    return True

def display_score():
    score_text = font.render(f"{int(score)}", True, WHITE)
    WIN.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 40))

def game_over_screen():
    WIN.fill(SKY_BLUE)
    draw_ground()
    game_over_text = font.render("GAME OVER", True, (255, 0, 0))
    restart_text = small_font.render("Press SPACE to Restart", True, WHITE)
    score_text = small_font.render(f"Score: {int(score)}   High: {int(high_score)}", True, WHITE)

    WIN.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 100))
    WIN.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2 - 30))
    WIN.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 40))

    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                waiting = False

def main():
    global bird_movement, pipes, score, high_score
    run = True
    bird_movement = 0
    bird.x, bird.y = int(50 * SCALE_X), HEIGHT // 2
    pipes = []
    score = 0
    SPAWNPIPE = pygame.USEREVENT
    pygame.time.set_timer(SPAWNPIPE, 1500)

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_movement = -12 * SCALE_Y
            if event.type == SPAWNPIPE:
                pipe_height = random.randint(int(200 * SCALE_Y), int(600 * SCALE_Y))
                gap = int(250 * SCALE_Y)
                pipes.append(pygame.Rect(WIDTH, pipe_height,
                                         int(90 * SCALE_X), HEIGHT - pipe_height - ground_height))
                pipes.append(pygame.Rect(WIDTH, 0,
                                         int(90 * SCALE_X), pipe_height - gap))

        bird_movement += gravity
        bird.y += int(bird_movement)

        for pipe in pipes:
            pipe.x -= int(6 * SCALE_X)
        pipes[:] = [pipe for pipe in pipes if pipe.x > -120]

        if not check_collision():
            if score > high_score:
                high_score = score
            game_over_screen()
            return

        for pipe in pipes:
            if pipe.centerx == bird.centerx:
                score += 0.5

        WIN.fill(SKY_BLUE)
        draw_pipes()
        draw_ground()
        draw_bird()
        display_score()
        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    while True:
        main()
