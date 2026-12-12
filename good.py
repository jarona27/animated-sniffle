import pygame

pygame.init()

screen = pygame.display.set_mode((1000, 600))

pygame.display.set_caption("My first game")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 1, 0))
    pygame.draw.rect(screen, (0,255,0), (1000, 900, 50, 50))
    pygame.display.update()
pygame.quit()