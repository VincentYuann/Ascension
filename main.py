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
floor = (0, 0, 0)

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

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not jumping:
                jumpingPower = 5

        if event.type == pygame.KEYUP and not jumping:
            if event.key == pygame.K_SPACE:
                jumping = True
                velY = jumpingPower

# left and right character movement
def horizontalMove():
    global x, velX

    keys = pygame.key.get_pressed()
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and x > 0:
        x -= velX
    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x < WIDTH - width:
        x += velX

# applies jumping and gravity
def verticalMove():
    global jumpingPower, jumping, velY, accelY, height, HEIGHT, y

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        if jumpingPower < 10:
            jumpingPower += 0.05

    if jumping:
        y -= velY
        if velY > 0:
            velY -= accelY
        if velY <= 0:
            jumping = False
    elif y + height < HEIGHT:
        velY += accelY
        y += velY
    else:
        velY = 1
        y = HEIGHT - height

#---------------------------------------------------------------------------------------------
while running:
    eventHandler()
    horizontalMove()
    verticalMove()

    # clear screen and redraw
    screen.fill((255, 255, 255))  
    pygame.draw.rect(screen, floor, (floor_x, floor_y, rect_width, rect_height))  
    screen.blit(resizedCookie, (x, y))  

    clock.tick(120)
    pygame.display.update()

#----------------------------------------------------------------------------------------------
pygame.quit()
sys.exit()

