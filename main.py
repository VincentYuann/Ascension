import pygame, sys, time
from audio import Music, SFX
from dialogueBox import DialogueBox
pygame.init()
pygame.mixer.init()
music = Music()
sfx = SFX()
gamePaused = False

# screen settings
pygame.display.set_caption('Ascension')
canvasWidth, canvasHeight = 600.0, 800.0
screen = pygame.display.set_mode((canvasWidth, canvasHeight))

# fps setting
tickSpeed = 60
clock = pygame.time.Clock()
startTimer = True

# ---------------------------------------------------------------------- CHARACTER VARIABLES
# character setting
charWidth, charHeight = 2239/47, 1468/23  # size of character
x, y = 0, 300  # initial position
prevX = 0
direction = "still"
velX, velY, accelY, friction = 4.5, 4, .3, .5  # horizontal and vertical speed
color = (0, 0, 0)  # character color

# initialize movement variables
jumping = False
holdingLeft = False
holdingRight = False
jumpingPower = 0
charging = False
falling = False
storedVelX = 0
bounceFactor = -.7
bounceCount = 0

# ending setting
fallingEnding = False
landingTimer = None

# ---------------------------------------------------------------------- TIMER
def timer():
    
    global seconds, minutes
    
    elapsedTime = pygame.time.get_ticks() - startTick
    
    totalSeconds = elapsedTime // 1000
    minutes = totalSeconds // 60
    seconds = totalSeconds % 60
    
    
    font = pygame.font.Font(None, 50)
    time_str = f"{minutes:02d}:{seconds:02d}" 
    text_surface = font.render(time_str, True, (255, 255, 255))
    
    screen.blit(text_surface, (250, 20))

# ---------------------------------------------------------------------- BUTTON MECHANICS
# Create a Button class
class Button:
    def __init__(self, x, y, width, height, color, text, font, text_color, alpha=128, radius=15):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.text = text
        self.font = font
        self.text_color = text_color
        self.alpha = alpha  # Transparency level (0 = fully transparent, 255 = fully opaque)
        self.radius = radius

        self.surface = pygame.Surface((width, height), pygame.SRCALPHA)

    def draw(self, screen):
        # Draw the semi-transparent surface
        screen.blit(self.surface, self.rect.topleft)

        # Draw the rounded rectangle on the surface
        pygame.draw.rect(self.surface, (*self.color, self.alpha), self.surface.get_rect(), border_radius=self.radius)

        # Render and draw the text
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
        # Blit the button surface onto the screen
        screen.blit(self.surface, self.rect.topleft)

    def is_pressed(self, pos):
        return self.rect.collidepoint(pos)

# Create a button instance
button_font = pygame.font.Font("freesansbold.ttf", 30)
color = (0, 0, 0)
text_color = (255, 255, 255)

buttonStart = Button(200, 550, 200, 50, color, 'Play', button_font, text_color, alpha = 30, radius = 100)
buttonExit = Button(200, 610, 200, 50, color, 'Exit', button_font, text_color, alpha = 30, radius = 100)

buttonStart_clicked = False  # Track if button is clicked
buttonExit_clicked = False  # Track if button is clicked
mouseHoverOn = False # Track if mouse is on the button

# ---------------------------------------------------------------------- TEXT MECHANICS
# Create a Text class
class Text :
    # constructor
    def __init__(self, message = "Pygame", x = 0, y = 0, color = (0,0,0), fontSize = 0):
        self.__x = x
        self.__y = y
        fontObj = pygame.font.Font("freesansbold.ttf", fontSize)
        self.__surface = fontObj.render(message, True, color)

    def getLocation(self):
        return (self.__x, self.__y)

    # draw() method implementation
    def draw(self, surface):
        surface.blit(self.__surface, self.getLocation())

titleTextShadow = Text('Ascension', 165, 155, (189, 125, 112), 50)
titleText = Text('Ascension', 175, 165, (240, 240, 240), 50)

goalShadow = Text('Goal of the Game', 55, 255, (203, 125, 112), 14)
goal = Text('Goal of the Game', 60, 260, (250, 250, 250), 14)
goal1 = Text('Your mission is to climb to the top by traveling through different maps.', 60, 290, (250, 250, 250), 14)
goal2 = Text('Each map brings you closer to the peak.', 60, 320, (250, 250, 250), 14)
goal3 = Text('Talk to NPCs along the way to learn more and enjoy the journey!', 60, 350, (250, 250, 250), 14)

moveShadow = Text('How to Move', 55, 405, (203, 125, 112), 14)
move = Text('How to Move', 60, 410, (250, 250, 250), 14)
move1 = Text('Use the left/right arrow keys or WASD to walk.', 60, 440, (250, 250, 250), 14)
move2 = Text('Use the space bar to jump.', 60, 470, (250, 250, 250), 14)
move3 = Text('Reach the edge of a map to move to the next area.', 60, 500, (250, 250, 250), 14)


# -------------------------------------------------------------- EVENT HANDLER

# handles events (pressing and releasing keys)
def eventHandler():
    global talkingToNPC, running, jumpingPower, jumping, velY, falling, buttonStart_clicked, buttonExit_clicked, gamePaused
                
    # detects which events are occuring
    for event in pygame.event.get():
        
        # closes the window when pressed x
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and not buttonStart_clicked and not buttonExit_clicked:
            # Check if the button is clicked
            if buttonStart.is_pressed(event.pos):
                buttonStart_clicked = True  # Button Start has been clicked
            elif buttonExit.is_pressed(event.pos):
                buttonExit_clicked = True # Button Exit has been clicked
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                gamePaused = not gamePaused
        
        if not gamePaused:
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
                        sfx.playJump()
                        
            # during dialogue, press space to unpause the game    
            if talkingToNPC:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        talkingToNPC = False
                    
