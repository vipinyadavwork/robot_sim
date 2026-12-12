import cv2
import numpy as np
import pygame

# 1. Start up the graphics tool
pygame.init()

# 2. Create a 600x600 window and a clock to control speed
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Autonomous Warehouse Robot - OpenCV Vision")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 28)

# 3. Robot starting position, speed, and direction
robot_x = 50
robot_y = 50
robot_speed = 3
facing = "RIGHT"

# Warehouse layout (x, y, width, height)
shelf_1 = pygame.Rect(200, 100, 50, 300)
shelf_2 = pygame.Rect(400, 200, 50, 300)
goal_zone = pygame.Rect(500, 500, 60, 60)

# Shelf color in RGB (Red=120, Green=120, Blue=120)
SHELF_COLOR = (120, 120, 120)

# 4. Main Simulation Loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw the clean warehouse world BEFORE taking the camera snapshot
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 200, 100), goal_zone)
    pygame.draw.rect(screen, SHELF_COLOR, shelf_1)
    pygame.draw.rect(screen, SHELF_COLOR, shelf_2)
    pygame.draw.rect(screen, (0, 100, 255), (robot_x, robot_y, 40, 40))

    # Build the camera scan box in front of the robot
    if facing == "RIGHT":
        sensor_box = pygame.Rect(robot_x + 40, robot_y, 45, 40)
    elif facing == "LEFT":
        sensor_box = pygame.Rect(robot_x - 45, robot_y, 45, 40)
    elif facing == "DOWN":
        sensor_box = pygame.Rect(robot_x, robot_y + 40, 40, 45)
    else:
        sensor_box = pygame.Rect(robot_x, robot_y - 45, 40, 45)

    # Check if sensor reaches outside the 600x600 window
    hit_wall = (
        sensor_box.left < 0
        or sensor_box.right > 600
        or sensor_box.top < 0
        or sensor_box.bottom > 600
    )

    # 5. Computer Vision Sensor (reads real pixels using NumPy + OpenCV)
    hit_shelf = False
    shelf_pixel_count = 0
    if not hit_wall:
        # Crop the exact pixels inside sensor_box as a 3D array (width, height, RGB)
        camera_pixels = pygame.surfarray.array3d(screen.subsurface(sensor_box))
        camera_bgr = cv2.cvtColor(np.transpose(camera_pixels, (1, 0, 2)), cv2.COLOR_RGB2BGR)

        # Create a mask that marks every gray shelf pixel (120, 120, 120) as white (255)
        lower_gray = np.array([115, 115, 115])
        upper_gray = np.array([125, 125, 125])
        mask = cv2.inRange(camera_bgr, lower_gray, upper_gray)

        #Count non-zero pixels in mask using cv2.countNonZero(mask)
        shelf_pixel_count = cv2.countNonZero(mask)

        #If shelf_pixel_count > 10, set hit_shelf = True
        if shelf_pixel_count > 10:
            hit_shelf = True

    obstacle_detected = hit_shelf or hit_wall
    robot_rect = pygame.Rect(robot_x, robot_y, 40, 40)
    goal_reached = robot_rect.colliderect(goal_zone)

    # 6. Autonomous AI Brain (Sense -> Plan -> Act)
    if not goal_reached:
        if obstacle_detected:
            if facing in ("RIGHT", "LEFT"):
                facing = "DOWN" if robot_y < goal_zone.y else "UP"
            else:
                facing = "RIGHT" if robot_x < goal_zone.x else "LEFT"
        else:
            if abs(goal_zone.x - robot_x) > 10:
                facing = "RIGHT" if goal_zone.x > robot_x else "LEFT"
            elif abs(goal_zone.y - robot_y) > 10:
                facing = "DOWN" if goal_zone.y > robot_y else "UP"

        old_x, old_y = robot_x, robot_y

        if facing == "RIGHT":
            robot_x += robot_speed
        elif facing == "LEFT":
            robot_x -= robot_speed
        elif facing == "DOWN":
            robot_y += robot_speed
        elif facing == "UP":
            robot_y -= robot_speed

        new_rect = pygame.Rect(robot_x, robot_y, 40, 40)
        if new_rect.colliderect(shelf_1) or new_rect.colliderect(shelf_2):
            robot_x, robot_y = old_x, old_y

    # 7. Draw visual debug overlays AFTER the camera has taken its photo
    sensor_color = (255, 100, 100) if obstacle_detected else (180, 220, 255)
    pygame.draw.rect(screen, sensor_color, sensor_box, 3)

    if goal_reached:
        status_text = "AI STATUS: DELIVERY COMPLETE!"
    elif obstacle_detected:
        status_text = f"CV DETECTED SHELF ({shelf_pixel_count} px)"
    else:
        status_text = "CV STATUS: PATH CLEAR (0 px)"

    text_surface = font.render(status_text, True, (20, 20, 20))
    screen.blit(text_surface, (15, 15))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
