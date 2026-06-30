#Following defines all the images as rect objects 
import pygame, sys
from PIL import Image
from PIL import ImageOps

pygame.init()
w, h = 1080, 720

DISPLAY=pygame.display.set_mode((w,h),0,32)



OFF_WHITE=(241,242,244)
BLACK=(0,0,0)
WHITE=(238,238,211)
GREEN=(117,150,86)

DISPLAY.fill(OFF_WHITE)



# input_image = Image.open("images/gray_dot.png")
# padded_dot = ImageOps.pad(input_image, (50,40))
# padded_dot.show()
# print(padded_dot)
gray_dot = pygame.image.load("images/gray_dot.png").convert_alpha()
GRAY_DOT = pygame.transform.scale(gray_dot, (80,70))



black_pawn0 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn0 = pygame.transform.scale(black_pawn0, (70, 70))
black_pawn1 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn1 = pygame.transform.scale(black_pawn1, (70, 70))
black_pawn2 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn2 = pygame.transform.scale(black_pawn2, (70, 70))
black_pawn3 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn3 = pygame.transform.scale(black_pawn3, (70, 70))
black_pawn4 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn4 = pygame.transform.scale(black_pawn4, (70, 70))
black_pawn5 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn5 = pygame.transform.scale(black_pawn5, (70, 70))
black_pawn6 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn6 = pygame.transform.scale(black_pawn6, (70, 70))
black_pawn7 = pygame.image.load("images/black_pawn.png").convert_alpha()
black_pawn7 = pygame.transform.scale(black_pawn7, (70, 70))
black_rook0 = pygame.image.load("images/black_rook.png").convert_alpha()
black_rook0 = pygame.transform.scale(black_rook0, (70, 70))
black_rook1 = pygame.image.load("images/black_rook.png").convert_alpha()
black_rook1 = pygame.transform.scale(black_rook1, (70, 70))
black_horse0 = pygame.image.load("images/black_horse.png").convert_alpha()
black_horse0 = pygame.transform.scale(black_horse0, (70, 70))
black_horse1 = pygame.image.load("images/black_horse.png").convert_alpha()
black_horse1 = pygame.transform.scale(black_horse1, (70, 70))
black_knight0 = pygame.image.load("images/black_knight.png").convert_alpha()
black_knight0 = pygame.transform.scale(black_knight0, (70, 70))
black_knight1 = pygame.image.load("images/black_knight.png").convert_alpha()
black_knight1 = pygame.transform.scale(black_knight1, (70, 70))
black_queen = pygame.image.load("images/black_queen.png").convert_alpha()
black_queen = pygame.transform.scale(black_queen, (70, 70))
black_king = pygame.image.load("images/black_king.png").convert_alpha()
black_king = pygame.transform.scale(black_king, (70, 70))

white_pawn0 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn0 = pygame.transform.scale(white_pawn0, (75, 75))
white_pawn1 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn1 = pygame.transform.scale(white_pawn1, (75, 75))
white_pawn2 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn2 = pygame.transform.scale(white_pawn2, (75, 75))
white_pawn3 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn3 = pygame.transform.scale(white_pawn3, (75, 75))
white_pawn4 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn4 = pygame.transform.scale(white_pawn4, (75, 75))
white_pawn5 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn5 = pygame.transform.scale(white_pawn5, (75, 75))
white_pawn6 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn6 = pygame.transform.scale(white_pawn6, (75, 75))
white_pawn7 = pygame.image.load("images/white_pawn.png").convert_alpha()
white_pawn7 = pygame.transform.scale(white_pawn7, (75, 75))
white_rook0 = pygame.image.load("images/white_rook.png").convert_alpha()
white_rook0 = pygame.transform.scale(white_rook0, (75, 75))
white_rook1 = pygame.image.load("images/white_rook.png").convert_alpha()
white_rook1 = pygame.transform.scale(white_rook1, (75, 75))
white_horse0 = pygame.image.load("images/white_horse.png").convert_alpha()
white_horse0 = pygame.transform.scale(white_horse0, (75, 75))
white_horse1 = pygame.image.load("images/white_horse.png").convert_alpha()
white_horse1 = pygame.transform.scale(white_horse1, (75, 75))
white_knight0 = pygame.image.load("images/white_knight.png").convert_alpha()
white_knight0 = pygame.transform.scale(white_knight0, (75, 75))
white_knight1 = pygame.image.load("images/white_knight.png").convert_alpha()
white_knight1 = pygame.transform.scale(white_knight1, (75, 75))
white_queen = pygame.image.load("images/white_queen.png").convert_alpha()
white_queen = pygame.transform.scale(white_queen, (75, 75))
white_king = pygame.image.load("images/white_king.png").convert_alpha()
white_king = pygame.transform.scale(white_king, (75, 75))




piecePos = {
    black_rook0 : ['br0',240,60],
    black_horse0 : ['bh0',315,60],
    black_knight0 : ['bkn0',390,60],
    black_queen : ['bq0',465,60],
    black_king : ['bkg0',540,60],
    black_knight1 : ['bk1',615,60],
    black_horse1 : ['bh1',690,60],
    black_rook1 : ['br1',765,60],
    black_pawn0 : ['bp0',240,135],
    black_pawn1 : ['bp1',315,135],
    black_pawn2 : ['bp2',390,135],
    black_pawn3 : ['bp3',465,135],
    black_pawn4 : ['bp4',540,135],
    black_pawn5 : ['bp5',615,135],
    black_pawn6 : ['bp6',690,135],
    black_pawn7 : ['bp7',765,135],

    white_rook0 : ['wr0',240,585],
    white_horse0 : ['wh0',315,585],
    white_knight0 : ['wk0',390,585],
    white_queen : ['wq0',465,585],
    white_king : ['wr0',540,585],
    white_knight1 : ['wk1',615,585],
    white_horse1 : ['wh1',690,585],
    white_rook1 : ['wr1',765,585],
    white_pawn0 : ['wp0',240,510],
    white_pawn1 : ['wp1',315,510],
    white_pawn2 : ['wp2',390,510],
    white_pawn3 : ['wp3',465,510],
    white_pawn4 : ['wp4',540,510],
    white_pawn5 : ['wp5',615,510],
    white_pawn6 : ['wp6',690,510],
    white_pawn7 : ['wp7',765,510]

}