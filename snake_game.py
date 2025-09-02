import pygame
import time
import random
import math

# Initialize pygame
pygame.init()

# --- "Chic and Clean" UI & Color Definitions ---
DARK_SLATE = (20, 25, 30)
WHITE = (240, 240, 240)
CYAN_ACCENT = (0, 255, 255)
RED_ACCENT = (213, 50, 80)

# --- LAYOUT & GAME CONSTANTS ---
PLAY_AREA_WIDTH = 600
DIS_HEIGHT = 600
STATUS_PANEL_WIDTH = 220
DIS_WIDTH = PLAY_AREA_WIDTH + STATUS_PANEL_WIDTH
SNAKE_BLOCK = 20

# Speed Mechanics
INITIAL_SNAKE_SPEED = 5 # Reduced speed
SPEED_INCREASE_INTERVAL = 3
SPEED_INCREMENT = 1

# Magnet Feature Constants
MAGNET_RADIUS = 80
MAGNET_STRENGTH = 0.08

# --- SETUP DISPLAY & FONTS ---
dis = pygame.display.set_mode((DIS_WIDTH, DIS_HEIGHT))
pygame.display.set_caption('Chic Snake by Gemini')
clock = pygame.time.Clock()

TITLE_FONT = pygame.font.Font(None, 70)
MENU_FONT = pygame.font.Font(None, 45)
PANEL_TITLE_FONT = pygame.font.Font(None, 30)
PANEL_VALUE_FONT = pygame.font.Font(None, 35)

# --- DRAWING FUNCTIONS ---
def draw_status_panel(score, speed, dpm):
    pygame.draw.line(dis, WHITE, (PLAY_AREA_WIDTH, 0), (PLAY_AREA_WIDTH, DIS_HEIGHT), 1)
    def draw_text(font, text, pos, color):
        rendered = font.render(text, True, color)
        dis.blit(rendered, pos)

    draw_text(PANEL_TITLE_FONT, "STATUS", (PLAY_AREA_WIDTH + 55, 30), CYAN_ACCENT)
    pygame.draw.line(dis, CYAN_ACCENT, (PLAY_AREA_WIDTH + 20, 70), (DIS_WIDTH - 20, 70), 1)
    draw_text(PANEL_TITLE_FONT, "Score", (PLAY_AREA_WIDTH + 25, 110), WHITE)
    draw_text(PANEL_VALUE_FONT, str(score), (PLAY_AREA_WIDTH + 25, 145), WHITE)
    draw_text(PANEL_TITLE_FONT, "Speed", (PLAY_AREA_WIDTH + 25, 210), WHITE)
    draw_text(PANEL_VALUE_FONT, str(speed), (PLAY_AREA_WIDTH + 25, 245), WHITE)
    draw_text(PANEL_TITLE_FONT, "Dots/Min", (PLAY_AREA_WIDTH + 25, 310), WHITE)
    draw_text(PANEL_VALUE_FONT, f"{dpm:.1f}", (PLAY_AREA_WIDTH + 25, 345), WHITE)

def our_snake(snake_block, snake_list):
    for i, pos in enumerate(snake_list):
        radius = snake_block // 4
        if i == len(snake_list) - 1:
            pygame.draw.rect(dis, WHITE, [pos[0], pos[1], snake_block, snake_block], border_radius=radius)
        else:
            pygame.draw.rect(dis, WHITE, [pos[0]+2, pos[1]+2, snake_block-4, snake_block-4], border_radius=radius)

