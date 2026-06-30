# list1 = []
# print(len(list1))

# def funcA(count):
#     print(count)

# def funcB():
#     global count
#     count+=1
#     return count

# def main():
#     global count
#     count = 0;
#     funcA(count)
#     funcB()
#     funcA(count)
#     funcB()
#     funcA(count)
#     funcB()
#     funcA(count)

# main()

import pygame , sys
from pygame.locals import*

class Board(pygame.sprite.Sprite):
    def __init__(self):
        self.surf1 = pygame.Surface((75,75))
        self.surf2 = pygame.Surface((75,75))
        self.surf1.fill((238,238,210))
        self.surf2.fill((118,150,86))

    def board(self):
        counter = 0
        
        for j in range(80 , 620 , 70):
            for i in range(175,700,150) :
                if counter == 0 and (j == 80 or j == 220 or j == 360 or j == 500 ):
                    win.blit(self.surf1 , (i , j))
                    win.blit(self.surf2 , (i+75 , j))
                    print("If cond1 i : ",i , " cond1 i+75 : ", i+75, j) 
                if counter == 1 and (j == 150 or j == 290 or j == 430 or j == 570):
                    win.blit(self.surf2 , (i , j))
                    win.blit(self.surf1 , (i+75 , j))
                    print("If cond2 i : ",i , " cond2 i+75 : ", i+75, j)
                    
            counter = 1 if counter == 0 else 0
pygame.init()
win = pygame.display.set_mode((1000 , 800))
s1 = Board()

while True:
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            s1.board()

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    pygame.display.flip()