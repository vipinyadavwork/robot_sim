import pygame

# 1. Start up the graphics tool
pygame.init()

# 2. Create a 600x600 window
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Autonomous Warehouse Robot")

# 3. Keep the window open until you click the X button
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Paint the background white
    screen.fill((255, 255, 255))

    # Draw a blue square (our robot) at X=50, Y=50
    pygame.draw.rect(screen, (0, 100, 255), (50, 50, 50, 50))

    # Update the screen
    pygame.display.flip()

pygame.quit()
