import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 30

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Setup Window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("FNAF 1 Python Prototype")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Game Variables
time_hour = 12
power = 100.0
power_drain_rate = 0.05  # Base drain per frame

door_closed = False
camera_open = False

# Animatronic Variables (Bonnie)
# Positions: 0 = Stage, 1 = Hallway, 2 = Doorway, 3 = Jumpscare!
bonnie_pos = 0
ai_timer = 0
AI_DIFFICULTY = 4  # Higher means faster movement (1-20)

running = True
game_over = False
win = False

while running:
    clock.tick(FPS)
    
    # ----------------------------------
    # 1. EVENT HANDLING
    # ----------------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if not game_over and not win:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_d:  # Toggle Door
                    door_closed = not door_closed
                if event.key == pygame.K_c:  # Toggle Cameras
                    camera_open = not camera_open

    if not game_over and not win:
        # ----------------------------------
        # 2. GAME LOGIC & SYSTEM DRAINS
        # ----------------------------------
        # Calculate Power Drain
        current_drain = power_drain_rate
        if door_closed: current_drain += 0.1
        if camera_open: current_drain += 0.05
        power -= current_drain
        
        if power <= 0:
            power = 0
            game_over = True  # Out of power logic (Blackout)

        # Time Progression (Simulated fast cycle)
        # In a real game, 1 hour lasts about 60-90 seconds.
        if random.random() < 0.001:  
            if time_hour == 12:
                time_hour = 1
            else:
                time_hour += 1
            if time_hour == 6:
                win = True

        # Animatronic AI Logic
        ai_timer += 1
        if ai_timer >= 150:  # Every 5 seconds check for movement
            ai_timer = 0
            if random.randint(1, 20) <= AI_DIFFICULTY:
                if bonnie_pos == 0:
                    bonnie_pos = 1  # Move to Hallway
                elif bonnie_pos == 1:
                    bonnie_pos = 2  # Move to Doorway
                elif bonnie_pos == 2:
                    if door_closed:
                        bonnie_pos = 0  # Blocked! Goes back to stage
                        power -= 5       # Door hit penalty
                    else:
                        bonnie_pos = 3  # Jumpscare triggered

        if bonnie_pos == 3:
            game_over = True

    # ----------------------------------
    # 3. RENDERING / DRAWING SCREEN
    # ----------------------------------
    screen.fill(BLACK)

    if win:
        win_text = font.render("6 AM - YOU WIN!", True, GREEN)
        screen.blit(win_text, (SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2))
    elif game_over:
        if bonnie_pos == 3:
            screen.fill(RED)
            lose_text = font.render("BONNIE JUMPSCARED YOU! GAME OVER", True, WHITE)
        else:
            lose_text = font.render("POWER OUTAGE! GAME OVER", True, RED)
        screen.blit(lose_text, (SCREEN_WIDTH//2 - 200, SCREEN_HEIGHT//2))
    else:
        # Draw Office Interface
        ui_time = font.render(f"Time: {time_hour} AM", True, WHITE)
        ui_power = font.render(f"Power: {int(power)}%", True, WHITE)
        screen.blit(ui_time, (20, 20))
        screen.blit(ui_power, (20, 60))

        # Door Status
        door_status = "CLOSED" if door_closed else "OPEN"
        door_color = RED if door_closed else GREEN
        ui_door = font.render(f"Door (Press D): {door_status}", True, door_color)
        screen.blit(ui_door, (20, 500))

        # Camera Monitor Status
        cam_status = "OPEN" if camera_open else "CLOSED"
        ui_cam = font.render(f"Monitor (Press C): {cam_status}", True, BLUE)
        screen.blit(ui_cam, (20, 540))

        # Visual Feedback depending on View Mode
        if camera_open:
            # Camera Map View
            pygame.draw.rect(screen, WHITE, (400, 100, 350, 350), 2)
            cam_msg = font.render("CAMERA FEED ACTIVE", True, WHITE)
            screen.blit(cam_msg, (450, 120))
            
            # Show where Bonnie is on camera
            pos_labels = {0: "Show Stage", 1: "West Hall", 2: "Left Doorway"}
            loc_str = pos_labels.get(bonnie_pos, "Unknown")
            bonnie_text = font.render(f"Bonnie Location: {loc_str}", True, RED)
            screen.blit(bonnie_text, (450, 200))
        else:
            # Office View
            office_msg = font.render("LOOKING AT OFFICE WINDOWS", True, WHITE)
            screen.blit(office_msg, (400, 150))
            if bonnie_pos == 2 and not door_closed:
                warning_text = font.render("SOMETHING IS AT THE WINDOW!!", True, RED)
                screen.blit(warning_text, (400, 250))

    pygame.display.flip()

pygame.quit()
sys.exit()