# ---------------------------------------------------------------------- CHARACTER MECHANICS
                
# left and right character movement
def horizontalMove():
    global x, storedVelX, holdingLeft, holdingRight
    charNewX = x
    
    keys = pygame.key.get_pressed()
    holdingLeft = keys[pygame.K_a] or keys[pygame.K_LEFT]
    holdingRight = keys[pygame.K_d] or keys[pygame.K_RIGHT]
    
    # store movement direction to use after releasing
    if charging:
        if holdingLeft:
            storedVelX = -velX
        elif holdingRight:  
            storedVelX = velX
        else: 
            storedVelX = 0
    
    # uses stored direction
    elif jumping or falling:
        charNewX += storedVelX
    
    # move left and right on ground
    else:
        if holdingLeft:
            charNewX -= velX

        elif holdingRight:
            charNewX += velX
    
    # the character can't go off-screen
    charNewX = max(0, min(canvasWidth - charWidth + 1, charNewX))
    
    futureChar = pygame.Rect(charNewX, y, charWidth, charHeight)
    if not horizontalCollisions(futureChar):
        # if there are no collisions, player can move to new position
        x = charNewX

# checks if future player movement will hit obstacle horizontally and makes bounce in air
def horizontalCollisions(newChar):
    global x, storedVelX, bounceCount
    
    # player bounce off left or right canvas wall
    if (newChar.left <= 0 or newChar.right >= canvasWidth) and (jumping or falling):
        if bounceCount < 2:
            storedVelX *= bounceFactor # reduce and reverse velocity, apply bounce
            bounceCount += 1
        else:
            storedVelX = 0 # stop horizontal movement on second collision (can only bounce once)
    
    # if the player hits an obstacle horizontally
    index = newChar.collidelist(collisionList)
    if index > -1 and fallingEnding == False:
        obstacle = collisionList[index]
        # checks if collision was left or right
        if newChar.left < obstacle.right and newChar.left > obstacle.left:
            x = obstacle.right + 1
        elif newChar.right > obstacle.left and newChar.right < obstacle.right:
            x = obstacle.left - charWidth - 1
        
        # handles mid-air collisions
        if jumping or falling:
            if bounceCount < 2:
                storedVelX *= bounceFactor
                bounceCount += 1
                sfx.playCollision()
            else:
                storedVelX = 0 # stop horizontal movement on second collision (can only bounce once)
        return True
        
    return False

currentScreen = 4
maxScreens = 4

# applies jumping and gravity
def verticalMove():
    global jumpingPower, jumping, velY, y, charging, falling, x, charWidth, charHeight, currentScreen, bounceCount
    
    charNewY = y
    collision = False
    wasFalling = falling

    if not falling:
        bounceCount = 0
    
    # continuously charges jumping power when space is held
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and not falling:
        charging = True
        if jumpingPower < 14:
            jumpingPower += .3
    
    # automatically perform jump when fully charged
    if jumpingPower >= 14 and not falling:
        jumping = True
        velY = jumpingPower
        jumpingPower = 3
        sfx.playJump()

    # turns off gravity while jumping
    if jumping:
        charging = False
        falling = True
        charNewY -= velY
        velY -= accelY 
        if velY <= 0:
            jumping = False
    
    # gravity
    else:
        # Ending scene falling has no acceleration
        if fallingEnding:
            charNewY += 3
        else:
            velY += accelY 
            charNewY += velY

        
    # checks for vertical collisions
    newChar = pygame.Rect(x, charNewY, charWidth, charHeight)
    index = newChar.collidelist(collisionList)
    if (index > -1 and fallingEnding == False) or (index > -1 and currentScreen == 0 and y >= 600):

        obstacle = collisionList[index]
        obstacleObject = collisionObjectList[index]
        collision = True
        falling = False
                
        # checks if collision was above or below
        if newChar.bottom > obstacle.top and newChar.bottom < obstacle.bottom:
            
            velY = 0
            y = obstacle.top - charHeight + 1
            
            if wasFalling:
                sfx.playLand()
            
            # check for moving obstacle
            if isinstance(obstacleObject, movingObs):
                if obstacleObject.moveLeft == True:
                    x -= obstacleObject.speed
                elif obstacleObject.moveLeft == False:
                    x += obstacleObject.speed
                
            # check if its a slipping obstacle
            if index < len(slippingObsList[currentScreen]):
                
                # slip direction based on character direction
                if direction == "right":
                    x += 2 * velX
                elif direction == "left":
                    x -= 2 * velX

        elif newChar.top < obstacle.bottom and newChar.top > obstacle.top:
            falling = True
            velY = 0
            sfx.playCollision()
    
    if collision == True: # cannot bounce horizontally after vertical collision
        bounceCount += 1
        
    if collision == False:
        y = charNewY
    
    if y + .9 * charHeight < 0:
        if currentScreen < maxScreens:
            currentScreen += 1
            y = canvasHeight - charHeight  # move y to bottom of new screen
            updateCollisionList()
            
    elif y + .1 * charHeight >= canvasHeight:
        if currentScreen > 0:
            currentScreen -= 1
            y = 0  # move y to top of previous screen
            updateCollisionList()

