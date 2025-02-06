import pygame
import sys
pygame.init()

# creates screen
display = pygame.display
screen = display.set_mode((600,800))
screenCaption = display.set_caption('Ascension')
screen.fill((255,255,255))

# character
color = (0,0,0)
# pygame.Rect(start_x, start_y, width, height)  
character = pygame.draw.rect(screen, color, pygame.Rect(275, 700, 50, 50))

pygame.display.flip()

running = True
while running:
    for event  in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
sys.exit()

# gravity effect
