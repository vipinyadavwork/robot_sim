import pygame

# 1. Start up the graphics tool
pygame.init()

# 2. Create a 600x600 window and a clock to control speed
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Autonomous Warehouse Robot")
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

# 4. Main Simulation Loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Create rectangles for the robot and its current sensor view
    robot_rect = pygame.Rect(robot_x, robot_y, 40, 40)
    goal_reached = robot_rect.colliderect(goal_zone)

    # Simulated Vision Sensor (looks 45 pixels ahead in current direction)
    if facing == "RIGHT":
        sensor_box = pygame.Rect(robot_x + 40, robot_y, 45, 40)
    elif facing == "LEFT":
        sensor_box = pygame.Rect(robot_x - 45, robot_y, 45, 40)
    elif facing == "DOWN":
        sensor_box = pygame.Rect(robot_x, robot_y + 40, 40, 45)
    else:
        sensor_box = pygame.Rect(robot_x, robot_y - 45, 40, 45)

    # Check if sensor sees a shelf or the outer window wall
    hit_shelf = sensor_box.colliderect(shelf_1) or sensor_box.colliderect(shelf_2)
    hit_wall = (
        sensor_box.left < 0
        or sensor_box.right > 600
        or sensor_box.top < 0
        or sensor_box.bottom > 600
    )
    obstacle_detected = hit_shelf or hit_wall

    # 5. Autonomous AI Brain (Sense -> Plan -> Act)
    if not goal_reached:
        if obstacle_detected:
            # OBSTACLE AVOIDANCE: Turn to go around the shelf
            if facing in ("RIGHT", "LEFT"):
                facing = "DOWN" if robot_y < goal_zone.y else "UP"
            else:
                facing = "RIGHT" if robot_x < goal_zone.x else "LEFT"
        else:
            # GOAL SEEKING: Steer toward the green goal when path is clear
            if abs(goal_zone.x - robot_x) > 10:
                facing = "RIGHT" if goal_zone.x > robot_x else "LEFT"
            elif abs(goal_zone.y - robot_y) > 10:
                facing = "DOWN" if goal_zone.y > robot_y else "UP"

        # Save position before moving
        old_x, old_y = robot_x, robot_y

        # Move automatically in the chosen 'facing' direction
        if facing == "RIGHT":
            robot_x += robot_speed
        elif facing == "LEFT":
            robot_x -= robot_speed
        elif facing == "DOWN":
            #Add robot_speed to robot_y
            robot_y += robot_speed
        elif facing == "UP":
            #Subtract robot_speed from robot_y
            robot_y -= robot_speed

        # Safety check: Undo move if robot physically touches a shelf
        new_rect = pygame.Rect(robot_x, robot_y, 40, 40)
        if new_rect.colliderect(shelf_1) or new_rect.colliderect(shelf_2):
            robot_x, robot_y = old_x, old_y

    # 6. Draw Everything
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 200, 100), goal_zone)
    pygame.draw.rect(screen, (120, 120, 120), shelf_1)
    pygame.draw.rect(screen, (120, 120, 120), shelf_2)

    sensor_color = (255, 100, 100) if obstacle_detected else (180, 220, 255)
    pygame.draw.rect(screen, sensor_color, sensor_box)
    pygame.draw.rect(screen, (0, 100, 255), (robot_x, robot_y, 40, 40))

    # Show live AI status
    if goal_reached:
        status_text = "AI STATUS: DELIVERY COMPLETE!"
    elif obstacle_detected:
        status_text = "AI STATUS: AVOIDING OBSTACLE..."
    else:
        status_text = "AI STATUS: NAVIGATING TO GOAL"

    text_surface = font.render(status_text, True, (20, 20, 20))
    screen.blit(text_surface, (15, 15))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