def updatePrevXLocation():
    global prevX, x
    
    prevX = x

# finds if character moving left or right
def calculateHorizontalDirection():
    global x, direction, prevX

    changeInX = x - prevX
    
    if changeInX > 0:
        direction = "right"
    elif changeInX < 0:
        direction = "left"
    else:
        direction = "still"
        
#---------------------------------------------------------------------------------- OBSTACLES
# list storing moving obstacles
slippingObsList = [[], [], [], []]
movingObsList = [[], [], [], []]
staticObsList = [[], [], [], []]
collisionList = []
collisionObjectList = []

class staticObs:
    
    global collisionList
    
    # creates varables based on arguments
    def __init__(self, x, y, width, height, imagePath):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.image = pygame.image.load(imagePath).convert_alpha()
        visibleRect = self.image.get_bounding_rect() # get rectangle boundings ignoring the transparent pixels
        croppedImage = self.image.subsurface(visibleRect).copy() # get a copy of subsurface of the image file with the boundings ignoring the transparent pixels
        self.image = pygame.transform.scale(croppedImage, (width, height))
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        # creates rectangle for obstacle
        self.obs = pygame.Rect(self.x, self.y, self.width, self.height)
        collisionList.append(self.obs)
    # draws the rectangle and its movement
    def draw(self):

        # draws rectangle
        screen.blit(self.image, (self.x, self.y))

class movingObs:
    
    global collisionList
    
    # creates varables based on arguments
    def __init__(self, initialX, initialY, width, height, color, speed, finalX, finalY, imagePath):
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
        self.image = pygame.image.load(imagePath).convert_alpha()
        visibleRect = self.image.get_bounding_rect() # get rectangle boundings ignoring the transparent pixels
        croppedImage = self.image.subsurface(visibleRect).copy() # get a copy of subsurface of the image file with the boundings ignoring the transparent pixels
        self.image = pygame.transform.scale(croppedImage, (width, height))
        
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
        screen.blit(self.image, (self.x, self.y))
        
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

# stores and adds slipping obstacles to slippingObsList
def storeSlippingObs():
    global slippingObsList

    # resets list for that screen
    slippingObsList = [[], [], [], [], []]
    
    # make obstacles with the following arguments:
    # (x, y, width, height, image)
    
    # map 1
    obs1 = staticObs(150, 260, 120, 20, "images/slippery.png")
    screen0SlippingObsList = [obs1]
    for obs in screen0SlippingObsList:
        slippingObsList[0].append(obs)
        
    # map 2
    m2so1 = staticObs(330,100,50,370,"images/brickLong.png")
    m2so2 = staticObs(520,250,80,40,"images/brick1.png")
    screen1SlippingObsList = [m2so1, m2so2]
    for obs in screen1SlippingObsList:
        slippingObsList[1].append(obs)
        
    # map 4
    slip = staticObs(350, 600, 70, 500, "images/skypillarIce.png")
    screen0SlippingObsList = [slip]
    for obs in screen0SlippingObsList:
        slippingObsList[3].append(obs)

#     obs3 = staticObs(200,600,600,40,"images/slippery.png")
#     screen2SlippingObsList = [obs3]
#     for obs in screen2SlippingObsList:
#         slippingObsList[2].append(obs)

    
# stores and adds static obstacles to staticObsList
def storeStaticObs() :
    
    global staticObsList
    
    # resets list for that screen
    staticObsList = [[], [], [], [], []]
    
    # make obstacles with the following arguments:
    # (x, y, width, height, image)
    
    # map 1
    floor = staticObs(0,760,600,40,"images/platform3.png")
    obs1 = staticObs(350, 660, 100, 15, "images/rock1.png")
    obs2 = staticObs(100, 580, 100, 20, "images/rock1.png")   
    obs3 = staticObs(450, 500, 100, 20, "images/rock1.png")
    obs4 = staticObs(200, 420, 100, 20, "images/rock1.png")
    obs5 = staticObs(350, 340, 40, 15, "images/smallRock.png")  
    obs6 = staticObs(400, 180, 100, 20, "images/rock1.png")  
    obs7 = staticObs(250, 100, 100, 25, "images/smallRock.png")
    screen0StaticObsList = [floor, obs1, obs2, obs3, obs4, obs5, obs6, obs7]
    for obs in screen0StaticObsList:
        staticObsList[0].append(obs)
    
    # map 2
    # L shape obstacles
    m2o1 = staticObs(170,770,120,30,"images/brick1.png") 
    m2o2 = staticObs(300,620,40,180,"images/brickLong1.png")
    # other statics
    m2o3 = staticObs(180,440,150,30,"images/brick1.png") 
    m2o4 = staticObs(200,0,30,250,"images/brickLong1.png") # hanging rectangle
    m2o5 = staticObs(460,80,20,25,"images/brick1.png") # little square
    m2o6 = staticObs(0,75,100,30,"images/brick1.png")
    # roof
    m2o7 = staticObs(200,0,400,5,"images/brickRoof.png")

    screen1StaticObsList = [m2o1, m2o2, m2o3, m2o4, m2o5, m2o6, m2o7]
    for obs in screen1StaticObsList:
        staticObsList[1].append(obs)
    
    # map 3
    m3o1 = staticObs(150, 500, 60, 40, "images/sandBlock.png") 
    m3o2 = staticObs(400, 500, 120, 50, "images/sandBlock.png")
    m3o3 = staticObs(400, 100, 90, 30, "images/sandBlock.png") 
    m3o4 = staticObs(50, 100, 80, 30, "images/sandBlock.png")  
    m3o5 = staticObs(50, 300, 30, 200, "images/longSand.png")
  
    # automates adding obstacles for map 3
    m3objExists = True
    i = 1
    while m3objExists:
        m3obj = locals().get(f'm3o{i}')
        if m3obj:
            staticObsList[2].append(m3obj)
            i += 1
        else:
            m3objExists = False
    
    # map 4
    right1 = staticObs(550, 300, 80, 500, "images/skypillar3.png")
    right2 = staticObs(550, 55, 80, 120, "images/skypillar.png")
    left1 = staticObs(0, 300, 30, 20, "images/skyblock.png")
    left2 = staticObs(100, 710, 90, 30, "images/skyblock1.png")
    left3 = staticObs(220, 400, 20, 100, "images/skypillar2.png")
    left4 = staticObs(150, 200, 20, 60, "images/skypillar4.png")
    screen3StaticObsList = [right1, left1, left2, left3, left4, right2]
    for obs in screen3StaticObsList:
        staticObsList[3].append(obs)
        
    # map 5
    m5o1 = staticObs(0, 650, 400, 40, "images/glassblock.png")
    screen4StaticObsList = [m5o1]
    for obs in screen4StaticObsList:
        staticObsList[4].append(obs)
    
