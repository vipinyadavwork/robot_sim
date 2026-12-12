import pygame

# 1. Start up the graphics tool
pygame.init()

# 2. Create a 600x600 window and a clock to control speed
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Autonomous Warehouse Robot")
clock = pygame.time.Clock()

# 3. Robot starting position and speed
robot_x = 50
robot_y = 50
robot_speed = 5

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

    # Check which keys are currently held down
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        robot_x -= robot_speed
    if keys[pygame.K_UP]:
        robot_y -= robot_speed
    if keys[pygame.K_RIGHT]:
        robot_x += robot_speed
    if keys[pygame.K_DOWN]:
        robot_y += robot_speed

    # Create a rectangle for the robot's new position
    robot_rect = pygame.Rect(robot_x, robot_y, 40, 40)

    # If the robot hits shelf_1, put it back where it was
    if robot_rect.colliderect(shelf_1):
        robot_x, robot_y = old_x, old_y

    # If robot_rect collides with shelf_2, reset robot_x and robot_y to old_x, old_y
    if robot_rect.colliderect(shelf_2):
        robot_x, robot_y = old_x, old_y


    # Paint the background white
    screen.fill((255, 255, 255))

    # Draw the green drop-off goal zone
    pygame.draw.rect(screen, (0, 200, 100), goal_zone)

    # Draw the gray warehouse shelves
    pygame.draw.rect(screen, (120, 120, 120), shelf_1)
    pygame.draw.rect(screen, (120, 120, 120), shelf_2)

    # Draw the blue robot using its updated variables
    pygame.draw.rect(screen, (0, 100, 255), (robot_x, robot_y, 40, 40))

    # Update the screen at 60 frames per second
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
