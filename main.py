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
charWidth, charHeight = 2239/25, 1468/25  # size of character
x, y = 400.0, 600.0  # initial position
velX, velY, accelY, friction = 4, 5, .3, .5  # horizontal and vertical speed
color = (0, 0, 0)  # character color

# jump settings
jumping = False
jumpingPower = 0
charging = False
falling = False
storedVelX = 0

# image character
cookie = pygame.image.load("images/cookie.jpg")
resizedCookie = pygame.transform.scale(cookie, (charWidth, charHeight))
character = pygame.Rect(x, y, charWidth, charHeight)

# ---------------------------------------------------------------------- CHARACTER MECHANICS
# handles events (pressing and releasing keys)
def eventHandler():
    global running, jumpingPower, jumping, velY, falling

    # detects which events are occuring
    for event in pygame.event.get():
        # closes the window when pressed x
        if event.type == pygame.QUIT:
            running = False
         
        if falling == False: 
            # starts the jump charging when space is pressed
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not jumping:
                    jumpingPower = 3
       
            # jumps when space is released
            if event.type == pygame.KEYUP and not jumping:
                if event.key == pygame.K_SPACE:
                    jumping = True
                    velY  = jumpingPower
                    jumpingPower = 3

# left and right character movement
def horizontalMove():
    global x, storedVelX, velX, y, charWidth, charHeight
    
    charNewX = x
    collision = False
    
    keys = pygame.key.get_pressed()
    holdingLeft = keys[pygame.K_a] or keys[pygame.K_LEFT]
    holdingRight = keys[pygame.K_d] or keys[pygame.K_RIGHT]
    
    if charging:
        if holdingLeft:  
            storedVelX = -velX
        elif holdingRight:  
            storedVelX = velX
        else: 
            storedVelX = 0
    
    if jumping or falling:
        newX = x + storedVelX
    else:
        if holdingLeft:
            newX = x - velX
        elif holdingRight:
            newX = x + velX
        else:
            newX = x
    
    if x <= 0 or x >= canvasWidth - charWidth:
        storedVelX = -storedVelX  # Bounce off walls
        x = max(0, min(canvasWidth - charWidth, x))

    if (jumping or falling) and 0 < x < canvasWidth - charWidth:
        x += storedVelX
        
    elif not charging:
        if holdingLeft and x > 0:
            charNewX -= velX
        if holdingRight and x < canvasWidth - charWidth:
            charNewX += velX
    
    # checks if future player movement will hit obstacle horizontally
    # if there is collisions, then player cannot move to desired position
    newChar = pygame.Rect(charNewX, y, charWidth, charHeight)
    for obstacle in collisionList:
        if obstacle.colliderect(newChar):
            collision = True
            # checks if collision was left or right
            if newChar.left < obstacle.right and newChar.left > obstacle.left:
                x = obstacle.right + 1
            elif newChar.right > obstacle.left and newChar.right < obstacle.right:
                x = obstacle.left - charWidth - 1
                break
            
    # if there are no collisions, then player can move to new position
    if collision == False:
        x = charNewX
            
# applies jumping and gravity
def verticalMove():
    global jumpingPower, jumping, velY, y, charging, falling, x, charWidth, charHeight
    
    charNewY = y
    collision = False

    # continuously charges jumping power when space is heldd
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and not falling:
        charging = True
        if jumpingPower < 14:
            jumpingPower += .3 # scale jump charge with time
    
    # automatically perform jump when fully charged
    if jumpingPower >= 14 and not falling:
        jumping = True
        velY = jumpingPower
        jumpingPower = 3

    # turns off gravity while jumping
    if jumping:
        charging = False
        falling = True
        charNewY -= velY
        velY -= accelY 
        if velY <= 0:
            jumping = False
    
    # gravity
    elif y + charHeight < canvasHeight:
        velY += accelY 
        charNewY += velY
        
        # if there are obstacles below, make falling false
        newChar = pygame.Rect(x, charNewY, charWidth, charHeight)
        for obstacle in collisionList:
            if obstacle.colliderect(newChar):
                if newChar.bottom > obstacle.top and newChar.bottom < obstacle.bottom:
                    falling = False
                    break
        
    else:
        velY = 1
        charNewY = canvasHeight - charHeight # y coord equals to the top edge of the character box
        falling = False
        
    # checks for vertical collisions
    newChar = pygame.Rect(x, charNewY, charWidth, charHeight)
    for obstacle in collisionList:
        if obstacle.colliderect(newChar):
            collision = True
            
            # checks if collision was above or below
            if newChar.bottom > obstacle.top and newChar.bottom < obstacle.bottom:
                y = obstacle.top - charHeight + 1
            elif newChar.top < obstacle.bottom and newChar.top > obstacle.top:
                velY = 0
            break
        
    if collision == False:
        y = charNewY 
#---------------------------------------------------------------------------------- OBSTACLES
# list storing moving obstacles
movingObsList = []
staticObsList = []
collisionList = []

class staticObs:
    
    # creates varables based on arguments
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        
        # creates rectangle for obstacle
        self.obs = pygame.Rect(self.x, self.y, self.width, self.height)
        collisionList.append(self.obs)
    # draws the rectangle and its movement
    def draw(self):

        # draws rectangle
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))