# stores and adds moving obstacles to movingObsList
def storeMovingObs():
    
    global movingObsList

    # resets list for that screen
    movingObsList = [[], [], [], [], []]
    
    # make obstacles with the following arguments:
    # (initialX, initialY, width, height, color, speed, finalX, finalY, image path)
    
    obs1 = movingObs(200,100,50,50,"red", 1, 200, 300, 'images/sandBlock.png')
    screen0MovingObsList = [obs1]
    for obs in screen0MovingObsList:
        movingObsList[0].append(obs)
    
    # map 2
    m2mo1 = movingObs(400,650,50,50,"green", 1.5, 500, 380, 'images/sandBlock.png')
    m2mo2 = movingObs(100,200,50,50,"green", 1.5, 100, 450, 'images/sandBlock.png')
    screen1MovingObsList = [m2mo1, m2mo2]
    for obs in screen1MovingObsList:
        movingObsList[1].append(obs)
     
    # map 3
    m3mo1 = movingObs(200,100,25,50,"red", 1, 225, 400, 'images/sandBlock.png')
    m3mo2 = movingObs(200,175,25,50,"red", 1, 500, 175, 'images/sandBlock.png')
    m3mo3 = movingObs(100,700,150,25,"red", 2, 400, 700, 'images/sandBlock.png')
    m3mo4 = movingObs(70,600,25,50,"red", 0.5, 500, 700, 'images/sandBlock.png')
    m3mo5 = movingObs(200,200,100,25,"red", 3, 500, 200, 'images/sandBlock.png')
    
    # automates adding obstacles for map 3
    m3objExists = True
    i = 1
    while m3objExists:
        m3obj = locals().get(f'm3mo{i}')
        if m3obj:
            movingObsList[2].append(m3obj)
            i += 1
        else:
            m3objExists = False
    
    # map 4
    one = movingObs(400,400,30,90,"red", 3.5, 450, 400, 'images/skypillar.png')
    two = movingObs(470,700,30,90,"red", 3.5, 520, 750, 'images/skypillar.png')
    screen3MovingObsList = [one, two]
    for obs in screen3MovingObsList:
        movingObsList[3].append(obs)
        
# draws all stored obstacles 
def drawObs():
    
    for obs in movingObsList[currentScreen]:
        # calls draw() function in movingObs class
        obs.draw()
    
    for obs in staticObsList[currentScreen]:
        obs.draw()
    
    for obs in slippingObsList[currentScreen]:
        obs.draw()

def updateCollisionList():
    global collisionList, collisionObjectList
    
    collisionList = []  # clear list of rects before adding new obstacles
    collisionObjectList = []  # list of obstacle instances
    for obs in slippingObsList[currentScreen]:
        collisionList.append(obs.obs)
        collisionObjectList.append(obs)
    for obs in staticObsList[currentScreen]:
        collisionList.append(obs.obs)
        collisionObjectList.append(obs)
    for obs in movingObsList[currentScreen]:
        collisionList.append(obs.obs)
        collisionObjectList.append(obs)

# -------------------------------------------------------- Background
# Load and scale the backgroundMenuPage image
backgroundMenuPage = pygame.transform.scale(pygame.image.load("images/menu.jpg").convert(), (canvasWidth, canvasHeight))

def updateScreen():
    global currentScreen, npcLists
    
    if currentScreen == 0:
        backgroundMap1 = pygame.transform.scale(pygame.image.load("images/hell.png").convert(), (canvasWidth, canvasHeight))
        screen.blit(backgroundMap1, (0,0))
            
    elif currentScreen == 1:
        backgroundMap2 = pygame.transform.scale(pygame.image.load("images/sewers.png").convert(), (canvasWidth, canvasHeight))
        screen.blit(backgroundMap2, (0,0))
            
    elif currentScreen == 2:
        backgroundMap3 = pygame.transform.scale(pygame.image.load("images/abandonedCastle.jpg").convert(), (canvasWidth, canvasHeight)) 
        screen.blit(backgroundMap3, (0,0))
            
    elif currentScreen == 3:
        backgroundMap4 = pygame.transform.scale(pygame.image.load("images/hollowSpires1.png").convert(), (canvasWidth, canvasHeight)) 
        screen.blit(backgroundMap4, (0,0))
    
    elif currentScreen == 4:
        backgroundMap4 = pygame.transform.scale(pygame.image.load("images/ending.JPG").convert(), (canvasWidth, canvasHeight)) 
        screen.blit(backgroundMap4, (0,0))