def draw_food(foodx, foody):
    pulse = abs(math.sin(pygame.time.get_ticks() * 0.005)) * 5
    glow_surf = pygame.Surface((SNAKE_BLOCK*2, SNAKE_BLOCK*2), pygame.SRCALPHA)
    pygame.draw.circle(glow_surf, (*CYAN_ACCENT, 50), (SNAKE_BLOCK, SNAKE_BLOCK), int(SNAKE_BLOCK / 2 + pulse))
    dis.blit(glow_surf, (foodx - SNAKE_BLOCK/2, foody - SNAKE_BLOCK/2))
    pygame.draw.circle(dis, CYAN_ACCENT, (foodx + SNAKE_BLOCK // 2, foody + SNAKE_BLOCK // 2), SNAKE_BLOCK // 3)

def main_menu():
    fade_alpha = 255
    while fade_alpha > 0:
        dis.fill(DARK_SLATE)
        title_text = TITLE_FONT.render("SNAKE", True, WHITE)
        title_text.set_alpha(255 - fade_alpha)
        dis.blit(title_text, (PLAY_AREA_WIDTH / 2 - title_text.get_width() / 2, DIS_HEIGHT / 4))
        pygame.display.update()
        fade_alpha -= 5
        clock.tick(60)

    while True:
        dis.fill(DARK_SLATE)
        title_text = TITLE_FONT.render("SNAKE", True, WHITE)
        dis.blit(title_text, (PLAY_AREA_WIDTH / 2 - title_text.get_width() / 2, DIS_HEIGHT / 4))

        play_button = pygame.Rect(PLAY_AREA_WIDTH / 2 - 100, DIS_HEIGHT / 2, 200, 50)
        quit_button = pygame.Rect(PLAY_AREA_WIDTH / 2 - 100, DIS_HEIGHT / 2 + 70, 200, 50)

        mouse_pos = pygame.mouse.get_pos()
        play_color = CYAN_ACCENT if play_button.collidepoint(mouse_pos) else WHITE
        quit_color = CYAN_ACCENT if quit_button.collidepoint(mouse_pos) else WHITE

        pygame.draw.rect(dis, play_color, play_button, 2, border_radius=5)
        play_text = MENU_FONT.render("Play", True, play_color)
        dis.blit(play_text, (play_button.centerx - play_text.get_width() / 2, play_button.centery - play_text.get_height() / 2))

        pygame.draw.rect(dis, quit_color, quit_button, 2, border_radius=5)
        quit_text = MENU_FONT.render("Quit", True, quit_color)
        dis.blit(quit_text, (quit_button.centerx - quit_text.get_width() / 2, quit_button.centery - quit_text.get_height() / 2))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.collidepoint(mouse_pos):
                    gameLoop()
                if quit_button.collidepoint(mouse_pos):
                    pygame.quit()
                    quit()

def gameLoop():
    game_over = False
    game_close = False
    x1 = PLAY_AREA_WIDTH / 2
    y1 = DIS_HEIGHT / 2
    x1_change = 0
    y1_change = 0
    snake_List = []
    Length_of_snake = 1
    current_snake_speed = INITIAL_SNAKE_SPEED
    foodx = round(random.randrange(0, PLAY_AREA_WIDTH - SNAKE_BLOCK) / SNAKE_BLOCK) * SNAKE_BLOCK
    foody = round(random.randrange(0, DIS_HEIGHT - SNAKE_BLOCK) / SNAKE_BLOCK) * SNAKE_BLOCK
    start_ticks = pygame.time.get_ticks()

    while not game_over:
        dots_eaten = Length_of_snake - 1
        elapsed_seconds = (pygame.time.get_ticks() - start_ticks) / 1000
        dots_per_minute = dots_eaten / (elapsed_seconds / 60) if elapsed_seconds > 0 else 0

        while game_close:
            dis.fill(DARK_SLATE)
            message_text = MENU_FONT.render("Game Over", True, RED_ACCENT)
            dis.blit(message_text, (PLAY_AREA_WIDTH / 2 - message_text.get_width()/2, DIS_HEIGHT / 3 - 50))
            message_text_2 = MENU_FONT.render("Click to Play Again", True, WHITE)
            dis.blit(message_text_2, (PLAY_AREA_WIDTH / 2 - message_text_2.get_width()/2, DIS_HEIGHT / 3 + 50))
            draw_status_panel(dots_eaten, current_snake_speed, dots_per_minute)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -SNAKE_BLOCK
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = SNAKE_BLOCK
                    x1_change = 0

        x1 += x1_change
        y1 += y1_change

        # --- MAGNET LOGIC ---
        distance = math.sqrt((x1 - foodx)**2 + (y1 - foody)**2)
        if distance < MAGNET_RADIUS:
            dir_x = x1 - foodx
            dir_y = y1 - foody
            foodx += dir_x * MAGNET_STRENGTH
            foody += dir_y * MAGNET_STRENGTH

        # --- WRAPAROUND LOGIC ---
        if x1 >= PLAY_AREA_WIDTH:
            x1 = 0
        elif x1 < 0:
            x1 = PLAY_AREA_WIDTH - SNAKE_BLOCK
        if y1 >= DIS_HEIGHT:
            y1 = 0
        elif y1 < 0:
            y1 = DIS_HEIGHT - SNAKE_BLOCK
        
        dis.fill(DARK_SLATE)
        draw_food(foodx, foody)
        snake_Head = [x1, y1]
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        our_snake(SNAKE_BLOCK, snake_List)
        draw_status_panel(dots_eaten, current_snake_speed, dots_per_minute)
        pygame.display.update()

        # Use a small tolerance for food collision due to magnet float coordinates
        if abs(x1 - foodx) < SNAKE_BLOCK and abs(y1 - foody) < SNAKE_BLOCK:
            foodx = round(random.randrange(0, PLAY_AREA_WIDTH - SNAKE_BLOCK) / SNAKE_BLOCK) * SNAKE_BLOCK
            foody = round(random.randrange(0, DIS_HEIGHT - SNAKE_BLOCK) / SNAKE_BLOCK) * SNAKE_BLOCK
            Length_of_snake += 1
            if dots_eaten > 0 and (dots_eaten % SPEED_INCREASE_INTERVAL == 0):
                current_snake_speed += SPEED_INCREMENT
        clock.tick(current_snake_speed)

    pygame.quit()
    quit()

main_menu()