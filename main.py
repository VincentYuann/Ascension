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
charWidth, charHeight = 2239/25, 1468/25  # size of character
x, y = 400.0, 600.0  # initial position
velX, velY, accelY, friction = 4, 5, .3, .03  # horizontal and vertical speed
color = (0, 0, 0)  # character color

# floor
floor_x, floor_y = 0, 760
rect_width, rect_height = 600, 40
floor = (0, 0, 0) # color of the floor 
=======
charWidth, charHeight = 2239 / 25, 1468 / 25  # size of character
x, y = 400.0, 600.0  # initial position
velX, velY, accelY = 5, 5, .3  # horizontal and vertical speed
>>>>>>> 80087a4 (movement mechanics is similar to jump king, collisions need work)

# jump settings
jumping = False
jumpingPower = 0
charging = False
falling = False
storedVelX = 0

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
                jumpingPower = 2
   
        # jumps when space is released
        if event.type == pygame.KEYUP and jumping == False:
            if event.key == pygame.K_SPACE:
                jumping = True
                velY  = jumpingPower

# left and right character movement
def horizontalMove():
    global x, storedVelX
    
    keys = pygame.key.get_pressed()
    holdingLeft = keys[pygame.K_a] or keys[pygame.K_LEFT]
    holdingRight = keys[pygame.K_d] or keys[pygame.K_RIGHT]
    
    # set the movement direction while charging jump
    if charging:
        if holdingLeft:  
            storedVelX = -velX
        elif holdingRight:  
            storedVelX = velX
        else: # jump vertically if no horizontal movement keys are pressed
            storedVelX = 0
    
    if (jumping or falling) and 0 < x < canvasWidth - charWidth:
        x += storedVelX
        
    elif not charging:
        if holdingLeft and x > 0:  
            x -= velX
        if holdingRight and x < canvasWidth - charWidth:  
            x += velX
<<<<<<< HEAD
=======
    
>>>>>>> 80087a4 (movement mechanics is similar to jump king, collisions need work)

# applies jumping and gravity
def verticalMove(deltaTime):
    global jumpingPower, jumping, velY, y, charging, falling

    # continuously charges jumping power when space is heldd
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        charging = True
        if jumpingPower < 14:
            jumpingPower += .3 * deltaTime # scale jump charge with time
    
    # automatically perform jump when fully charged
    if jumpingPower >= 14 and not jumping and not falling:
        jumping = True
        velY = jumpingPower
        jumpingPower = 0 

    # turns off gravity while jumping
    if jumping:
        charging = False
        y -= velY * deltaTime
        if velY > 0: # gradually slows the jump
            velY -= accelY * deltaTime
        if velY <= 0: # gravity is turned on when character stops moving up
            jumping = False
            falling = True
    
    # gravity
    elif y + charHeight < canvasHeight:
        velY += accelY * deltaTime
        y += velY * deltaTime
    else:
        velY = 1
        y = canvasHeight - charHeight # y coord equals to the top edge of the character box
        falling = False
        
# collision detection for landing on a platform
def checkFallingCollision():
<<<<<<< HEAD
    global y, velY, falling
=======
    global y, velY, falling, accelY
>>>>>>> 80087a4 (movement mechanics is similar to jump king, collisions need work)
    
    for obstacle in staticObsList:
        if obstacle.y < y + charHeight < obstacle.y + obstacle.height and x + charWidth > obstacle.x and x < obstacle.x + obstacle.width:
            if falling:  # only land if falling
                y = obstacle.y - charHeight
                velY = 0
                falling = False

def checkHeadCollision():
    pass
<<<<<<< HEAD
=======

def checkHorizontalCollision(newX, newY):
    for obstacle in staticObsList:
        if obstacle.x < newX + charWidth and newX < obstacle.x + obstacle.width:
            if obstacle.y < newY + charHeight and newY < obstacle.y + obstacle.height:
                return True  # collision detected
    return False

>>>>>>> 80087a4 (movement mechanics is similar to jump king, collisions need work)

def checkHorizontalCollision(newX, newY):
    for obstacle in staticObsList:
        if obstacle.x < newX + charWidth and newX < obstacle.x + obstacle.width:
            if obstacle.y < newY + charHeight and newY < obstacle.y + obstacle.height:
                return True  # collision detected
    return False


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
    if (x + charWidth >= 100 and x <= 300 ) and (y + charHeight >= 550 and y - charWidth <= 525) and jumping == False:
        y = 500
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]: # allows the player to jump without sticking on the platform
            eventHandler()
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and x > 0: # player moves super fast to the left
            slow = friction + .005
            x -= 2*velX + slow
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x < canvasWidth - charWidth: # player moves super fast to the right
            slow = friction + .005
            x += 2*velX - slow

# --------------------------------------------------------------------- INITIAL FUNCTION CALLS
storeMovingObs()
storeStaticObs()

# ---------------------------------------------------------------------------------- GAME LOOP
<<<<<<< HEAD
=======

>>>>>>> 80087a4 (movement mechanics is similar to jump king, collisions need work)
previousTime = pygame.time.get_ticks()
running = True
while running:
    
    currentTime = pygame.time.get_ticks()
    changeInTime = (currentTime - previousTime) / 16.67  # Normalize based on 60 FPS
    previousTime = currentTime
<<<<<<< HEAD

=======
    
>>>>>>> 80087a4 (movement mechanics is similar to jump king, collisions need work)
    # clear screen and redraw character at new position
    screen.fill((255, 255, 255))  
    pygame.draw.rect(screen, floor, (floor_x, floor_y, rect_width, rect_height))
    screen.blit(resizedCookie, (x, y))  # prints character coordinate (x,y) on screen

    eventHandler()
    horizontalMove()
    verticalMove(changeInTime)
    slippingObsatcle()
    drawObs()
<<<<<<< HEAD
    checkFallingCollision()
=======
    # checkFallingCollision()
>>>>>>> 80087a4 (movement mechanics is similar to jump king, collisions need work)
    
    clock.tick(120) # controls movement on a set fps
    pygame.display.update() # show updated

#----------------------------------------------------------------------------------------------
pygame.quit()
sys.exit()

