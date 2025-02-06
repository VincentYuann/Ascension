import pygame
import sys
pygame.init()

# screen settings
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Ascension')
screen.fill((255,255,255))

# character settings
x, y = 275, 700 # initial position
vel = 4 # horizontal speed
width, height = 50, 50 # size of character
color = (0,0,0) #character color

# pygame.Rect(start_x, start_y, width, height)  
character = pygame.draw.rect(screen, color, pygame.Rect(x, y, width, height))

pygame.display.flip()

running = True
while running:
    pygame.time.delay(15)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and x > 0: # move left, decrease x
        x -= vel
    if keys[pygame.K_d] and x < WIDTH - width: # move right, increase x
        x += vel
    # clear screen and redraw character at new position
    screen.fill((255, 255, 255))  # wipe screen
    pygame.draw.rect(screen, (0, 0, 0), (x, y, width, height))  # draw character
    pygame.display.update()  # show updated screen


pygame.quit()
sys.exit()

# gravity effect
