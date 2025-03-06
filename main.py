import pygame
import sys
pygame.init()

running = True

# screen settings
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Ascension')
screen.fill((255, 255, 255))

# character setting
width, height = 2239 / 25, 1468 / 25  # size of character
x, y = 400, HEIGHT - height  # initial position
velX, velY, accelY = 5, 1, 0.1  # horizontal and vertical speed
color = (0, 0, 0)  # character color

# floor
floor_x, floor_y = 0, 760
rect_width, rect_height = 600, 40
floor = (0, 0, 0) # color of the floor 

# jump settings
jumping = False
jumpingPower = 0

# fps setting
clock = pygame.time.Clock()

# image character
cookie = pygame.image.load("images/cookie.jpg")
resizedCookie = pygame.transform.scale(cookie, (width, height))

# handles events (pressing and releasing keys)
def eventHandler():
    global running, jumpingPower, jumping, velY

    # detects which events are occuring
    for event in pygame.event.get():
        # closes the window when pressed x
        if event.type == pygame.QUIT:
            running = False

        # starts the jump charging when space is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not jumping:
                jumpingPower = 5

        # jumps when space is released
        if event.type == pygame.KEYUP and not jumping:
            if event.key == pygame.K_SPACE:
                jumping = True
                velY = jumpingPower

# left and right character movement
def horizontalMove():
    global x, velX

    # player input events
    keys = pygame.key.get_pressed()
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and x > 0: # move left, decrease x
        x -= velX
    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x < WIDTH - width: # move right, increase x
        x += velX

# applies jumping and gravity
def verticalMove():
    global jumpingPower, jumping, velY, accelY, height, HEIGHT, y

    # continuously charges jumping power when space is heldd
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        if jumpingPower < 10:
            jumpingPower += 0.05

    # turns off gravity while jumping
    if jumping == True:
        y -= velY
        if velY > 0: # gradually slows the jump
            velY -= accelY
        if velY <= 0: # gravity is turned on when character stops moving up
            jumping = False
<<<<<<< HEAD
    # gravity
=======
    
>>>>>>> f1116a7 (pull)
    elif y + height < HEIGHT:
        velY += accelY
        y += velY
    else:
        velY = 1
<<<<<<< HEAD
        y = HEIGHT - height # y coord equals to the top edge of the character box
=======
        y = HEIGHT - height - rect_height
>>>>>>> f1116a7 (pull)

#---------------------------------------------------------------------------------------------
while running:
    eventHandler()
    horizontalMove()
    verticalMove()

    # clear screen and redraw character at new position
    screen.fill((255, 255, 255))  
    pygame.draw.rect(screen, floor, (floor_x, floor_y, rect_width, rect_height))  
    screen.blit(resizedCookie, (x, y))  # prints character coordinate (x,y) on screen

    clock.tick(120) # controls movement on a set fps
    pygame.display.update() # show updated screen

#----------------------------------------------------------------------------------------------
pygame.quit()
sys.exit()

