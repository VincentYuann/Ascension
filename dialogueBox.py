import pygame
import time

class DialogueBox:
    def __init__(self, surface, text, font, width=600, height=150, padding=20, typingSpeed=10):
        self.__surface = surface
        self.__width = width
        self.__height = height
        self.__padding = padding
        self.__bgColor = (0, 0, 0, 180)  # semi-transparent black
        
        # the rectangle area where the dialogue box will be drawn
        self.__boxRect = pygame.Rect(
            (surface.get_width() - width) // 2,
            surface.get_height() - height - 400,
            width,
            height
        )
        
        self.__text = text # full text to display
        self.__font = font
        self.__textColor = (255, 255, 255)
        
        self.__charIndex = 0 # characters shown
        self.__typingSpeed = typingSpeed # milliseconds between every new character
        self.__lastUpdateTime = pygame.time.get_ticks() # time the last character updated
        self.__finished = False
    
    # wraps text into lines that fit within the box
    def wrapText(self, text):
        words = text.split()
        lines = []
        line = ""

        for word in words:
            testLine = f"{line} {word}".strip()
            
            # if the test line fits within the box width, continue adding to it
            if self.__font.size(testLine)[0] <= self.__width - 2 * self.__padding:
                line = testLine
            else:
                lines.append(line) # commit the current line
                line = word # start a new line with the current word
                
        if line:
            lines.append(line) # add the last line

        return lines
    
    # update text animation by revealing the next character based on the elapsed time and typing speed
    def update(self):
        if not self.__finished:
            now = pygame.time.get_ticks()
            if now - self.__lastUpdateTime > self.__typingSpeed:
                self.__charIndex += 1
                self.__lastUpdateTime = now
                
                # check if all characters have been shown
                if self.__charIndex >= len(self.__text):
                    self.__charIndex = len(self.__text)
                    self.__finished = True
                    
    # draws dialogue box and portion of text that has been revealed so far
    def draw(self):
        # create a transparent surface for background box
        s = pygame.Surface((self.__width, self.__height), pygame.SRCALPHA)
        s.fill(self.__bgColor)
        
        # draw background box
        self.__surface.blit(s, self.__boxRect.topleft)
        
        # get portion of text that should currently be shown
        visibleText = self.__text[:self.__charIndex]
        lines = self.wrapText(visibleText)
        
        # draw text
        y = self.__boxRect.top + self.__padding
        for line in lines:
            renderedText = self.__font.render(line, True, self.__textColor)
            self.__surface.blit(renderedText, (self.__boxRect.left + self.__padding, y))
            y += self.__font.get_height() + 5  # spacing between lines