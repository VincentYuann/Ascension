import pygame
import sys

# initialize pygame 
pygame.init()

# creates screen
home = pygame.display.set_mode((600,800))
pygame.display.set_caption('Ascension')
home.fill((255,255,255))

# character
color = (0,0,0)
# pygame.Rect(start_x, start_y, width, height)  
<<<<<<< HEAD
character = pygame.draw.rect(screen, color, pygame.Rect(275, 700, 50, 50))
=======
pygame.draw.rect(home, color, pygame.Rect(275, 700, 50, 50))
>>>>>>> 0b10614 (...)

pygame.display.flip()

# set the game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

# quit the game
pygame.quit()
sys.exit()