# ----------------------------------------------------NPC
npcCollisionList = []
npcList = []
talkingToNPC = False

# draws NPC sprite. controls sprite animation.
def drawNPCSprite(npcNum, spriteSheet, counter, x, y):
    global currentScreen
    
    npc = npcList[npcNum - 1][0]
    counter = npc.getCounter()
    
    # sprite animation for npc 1 (first map)
    if currentScreen == 0:
        if npcNum == 1:
            if counter < 250:
                screen.blit(spriteSheet, (x - 100, y - 125), (0, 0, 320, 320) )
            elif counter < 500:
                screen.blit(spriteSheet, (x - 100, y - 125), (320, 0, 320, 320) )
            elif counter < 520:
                screen.blit(spriteSheet, (x - 100, y - 125), (320 * 2, 0, 320, 320) )
            elif counter < 540:
                screen.blit(spriteSheet, (x - 100, y - 125), (320 * 3, 0, 320, 320) )
            elif counter < 580:
                screen.blit(spriteSheet, (x - 100, y - 125), (320 * 4, 0, 320, 320) )
            elif counter < 900:
                screen.blit(spriteSheet, (x - 100, y - 125), (320, 0, 320, 320) )
                
            if counter == 899:
                npc.resetCounter()

    # for npc2
    elif currentScreen == 1:
        if npcNum == 2:
            if counter < 250:
                screen.blit(spriteSheet, (x - 150, y - 140), (0, 320 * 2, 320, 320) )
            elif counter < 500:
                screen.blit(spriteSheet, (x - 150, y - 140), (0, 0, 320, 320) )
            elif counter < 750:
                screen.blit(spriteSheet, (x - 150, y - 140), (0, 320, 320, 320) )
                
            if counter == 749:
                npc.resetCounter()

    # for npc3
    elif currentScreen == 2:
        if npcNum == 3:
            if counter < 25:
                screen.blit(spriteSheet, (x, y), (0, 0, 40, 76)) # idel
            elif counter < 50:
                screen.blit(spriteSheet, (x, y), (40, 0, 40, 76)) # dot 1
            elif counter < 75:
                screen.blit(spriteSheet, (x, y), (80, 0, 40, 76)) # dot 2
            elif counter < 100:
                screen.blit(spriteSheet, (x, y), (120, 0, 40, 76)) # dot 3
            elif counter < 125:
                screen.blit(spriteSheet, (x, y), (160, 0, 40, 76)) # light bulb
                
            if counter == 124:
                npc.resetCounter()

    # for npc4
    elif currentScreen == 3:
        if npcNum == 4:
            if counter < 20:
                screen.blit(spriteSheet, (x, y), (0, 0, 60, 60) )
            elif counter < 40:
                screen.blit(spriteSheet, (x, y), (60, 0, 60, 60) )
            elif counter < 60:
                screen.blit(spriteSheet, (x, y), (120, 0, 60, 60) )
            elif counter < 80:
                screen.blit(spriteSheet, (x, y), (0, 60, 60, 60) )
            elif counter < 100:
                screen.blit(spriteSheet, (x, y), (60, 60, 60, 60) )
            elif counter < 120:
                screen.blit(spriteSheet, (x, y), (120, 60, 60, 60) )
            elif counter < 140:
                screen.blit(spriteSheet, (x, y), (0, 120, 60, 60) )
                
            if counter == 139:
                npc.resetCounter()

class NPC:
    # creates varables based on arguments
    def __init__(self, x, y, width, height, color, dialogue, npcNum, spriteSheet):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.dialogue = dialogue
        self.talked = False
        self.spriteSheet = pygame.image.load(f'characters/{spriteSheet}').convert_alpha()
        self.counter = 0
        self.npcNum = npcNum
        self.dialogueBox = DialogueBox(screen, dialogue, font)
        
        # load the NPC's sprite image
        # loads the image from the file path provided and # scale the image to match NPC's size
        self.image = pygame.transform.scale(pygame.image.load(f'characters/{spriteSheet}').convert_alpha(), (self.width, self.height))
        
        # create the Rect object (hitbox)
        self.rect = self.image.get_rect()  
        self.rect.topleft = (self.x, self.y)  # set initial position

        # create a separate Rect for collision detection
        self.npc = pygame.Rect(self.x, self.y, self.width, self.height)
        
    # draws the npc
    def draw(self):
        
        # hitbox
        if self.color != 'clear':
            pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        
        # calls the function to animate the sprite
        drawNPCSprite(self.npcNum, self.spriteSheet, self.counter, self.x, self.y)
        self.counter += 1
    
    def getCounter(self):
        return self.counter
    
    def resetCounter(self):
        self.counter = 0
    
    # prints npc dialogue
    def printDialogue(self):
        
        self.dialogueBox.update()
        self.dialogueBox.draw()
            
    def haveTheyTalked(self):
        return self.talked
    
    def alreadyTalked(self):
        self.talked = True
    
