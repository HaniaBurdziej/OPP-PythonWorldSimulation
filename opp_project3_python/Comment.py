import pygame
import sys

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
BACKGROUND_COLOR = (255, 255, 255)
TEXT_COLOR = (0, 0, 0)
FONT_SIZE = 24

class Comment:
    def __init__(self):
        self.comment_count = 0
        self.comments = [None] * 100

    def __immortal(self, org):
        return f"COMMENTATOR: Human is immortal, so he survived collision with {self.__SayName(org)}"

    def __eaten(self, org1, org2):
        return f"COMMENTATOR: {self.__SayName(org1)} was eaten by {self.__SayName(org2)}"

    def __collision(self, type, org1, org2):
        if type == 1:
            return f"COMMENTATOR: {self.__SayName(org1)} reflected attack made by {self.__SayName(org2)}"
        else:
            return f"COMMENTATOR: {self.__SayName(org1)} escaped from attack made by {self.__SayName(org2)}"

    def __creation(self, org):
        return f"COMMENTATOR: {self.__SayName(org)} was created"

    def __killed(self, org1, org2):
        return f"COMMENTATOR: {self.__SayName(org1)} was killed by {self.__SayName(org2)}"

    def __birth(self, org):
        return f"COMMENTATOR: {self.__SayName(org)} was born"

    def ResetCommentCount(self):
        self.comment_count = 0

    def AddComment(self, type, org1, org2=None):
        if org2 is not None:
            self.comments[self.comment_count] = Comment.CommentEntry(type, org1, org2)
        else:
            self.comments[self.comment_count] = Comment.CommentEntry(type, org1)
        self.comment_count += 1

    def __SayName(self, symbol):
        names = {'@': "sheep", '#': "wolf", '!': "antelope", ']': "turtle", '&': "human",
                 '%': "fox", '.': "grass", '^': "sow thistle", '*': "guarana", 'B': "belladonna",
                 'S': "sosnowsky's hogweed", 'C': 'cyber sheep'}
        return names.get(symbol, "")

    def MakeComment(self, screen, boardSpace):
        font = pygame.font.Font(None, 20)
        y_offset = 80
        for i in range(self.comment_count):
            entry = self.comments[i]
            if entry.type == 0:
                comment_text = self.__eaten(entry.org1, entry.org2)
            elif entry.type in (1, 2):
                comment_text = self.__collision(entry.type, entry.org1, entry.org2)
            elif entry.type == 3:
                comment_text = self.__birth(entry.org1)
            elif entry.type == 4:
                comment_text = self.__killed(entry.org1, entry.org2)
            elif entry.type == 5:
                comment_text = self.__creation(entry.org1)
            elif entry.type == 6:
                comment_text = self.__immortal(entry.org1)
            
            text_surface = font.render(comment_text, True, TEXT_COLOR)
            screen.blit(text_surface, (boardSpace, y_offset))
            y_offset += FONT_SIZE + 5
        pygame.display.flip()

    class CommentEntry:
        def __init__(self, type, org1, org2=None):
            self.type = type
            self.org1 = org1
            self.org2 = org2