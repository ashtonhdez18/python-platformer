import pygame

#pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
rect = pygame.Rect(100, 100, 100, 100)
while running:
    screen.fill("white")
    pygame.draw.rect(screen, "dark green", rect)
    pygame.display.flip()
    clock.tick(60)


   
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False





pygame.quit()