# draws all NPC
def drawNPC():
    # check if current map has NPCs
    if currentScreen < len(npcList) and npcList[currentScreen]:  
        for npc in npcList[currentScreen]:
            npc.draw()
           
def npcInteraction():
    global talkingToNPC, character, currentScreen
    
    # checks which npc was hit
    index = character.collidelist(npcCollisionList[currentScreen])
    # if no NPC is hit (index == -1), exit the function
    if index > -1:

        npc = npcList[currentScreen][0]
        # if npc was not talked to previously
        if npc.haveTheyTalked() == False:
            talkingToNPC = True
                
            # prints out dialogue until space bar is clicked
            # ensures the game is still running while character is paused  
            while talkingToNPC:
                eventHandler()
                updateScreen()
                drawObs()
                drawNPC()
                character = pygame.Rect(x, y, charWidth, charHeight)
                playerAnimation()
                npc.printDialogue()
                verticalMove()
                pygame.display.update()
                    
                # if red x on window is clicked, close the game
                if running == False:
                    pygame.quit()
                    sys.exit()
        
            npc.alreadyTalked()

def storeNPC():
    global npcCollisionList, npcList

    # clear existing lists
    npcList = [] 
    npcCollisionList = []  
    
    # make NPC with the following arguments:
    # ( npc x position, npc y position, npc width, npc height, npc color,
    #   dialogue, fontSize, fontColor,
    #   textBoxColor, text x position, text y position, npcNum, spriteSheet )

    npc1 = NPC(100,700,30,50,'clear', 'Still, you rise. Is it ignorance? Or arrogance? The fall did not kill you. No, something far greater cast you down. Climb, if you wish to know why. But the sky will not welcome you.', 1, 'npc1.png')

    npc2 = NPC(200,650,60,100,'clear', "You stink of regret. You poisoned them. With words, with promises. And when the plague, famine, and sickness took hold, you neglected them. You sealed them away, left them to fester, to drown in their own filth. They cried your name and pleaded for salvation, but your walls stood high, your doors shut tight. Tell me, do you still hear their echoes? The wails from beneath and the sound of fists upon the gates?", 2, 'npc2.png')
   
    npc3 = NPC(300, 500, 40, 76, 'clear', "This place was your kingdom. These were your people. Once, they flourished beneath your rule. A golden age, they called it. They built statues in your name, sang praises to the heavens for their blessed king. Wealth changed you, and your reign weakened. And when the rival nations saw opportunity lay siege to our capitol, when the walls trembled and the flames rose, where were you when the people needed your leadership the most? Did your throne protect them? Did your crown shield them from the sword? You fled. Left them to die in the streets, while you sought refuge in the shadows. A coward in a king’s mantle.", 3, 'Namless Knight spritesheet.png')
    
    npc4 = NPC(-7,240,30,50,'clear', "A king does not forsake his people, but you’ve failed to bear the true weight of kingship, and the Divine do not forget. You have come far and you know what awaits? Did you hope for absolution? For the gates to part? Tell me, did they have such luxury when you turned away? Did the plague victims bargain? Did the dying soldiers plead? Did the burning city whisper apologies to the dead? You were denied. You are the exile of heaven, the wretched who would not kneel. Climb, if you wish for redemption", 4, 'NPC4.png')

    # create a list where each index corresponds to a map 
    npcList = [
        [npc1],  # Map 1
        [npc2],  # Map 2
        [npc3],  # Map 3
        [npc4],   # Map 4
        [] # Map 5 cutscene no NPC
    ]
    
    npcCollisionList = [
        [npc1],  # Map 1
        [npc2],  # Map 2
        [npc3],  # Map 3
        [npc4],   # Map 4
        [] # Map 5 cutscene no NPC
    ]
    
    # create proper collision rects for all NPCs
    npcCollisionList = [
        [pygame.Rect(npc.x, npc.y, npc.width, npc.height) for npc in map_npcs] 
        for map_npcs in npcList
    ]

# player sprites
jumpingLeft = pygame.image.load("characters/jumpingToTheLeft.png").convert_alpha()
jumpingRight = pygame.image.load("characters/jumpingToTheRight.png").convert_alpha()
walkingLeft = pygame.image.load("characters/walkingToTheLeft.png").convert_alpha()
walkingRight = pygame.image.load("characters/walkingToTheRight.png").convert_alpha()
notMoving = pygame.image.load("characters/afk.png").convert_alpha()

jumpingLeftResized = pygame.transform.scale_by(jumpingLeft, 0.4)
jumpingRightResized = pygame.transform.scale_by(jumpingRight, 0.4)
walkingLeftResized = pygame.transform.scale_by(walkingLeft, 0.4)
walkingRightResized = pygame.transform.scale_by(walkingRight, 0.4)
notMovingResized = pygame.transform.scale_by(notMoving, 0.4)

# animation variables
frameIndex = 0
lastFrameTime = time.time()
prevDirection = "left"

