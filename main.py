import pygame
import sys
pygame.init()

running = True

# screen settings
WIDTH, HEIGHT = 1000 , 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Ascension')
screen.fill((255,255,255))

# character settings
x, y =400, 0 # initial position
velX, velY, accelY = 5, 1, .1 # horizontal and vertical speed
width, height = 2239/10, 1468/10 # size of character
color = (0,0,0) #character color

# jump settings
jumping = False
jumpingPower = 0

# fps setting
clock = pygame.time.Clock()

# block character: pygame.Rect(start_x, start_y, width, height)  
character = pygame.draw.rect(screen, color, pygame.Rect(x, y, width, height))

# image character
cookie = pygame.image.load("images/cookie.jpg")
resizedCookie = pygame.transform.scale(cookie, (width, height))

<<<<<<< HEAD
# handles events (pressing and releasing keys)
def eventHandler():
    
    global running, jumpingPower, jumping, velY
    
    # detects which events are occuring
=======
running = True

def move():
>>>>>>> fd12e74 (a)
    for event in pygame.event.get():
        
        # closes the window when pressed x
        if event.type == pygame.QUIT:
            running = False
<<<<<<< HEAD
        
        # starts the jump charging when space is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and jumping == False:
                jumpingPower = 5
                
        # jumps when space is released
        if event.type == pygame.KEYUP and jumping == False:
                if event.key == pygame.K_SPACE:
                    jumping = True
                    velY  = jumpingPower

# left and right character movement
def horizontalMove():
    
    global x, velX, WIDTH, width
    
    # player input events
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and x > 0: # move left, decrease x
        x -= velX
        print("hi")
    if keys[pygame.K_d] and x < WIDTH - width: # move right, increase x
        x += velX

# applies jumping and creates gravity
def verticalMove():
    
    global jumpingPower, jumping, velY, accelY, height, HEIGHT, y
    
    # continuously charges jumping power when space is held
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
    # gravity
    elif y + height < HEIGHT:
        velY += accelY
        fall = velY
        y += fall
    else:
        velY = 1
        y = HEIGHT - height # y coord equals to the top edge of the character box
    

#---------------------------------------------------------------------------------------------
while running:
        
    eventHandler()
    horizontalMove()
    verticalMove()
        
    # clear screen and redraw character at new position
    screen.fill("White")  # painting a new layer of screen
    screen.blit(resizedCookie, (x, y))  # prints character coordinate (x,y) on screen
        
    clock.tick(120) # controls movement on a set fps
    pygame.display.update()  # show updated screen

#----------------------------------------------------------------------------------------------
=======
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and x > 0: # move left, decrease x
            x -= vel
        if keys[pygame.K_d] and x < WIDTH - width: # move right, increase x
            x += vel
        # clear screen and redraw character at new position
        screen.fill((255, 255, 255))  # wipe screen
        pygame.draw.rect(screen, (0, 0, 0), (x, y, width, height))  # draw character
        pygame.display.update()  # show updated screen

while running:
    pygame.time.delay(15)
    move()
    
>>>>>>> fd12e74 (a)
pygame.quit()
sys.exit()


