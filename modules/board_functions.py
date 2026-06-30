import pygame, sys

def createBoard(DISPLAY, WHITE, GREEN, board):
    #Creates board with white and green boxes and adds their coordinates to list called board. The coordinates are alternated in the list
    start1 = 315
    start2 = 240
    for i in range(60,660,75):
        start1, start2 = start2, start1
        for j in range(start1, 840, 150):
            pygame.draw.rect(DISPLAY,WHITE,(j,i,75,75))
            box = pygame.Rect((j,i,75,75))
            board.append(box)
        for k in range(start2,840,150):
            pygame.draw.rect(DISPLAY,GREEN,(k,i,75,75)) 
            box = pygame.Rect((k,i,75,75))
            board.append(box) 
    # print(board)

def updateBoard(DISPLAY, OFF_WHITE, WHITE, GREEN, BLACK, board, piecePos, selected_piece_buffer, move_set, GRAY_DOT):
    DISPLAY.fill(OFF_WHITE) 
    start1 = 315
    start2 = 240

    for i in range(60,660,75): #creates board with green white boxes
        start1, start2 = start2, start1
        for j in range(start1, 840, 150):
            pygame.draw.rect(DISPLAY,WHITE,(j,i,75,75))
            box = pygame.Rect((j,i,75,75))
            board.append(box)
        for k in range(start2,840,150):
            pygame.draw.rect(DISPLAY,GREEN,(k,i,75,75)) 
            box = pygame.Rect((k,i,75,75))
            board.append(box)
    
    for piece in piecePos: #displays / updates pieces
        DISPLAY.blit(piece, piecePos.get(piece)[1:3])  

    for idx in selected_piece_buffer: #adds border to selected piece
        pygame.draw.rect(DISPLAY, BLACK, idx, 3)
    
    for loc in move_set: #adds the gray dot to show playable moves
        
        DISPLAY.blit(GRAY_DOT, loc[0:2]) 

def drawPieces(piecePos, DISPLAY, Rect): #The following block of code displays all the pieces on the board 
    for piece in piecePos:
        DISPLAY.blit(piece, piecePos.get(piece)[1:3])
        rect = Rect((piecePos.get(piece)[1:3]),(75,75)) 
        piecePos.get(piece).append(rect)