def playerAnimation():
    
    global frameIndex, lastFrameTime, prevDirection, velY
    
    frameDelay = 10
    frameCount = 10
    frameWidth = 140
    frameHeight = 150
    
    if jumping or falling:
        frameDelay = 0.1
        frameCount = 8
    
    else: # walking
        frameDelay = 0.15
        frameCount = 4
        
    currentTime = time.time()
    if currentTime - lastFrameTime >= frameDelay:
        frameIndex = (frameIndex + 1) % frameCount  # loop back to 0 after last frame
        lastFrameTime = currentTime
    
    # moving right
    if direction == "right":
        if jumping or falling:
            frameRect = (frameIndex * frameWidth, 0, frameWidth, frameHeight)
            screen.blit(jumpingRightResized, (x-50, y-60), area=frameRect)
        elif holdingRight:
            frameRect = (frameIndex * frameWidth, 0, frameWidth, frameHeight)
            screen.blit(walkingRightResized, (x-50, y-60), area=frameRect)
            if velY == 0:
                sfx.playWalk()
        else:
            frameRect = (frameWidth, 0, frameWidth, frameHeight)
            screen.blit(notMovingResized, (x-50, y-60), area=frameRect)
        prevDirection = "right"
    
    # moving left
    elif direction == "left":
        if jumping or falling:
            frameRect = (frameIndex * frameWidth, 0, frameWidth, frameHeight)
            screen.blit(jumpingLeftResized, (x-50, y-60), area=frameRect)
        elif holdingLeft:
            frameRect = (frameIndex * frameWidth, 0, frameWidth, frameHeight)
            screen.blit(walkingLeftResized, (x-50, y-60), area=frameRect)
            if velY == 0:
                sfx.playWalk()
        else:
            frameRect = (0, 0, frameWidth, frameHeight)
            screen.blit(notMovingResized, (x-50, y-60), area=frameRect)
        prevDirection = "left"
    
    # not moving left or right
    else:
        # vertical jump
        if jumping or falling:
            if prevDirection == "right":
                frameRect = (frameWidth, 0, frameWidth, frameHeight)
                screen.blit(notMovingResized, (x-50, y-60), area=frameRect)
            elif prevDirection == "left":
                frameRect = (0, 0, frameWidth, frameHeight)
                screen.blit(notMovingResized, (x-50, y-60), area=frameRect)
        
        # preparing to jump
        elif charging:
            if holdingRight:
                frameRect = (frameWidth, 0, frameWidth, frameHeight/1.3)
                screen.blit(walkingRightResized, (x-50, y-50), area=frameRect)
            elif holdingLeft:
                frameRect = (frameWidth, 0, frameWidth, frameHeight/1.3)
                screen.blit(walkingLeftResized, (x-50, y-50), area=frameRect)
            else:
                if prevDirection == "right":
                    frameRect = (frameWidth, 0, frameWidth, frameHeight/1.3)
                    screen.blit(notMovingResized, (x-50, y-50), area=frameRect)
                elif prevDirection == "left":
                    frameRect = (0, 0, frameWidth, frameHeight/1.3)
                    screen.blit(notMovingResized, (x-50, y-50), area=frameRect)
                
        # attempting to walk
        elif holdingRight:
            frameRect = (frameIndex * frameWidth, 0, frameWidth, frameHeight)
            screen.blit(walkingRightResized, (x-50, y-60), area=frameRect)
            if velY == 0:
                sfx.playWalk()
        elif holdingLeft:
            frameRect = (frameIndex * frameWidth, 0, frameWidth, frameHeight)
            screen.blit(walkingLeftResized, (x-50, y-60), area=frameRect)
            if velY == 0:
                sfx.playWalk()
        
        # not touching anything
        elif prevDirection == "right":
            frameRect = (frameWidth, 0, frameWidth, frameHeight)
            screen.blit(notMovingResized, (x-50, y-60), area=frameRect)
        elif prevDirection == "left":
            frameRect = (0, 0, frameWidth, frameHeight)
            screen.blit(notMovingResized, (x-50, y-60), area=frameRect)

def BGMs():
    music.setMusicVol(.6)
    
    if not buttonStart_clicked and music.currentTrack() != "menu":
        music.playMenu()
    
    elif buttonStart_clicked:
        if fallingEnding:
         if music.currentTrack() != "map5":
            music.playMap5()
        elif currentScreen == 0 and music.currentTrack() != "map1":
            music.playMap1()
        elif currentScreen == 1 and music.currentTrack() != "map2":
            music.playMap2()
        elif currentScreen == 2 and music.currentTrack() != "map3":
            music.playMap3()
        elif currentScreen == 3 and music.currentTrack() != "map4":
            music.playMap4()
        elif currentScreen == 4 and music.currentTrack() != "map5":
            music.playMap5()

font = pygame.font.SysFont(None, 28)
        
# --------------------------------------------------------------------- INITIAL FUNCTION CALLS
storeSlippingObs()
storeMovingObs()
storeStaticObs()
storeNPC()
updateCollisionList()
endingCredit = DialogueBox(screen, ' ---- Credits ----  Alvin Cheung Vincent Yuan Tim Huang Abby Li ', font, 175, 160, 20, 30)

