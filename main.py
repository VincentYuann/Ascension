import pygame
import sys
pygame.init()

# screen settings
WIDTH, HEIGHT = 1000 , 1245
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Ascension')
screen.fill((255,255,255))

# character settings
x, y = 500, 100 # initial position
velX, velY, accelY = 5, 1, .02 # horizontal and vertical speed
width, height = 2239/10, 1468/10 # size of character
color = (0,0,0) #character color

# pygame.Rect(start_x, start_y, width, height)  
character = pygame.draw.rect(screen, color, pygame.Rect(x, y, width, height))
cookie = pygame.image.load("images/cookie.jpg")
resizedCookie = pygame.transform.scale(cookie, (width, height))

# fps setting
clock = pygame.time.Clock()

#---------------------------------------------------------------------------------------------
running = True
while running:
    # closes the window when pressed x
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # player input events
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and x > 0: # move left, decrease x
        x -= velX
    if keys[pygame.K_d] and x < WIDTH - width: # move right, increase x
        x += velX
    
    # gravity
    if y + height < HEIGHT:
        velY += accelY
        fall = velY
        y += fall
    else:
        velY = 1
        y = HEIGHT - height # y coord equal to the top of the character position
  
    # clear screen and redraw character at new position
    screen.fill("White")  # wipe screen
    screen.blit(resizedCookie, (x, y))  # prints character
    
    clock.tick(120) # controls movement on a set fps(90)
    pygame.display.update()  # show updated screen

#----------------------------------------------------------------------------------------------
pygame.quit()
sys.exit()


