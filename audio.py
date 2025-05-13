import pygame
pygame.mixer.init()

class Music:
    def __init__(self):
        # Load music (just one at a time)
        self.__menu = "audios/menu.mp3"
        self.__map1 = "audios/menu.mp3"
        self.__map2 = "audios/menu.mp3"
        self.__map3 = "audios/menu.mp3"
        self.__map4 = "audios/menu.mp3"
        self.__currentTrack = ""
        self.playMenu()
    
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
        
    def setMusicVol(self, volume):
        pygame.mixer.music.set_volume(volume) # 0.0 to 1.0
        
    def pauseMusic(self):
        pygame.mixer.music.pause()
    
    def unpauseMusic(self):
        pygame.mixer.music.unpause()