# ---------------------------------------------------------------------------------- GAME LOOP
running = True
while running:
    screen.blit(backgroundMenuPage, (0, 0))
    BGMs()
    eventHandler()

    # If the button was clicked, continue with game logic
    if buttonStart_clicked:
        if not gamePaused:
            # clear screen and redraw character at new position
            if startTimer == True:
                startTick = pygame.time.get_ticks()
                startTimer = False

            updateScreen()
            timer()
            updatePrevXLocation()
            verticalMove()
            horizontalMove()
            calculateHorizontalDirection()
            character = pygame.Rect(x, y, charWidth, charHeight)
            playerAnimation()

        if currentScreen == 4:
            #if colliderate:
            gateRect = pygame.Rect(0, 0, 240, 290)
            gateRect.center = (300, 230) # Reposition the rect from its center
            gate = pygame.image.load("images/gate.png").convert_alpha()
            gateOpen = pygame.transform.scale(gate.subsurface(0, 0, 360, 320), gateRect.size)
            gateClose = pygame.transform.scale(gate.subsurface(0, 360, 360, 320), gateRect.size)
            
            # See if the character touches the gate
            if gateRect.colliderect(character):
                fallingEnding = True
            
            # Activate ending
            if fallingEnding: 
                screen.blit(gateClose, gateRect) # If ending is true, close the gate and let the character fall
            else:
                screen.blit(gateOpen, gateRect) # If ending isn't triggered, keep the gate open
                  
        # Falling scene disables obstacle and NPC interactions with the character
        if fallingEnding:
            if currentScreen == 4 or currentScreen == 3 or currentScreen == 2 or currentScreen == 1 or currentScreen == 0:
                endingCredit.update()
                endingCredit.draw()
                print(1)
            if currentScreen == 0:
                floor = pygame.transform.scale(pygame.image.load("images/platform3.png").convert_alpha(), (600, 40))
                floorRect = gate.get_rect(topleft = (0, 760))
                screen.blit(floor, floorRect)
                
                # See if the character touches the gate
                if gateRect.colliderect(character):
                    fallingEnding = True
                
                # Activate ending
                if fallingEnding: 
                    screen.blit(gateClose, gateRect) # If ending is true, close the gate and let the character fall
                else:
                    screen.blit(gateOpen, gateRect) # If ending isn't triggered, keep the gate open
                
                playerAnimation()
                  
            # Falling scene disables obstacle and NPC interactions with the character
            if fallingEnding:
                if currentScreen == 0:
                    floor = pygame.transform.scale(pygame.image.load("images/platform3.png").convert_alpha(), (600, 40))
                    floorRect = gate.get_rect(topleft = (0, 760))
                    screen.blit(floor, floorRect)
                    
                    # Ending scene endings when the character reaches the bottom of map 1
                    if y + charHeight >= 760:
                        # Count time when the character lands
                        if landingTimer == None:
                            landingTimer = seconds
                            # Sound effect of the body slamming on the ground
                            sfx.playMudCollide()
                        
                        # Make a black screen
                        fadeScreen = pygame.Surface((canvasWidth, canvasHeight), pygame.SRCALPHA)
                        fadeScreen.fill((0, 0, 0))
                        
                        # If current time has passed enough seconds, restart the game
                        if (seconds - landingTimer) > 5:
                            landingTimer = None
                            fallingEnding = False
                            
                            for alpha in range (255, -1, -1): # Range(start, end, step) -1 step means subtracting
                                fadeScreen.set_alpha(alpha)
                                updateScreen()
                                timer()
                                updatePrevXLocation()
                                verticalMove()
                                horizontalMove()
                                calculateHorizontalDirection()
                                playerAnimation()
                                screen.blit(floor, floorRect)
                                screen.blit(fadeScreen, (0, 0))
                                pygame.display.update()
                                pygame.time.delay(15)
                        else:     
                            # Fade in the black screen when the character lands on the ground
                            for alpha in range (0, 255):
                                fadeScreen.set_alpha(alpha)
                                updateScreen()
                                timer()
                                updatePrevXLocation()
                                verticalMove()
                                horizontalMove()
                                calculateHorizontalDirection()
                                playerAnimation()
                                screen.blit(floor, floorRect)
                                screen.blit(fadeScreen, (0, 0))
                                pygame.display.update()
                                pygame.time.delay(10)
                            pygame.time.delay(4000)
            else:
                drawObs()
                drawNPC()
                npcInteraction()
                
        if gamePaused:
            overlay = pygame.Surface((canvasWidth, canvasHeight), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 128)) 
            screen.blit(overlay, (0,0))

            pauseFont = pygame.font.Font("freesansbold.ttf", 60)
            pauseTextSurface = pauseFont.render("PAUSED", True, (255, 255, 255))
            pauseTextRect = pauseTextSurface.get_rect(center=(canvasWidth / 2, canvasHeight / 2))
            screen.blit(pauseTextSurface, pauseTextRect)
        
    # Only draw the button if it hasn't been clicked
    if not buttonStart_clicked:
        buttonStart.draw(screen)
        buttonExit.draw(screen)
        titleTextShadow.draw(screen)
        titleText.draw(screen)
        goalShadow.draw(screen)
        goal.draw(screen)
        goal1.draw(screen)
        goal2.draw(screen)
        goal3.draw(screen)
        moveShadow.draw(screen)
        move.draw(screen)
        move1.draw(screen)
        move2.draw(screen)
        move3.draw(screen)
        
        # Makes a clicking sound when the mouse is covering on the menu buttons
        clickSound = pygame.mixer.Sound("audios/clickSound.wav")
        if buttonStart.is_pressed(pygame.mouse.get_pos()) or buttonExit.is_pressed(pygame.mouse.get_pos()):
            if not mouseHoverOn:
                clickSound.play()
                mouseHoverOn = True # Set hover to true to prevent the sound to repeat until the mouse is off the button
        else:
            mouseHoverOn = False
            
    # If exit button has been clicked, end the game
    if buttonExit_clicked:
        pygame.quit()
        sys.exit()
    
    clock.tick(tickSpeed)  # controls movement on a set fps
    pygame.display.update()  # show updated

#----------------------------------------------------------------------------------------------
pygame.quit()
sys.exit()
