import pygame
pygame.mixer.init()

class Music:
    def __init__(self):
        # Load music (just one at a time)
        self.__menu = "audios/menu.mp3"
        self.__map1 = "audios/map1.mp3"
        self.__map2 = "audios/map2.mp3"
        self.__map3 = "audios/map3.mp3"
        self.__map4 = "audios/map4.mp3"
        self.__map5 = "audios/map5 - Song of Despair.mp3"
        self.__currentTrack = ""
    
    def currentTrack(self):
        return self.__currentTrack
    
    def playMenu(self, startingTime = 0.0, musicFadeIn_ms = 2):
        pygame.mixer.music.load(self.__menu)
        pygame.mixer.music.play(-1, ) # -1 means infinite loop
        self.__currentTrack = "menu"
    
    def playMap1(self, startingTime = 0.0, musicFadeIn_ms = 2):
        pygame.mixer.music.load(self.__map1)
        pygame.mixer.music.play(-1)
        self.__currentTrack = "map1"
    
    def playMap2(self, startingTime = 0.0, musicFadeIn_ms = 2):
        pygame.mixer.music.load(self.__map2)
        pygame.mixer.music.play(-1)
        self.__currentTrack = "map2"
    
    def playMap3(self, startingTime = 0.0, musicFadeIn_ms = 2):
        pygame.mixer.music.load(self.__map3)
        pygame.mixer.music.play(-1)
        self.__currentTrack = "map3"
    
    def playMap4(self, startingTime = 0.0, musicFadeIn_ms = 2):
        pygame.mixer.music.load(self.__map4)
        pygame.mixer.music.play(-1)
        self.__currentTrack = "map4"
    
    def playMap5(self, startingTime = 5.0, musicFadeIn_ms = 2):
        pygame.mixer.music.load(self.__map5)
        pygame.mixer.music.play(-1)
        self.__currentTrack = "map5"
        
    def setMusicVol(self, volume):
        pygame.mixer.music.set_volume(volume) # 0.0 to 1.0
        
    def pauseMusic(self):
        pygame.mixer.music.pause()
    
    def unpauseMusic(self):
        pygame.mixer.music.unpause()
        
class SFX:
    def __init__(self):
        self.__jump = pygame.mixer.Sound("audios/jump.mp3")
        self.__land = pygame.mixer.Sound("audios/land.mp3")
        self.__walk = pygame.mixer.Sound("audios/walk.mp3")
        self.__collision = pygame.mixer.Sound("audios/collision.mp3")
        self.__mudCollide = pygame.mixer.Sound("audios/mudCollide1.mp3")
        self.__walkChannel = pygame.mixer.Channel(0)
        
    def playJump(self):
        self.__jump.play()
        
    def playLand(self):
        self.__land.play()
        
    def playWalk(self):
        if not self.__walkChannel.get_busy():
            self.__walkChannel.play(self.__walk)
        
    def playCollision(self):
        self.__collision.play()
        
    def playMudCollide(self):
        self.__mudCollide.play()
    
    
        
        
        
        
        
        