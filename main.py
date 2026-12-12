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
robot_speed = 5
facing = "RIGHT"  # Tracks which way the robot's camera is pointing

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

    # Save the robot's position BEFORE moving
    old_x, old_y = robot_x, robot_y

    # Check which keys are currently held down and update direction
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        robot_x -= robot_speed
        facing = "LEFT"
    if keys[pygame.K_UP]:
        robot_y -= robot_speed
        facing = "UP"
    if keys[pygame.K_RIGHT]:
        robot_x += robot_speed
        facing = "RIGHT"
    if keys[pygame.K_DOWN]:
        robot_y += robot_speed
        facing = "DOWN"

    # Keep robot inside the 600x600 window borders
    robot_x = max(0, min(560, robot_x))
    robot_y = max(0, min(560, robot_y))

    # Create a rectangle for the robot's new position
    robot_rect = pygame.Rect(robot_x, robot_y, 40, 40)

    # Stop the robot if it hits a shelf
    if robot_rect.colliderect(shelf_1):
        robot_x, robot_y = old_x, old_y
    if robot_rect.colliderect(shelf_2):
        robot_x, robot_y = old_x, old_y

    # 5. Simulated Vision Sensor (creates a 50x40 scan box in front of the robot)
    if facing == "RIGHT":
        sensor_box = pygame.Rect(robot_x + 40, robot_y, 50, 40)
    elif facing == "LEFT":
        sensor_box = pygame.Rect(robot_x - 50, robot_y, 50, 40)
    elif facing == "DOWN":
        sensor_box = pygame.Rect(robot_x, robot_y + 40, 40, 50)
    else:
        sensor_box = pygame.Rect(robot_x, robot_y - 50, 40, 50)

    # Check if the sensor sees any shelf ahead
    obstacle_detected = False
    if sensor_box.colliderect(shelf_1):
        obstacle_detected = True
    
    # If sensor_box collides with shelf_2, set obstacle_detected = True
    if sensor_box.colliderect(shelf_2):
        obstacle_detected = True

    # Check if the robot reached the green goal zone
    goal_reached = False
    # If robot_rect collides with goal_zone, set goal_reached = True
    if robot_rect.colliderect(goal_zone):
        goal_reached = True
    

    # 6. Draw Everything
    screen.fill((255, 255, 255))

    # Draw the green drop-off goal zone
    pygame.draw.rect(screen, (0, 200, 100), goal_zone)

    # Draw the gray warehouse shelves
    pygame.draw.rect(screen, (120, 120, 120), shelf_1)
    pygame.draw.rect(screen, (120, 120, 120), shelf_2)

    # Draw the sensor field of view (Red if blocked, Light Blue if clear)
    sensor_color = (255, 100, 100) if obstacle_detected else (180, 220, 255)
    pygame.draw.rect(screen, sensor_color, sensor_box)

    # Draw the blue robot
    pygame.draw.rect(screen, (0, 100, 255), (robot_x, robot_y, 40, 40))

    # Show live sensor status on the top-left of the screen
    status_text = "SENSOR: OBSTACLE AHEAD!" if obstacle_detected else "SENSOR: CLEAR"
    if goal_reached:
        status_text = "STATUS: DELIVERY COMPLETE!"
    text_surface = font.render(status_text, True, (20, 20, 20))
    screen.blit(text_surface, (15, 15))

    # Update the screen at 60 frames per second
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