class movingObs:
    
    global collisionList
    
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
            
        if initialY > finalY:
            self.moveUp = True
        else:
            self.moveUp = False
        
        # creates rectangle for obstacle
        self.obs = pygame.Rect(self.x, self.y, self.width, self.height)
        collisionList.append(self.obs)
    
    # draws the rectangle and its movement
    def draw(self):
        
        collisionList.remove(self.obs)
        self.obs = pygame.Rect(self.x, self.y, self.width, self.height)
        collisionList.append(self.obs)
        
        # draws rectangle
        pygame.draw.rect(screen, self.color, self.obs)
        
        # horizontal obstacle movement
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
        
        # vertical obstacle movement
        if self.initialY > self.finalY:
            
            if self.moveUp == True:
                # moves up if current position is below final position
                if self.y > self.finalY:
                    self.y -= self.speed
                else:
                    self.moveUp = False      
            else:
                # moves down if current position above final position
                if self.y < self.initialY:
                    self.y += self.speed
                else:
                    self.moveUp = True
                    
        else:
            if self.moveUp == False:
                # moves down if current position above final position
                if self.y < self.finalY:
                    self.y += self.speed
                else:
                    self.moveUp = True      
            else:
                # moves up if current position is below final position
                if self.y > self.initialY:
                    self.y -= self.speed
                else:
                    self.moveUp = False
                    
# stores and adds static obstacles to staticObsList
def storeStaticObs() :
    
    global staticObsList
    
    # make obstacles with the following arguments:
    # (x, y, width, height, color)
    
    floor = staticObs(0,760,600,40,"black")
    obs1 = staticObs(500,500,30,10,"black")
    obs2 = staticObs(678,300,50,10,"black")    
    obs3 = staticObs(300,275,90,10,"black")
    obs4 = staticObs(320,440,85,10,"black")
    obs5 = staticObs(100,184,25,10,"black")    
    obs6 = staticObs(150,382,45,10,"black")    
    obs7 = staticObs(375,153,20,10,"black")    

    
    # be sure to add the obs to this list
    addToStaticObsList = [floor, obs1, obs2, obs3, obs4, obs5, obs6, obs7]
    
    for obs in addToStaticObsList:
        staticObsList.append(obs)

# stores and adds moving obstacles to movingObsList
def storeMovingObs():
    
    global movingObsList
    
    # make obstacles with the following arguments:
    # (initialX, initialY, width, height, color, speed, finalX, finalY)
    
    obs1 = movingObs(200,100,50,50,"red", 1, 200, 300)
    obs2 = movingObs(200,200,50,50,"red", 1, 300, 200)
    obs3 = movingObs(100,700,50,50,"red", 2, 400, 700)
    
    # be sure to add the obs to this list
    addToMovingObsList = [obs1, obs2, obs3]
    
    for obs in addToMovingObsList:
        movingObsList.append(obs)

# draws all obstacles stored in movingObsList and staticObsList
def drawObs():
    
    global movingObsList, staticObsList
    
    for obs in movingObsList:
        # calls draw() function in movingObs class
        obs.draw()
        
    for obs in staticObsList:
        # calls draw() function in staticObs class
        obs.draw()

<<<<<<< HEAD
# # make obstacle slip like an ice floor
# def slippingObsatcle():
#     global x, y, velY, jumping, friction       
#     rectX, rectH = 100, 550 # initial position
#     rect = pygame.Surface((200, 15)) # size 50x50
#     rect.fill("green") # color black
#     
#     # print platform
#     screen.blit(rect, (rectX, rectH))
#     
#     slow = friction
#     # character stays on the platform and slips when pressed a or d
#     if (x + charWidth >= 100 and x <= 300 ) and (y + charHeight >= 550 and y - charWidth <= 525) and jumping == False:
#         y = 500
#         keys = pygame.key.get_pressed()
#         if keys[pygame.K_SPACE]: # allows the player to jump without sticking on the platform
#             eventHandler()
#         if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and x > 0: # player moves super fast to the left
#             slow = slow + (friction + .1)
#             x -= 3*velX + slow
#         if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x < canvasWidth - charWidth: # player moves super fast to the right
#             slow = slow + (friction + .1)
#             x += 3*velX - slow
=======
# make obstacle slip like an ice floor
def slippingObsatcle():
    global x, y, velY, jumping, falling, friction       
    rectX, rectH = 100, 550 # initial position
    rect = pygame.Surface((200, 15)) # size 50x50
    rect.fill("green") # color black
    
    # print platform
    screen.blit(rect, (rectX, rectH))
    
    slow = friction
    # character stays on the platform and slips when pressed a or d
    if (x + charWidth >= 100 and x <= 300 ) and (y + charHeight >= 550 and y - charWidth <= 525 and jumping == False):
        if jumping == False: # only stays on platform when not jumping
            y = 500
            print(jumping)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]: # allows the player to jump without sticking on the platform
            eventHandler()
        if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and x > 0: # player moves super fast to the left
            slow += (friction + .1)
            x -= 3*velX + slow
        if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x < canvasWidth - charWidth: # player moves super fast to the right
            slow += slow + (friction + .1)
            x += 3*velX - slow
>>>>>>> 5275a37 (added a tragic storyline and map theme for now. more will be adjusted in the future based on team discussion.)

def checkCollision():
    if character.collidelist(collisionList):
        pass
# --------------------------------------------------------------------- INITIAL FUNCTION CALLS
storeMovingObs()
storeStaticObs()

# ---------------------------------------------------------------------------------- GAME LOOP
running = True
while running:


    # clear screen and redraw character at new position
    screen.fill((255, 255, 255))  

    # creates character
    character = pygame.Rect(x, y, charWidth, charHeight)
    pygame.draw.rect(screen, "blue", character)
    
    eventHandler()
    horizontalMove()
    verticalMove()
#     slippingObsatcle()
    drawObs()

    
    clock.tick(120) # controls movement on a set fps
    pygame.display.update() # show updated

#----------------------------------------------------------------------------------------------
pygame.quit()
sys.exit()


