import math, pygame, sys
pygame.init()

# screen settings
pygame.display.set_caption('Ascension')
canvasWidth, canvasHeight = 600, 800
screen = pygame.display.set_mode((canvasWidth, canvasHeight))
screen.fill((255, 255, 255))

# fps setting
clock = pygame.time.Clock()

# ---------------------------------------------------------------------- CHARACTER VARIABLES
# character setting
<<<<<<< HEAD
char_width, char_height = 2239/25, 1468/25  # size of character
x, y = 400, CANVAS_HEIGHT - char_height  # initial position
velX, velY, accelY, friction = 3, .8, 0.09, .03  # horizontal and vertical speed
color = (0, 0, 0)  # character color

# floor
floor_x, floor_y = 0, 760
rect_width, rect_height = 600, 40
floor = (0, 0, 0) # color of the floor 
=======
charWidth, charHeight = 2239 / 25, 1468 / 25  # size of character
x, y = 400, 600  # initial position
velX, velY, accelY = 5, 1, 0.1  # horizontal and vertical speed
>>>>>>> bedcb3c9a48245c8ba2648e8cb23e23c31626dd4

# jump settings
jumping = False
jumpingPower = 0

# image character
cookie = pygame.image.load("images/cookie.jpg")
resizedCookie = pygame.transform.scale(cookie, (charWidth, charHeight))

# ---------------------------------------------------------------------- CHARACTER MECHANICS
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
                jumpingPower = 3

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
    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x < canvasWidth - charWidth: # move right, increase x
        x += velX

# applies jumping and gravity
def verticalMove():
    global jumpingPower, jumping, velY, accelY, char_height, CANVAS_HEIGHT, y

    # continuously charges jumping power when space is heldd
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        if jumpingPower < 8:
            jumpingPower += 0.05

    # turns off gravity while jumping
    if jumping == True:
        y -= velY
        if velY > 0: # gradually slows the jump
            velY -= accelY
        if velY <= 0: # gravity is turned on when character stops moving up
            jumping = False
    
    # gravity
<<<<<<< HEAD
    elif y + char_height + rect_height < CANVAS_HEIGHT:
        velY += accelY
        y += velY
    else:
        velY = .8
        y = CANVAS_HEIGHT - char_height - rect_height # y coord equals to the top edge of the character box
=======
    elif y + charHeight < canvasHeight:
        velY += accelY
        y += velY
    else:
        velY = 1
        y = canvasHeight - charHeight # y coord equals to the top edge of the character box
>>>>>>> bedcb3c9a48245c8ba2648e8cb23e23c31626dd4

#---------------------------------------------------------------------------------- OBSTACLES
# list storing moving obstacles
movingObsList = []
staticObsList = []

class staticObs:
    
    # creates varables based on arguments
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
    
    # draws the rectangle and its movement
    def draw(self):
        
        # draws rectangle
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))

class movingObs:
    
    # creates varables based on arguments
    def __init__(self, initialX, initialY, width, height, color, speed, finalX, finalY):
        self.height = height
        self.width = width
        self.speed = speed
        self.initialX = initialX
        self.initialY = initialY
        self.color = color
        self.finalX = finalX
        self.finalY = finalY
        self.x = initialX
        self.y = initialY
        
        if initialX > finalX:
            self.moveLeft = True
        else:
            self.moveLeft = False
    
    # draws the rectangle and its movement
    def draw(self):
        
        # draws rectangle
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        
        if self.initialX > self.finalX:
            
            if self.moveLeft == True:
                
                # moves left if current position is to the right of final position
                if self.x > self.finalX:
                    self.x -= self.speed
                else:
                    self.moveLeft = False      
            else:
                # moves right if current position is to the left of final position
                if self.x < self.initialX:
                    self.x += self.speed
                else:
                    self.moveLeft = True
                    
        else:
            
            if self.moveLeft == False:
                
                # moves right if current position is to the left of final position
                if self.x < self.finalX:
                    self.x += self.speed
                else:
                    self.moveLeft = True      
            else:
                
                # moves left if current position is to the right of final position
                if self.x > self.initialX:
                    self.x -= self.speed
                else:
                    self.moveLeft = False

# stores and adds moving obstacles to staticObsList
def storeStaticObs() :
    
    global staticObsList
    
    # make obstacles with the following arguments:
    # (x, y, width, height, color)
    
    floor = staticObs(0,760,600,40,"black")
    obs1 = staticObs(500,500,30,5,"red")    
    
    # be sure to add the obs to this list
    addToStaticObsList = [floor, obs1]
    
    for obs in addToStaticObsList:
        staticObsList.append(obs)

# stores and adds moving obstacles to movingObsList
def storeMovingObs():
    
    global movingObsList
    
    # make obstacles with the following arguments:
    # (initialX, initialY, width, height, color, speed, finalX, finalY)
    
    obs1 = movingObs(200,300,50,50,"red", 1, 0, 200)
    obs2 = movingObs(200,200,50,50,"red", 1, 300, 200)
    
    # be sure to add the obs to this list
    addToMovingObsList = [obs1, obs2]
    
    for obs in addToMovingObsList:
        movingObsList.append(obs)

# draws all moving obstacles stored in movingObsList
def drawObs():
    
    global movingObsList, staticObsList
    
    for obs in movingObsList:
        # calls draw() function in movingObs class
        obs.draw()
        
    for obs in staticObsList:
        # calls draw() function in staticObs class
        obs.draw()

# make obstacle slip like an ice floor
def slippingObsatcle():
    global x, y, velY, jumping, friction       
    rectX, rectH = 100, 550 # initial position
    rect = pygame.Surface((200, 15)) # size 50x50
    rect.fill((0,0,0)) # color black
    
    # print platform
    screen.blit(rect, (rectX, rectH))
    
    slow = friction
    # character stays on the platform and slips when pressed a or d
    if (x + char_width >= 100 and x <= 300 ) and (y + char_height >= 550 and y - char_width <= 525) and jumping == False:
        y = 500
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]: # allows the player to jump instead of sticking on the platform
            eventHandler()
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and x > 0: # player moves super fast to the left
            slow = friction + .005
            x -= 2*velX + slow
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x < CANVAS_WIDTH - char_width: # player moves super fast to the right
            slow = friction + .005
            x += 2*velX - slow

# --------------------------------------------------------------------- INITIAL FUNCTION CALLS
storeMovingObs()
storeStaticObs()

# ---------------------------------------------------------------------------------- GAME LOOP
running = True
while running:
    slippingObsatcle()

    # clear screen and redraw character at new position
<<<<<<< HEAD
    screen.fill((255, 255, 255))  
    pygame.draw.rect(screen, floor, (floor_x, floor_y, rect_width, rect_height))
    slippingObsatcle()
=======
    screen.fill((255, 255, 255))
>>>>>>> bedcb3c9a48245c8ba2648e8cb23e23c31626dd4
    screen.blit(resizedCookie, (x, y))  # prints character coordinate (x,y) on screen

    eventHandler()
    horizontalMove()
    verticalMove()
<<<<<<< HEAD
    drawMovingObs()

    clock.tick(120) # controls movement on a set fps
    pygame.display.flip() # show updated screen
=======
    slippingObsatcle()
    drawObs()
    
    clock.tick(120) # controls movement on a set fps
    pygame.display.update() # show updated
>>>>>>> bedcb3c9a48245c8ba2648e8cb23e23c31626dd4

#----------------------------------------------------------------------------------------------
pygame.quit()
sys.exit()

