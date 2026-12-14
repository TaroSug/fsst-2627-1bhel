import pygame

pygame.init() 

# 1. Fenster
resolution = (1024, 768)
screen = pygame.display.set_mode(resolution)

# Player
player = pygame.Rect(20, 20, 100, 100)

# 2. Game loop
running = True
while running:

    # 3. Event Handler
    events = pygame.event.get()
    for event in events:
        if event.type == 256:
            running = False
    # 4. Frame rendern
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 150, 0), player)
    pygame.display.flip()


pygame.quit()