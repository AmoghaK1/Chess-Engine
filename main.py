import pygame, sys
from pygame.locals import *
from modules.board_functions import createBoard, updateBoard, drawPieces
from modules.piece_functions import movePiece, selectNewPiece
from modules.logic_functions import incrementTurn, clearMoveSet
from config.board_config import piecePos, DISPLAY, WHITE, GREEN, OFF_WHITE, BLACK, GRAY_DOT

def main():
    board = []
    selected_piece_buffer = []
    global turn_counter 
    turn_counter = 0
    move_set = []
    
    createBoard(DISPLAY, WHITE, GREEN, board)
    drawPieces(piecePos, DISPLAY, Rect)
    
    while True:
        #main game loop
        for event in pygame.event.get():
                             
            #the following if block is to select a piece
            if event.type == pygame.MOUSEBUTTONDOWN:
                move_set = selectNewPiece(piecePos, selected_piece_buffer, turn_counter)
                if move_set != None:
                    temp_set = move_set
                else:
                    move_set = temp_set

            #below if block works after a piece is clicked to move the piece 
            if event.type == pygame.MOUSEBUTTONDOWN:
                status = movePiece(board, selected_piece_buffer, piecePos, move_set) 
                turn_counter = incrementTurn(status)
                clearMoveSet(status)
                                        
            if event.type==QUIT:
                pygame.quit()
                sys.exit()

        #the below block of code updates the entire screen isntantly after every update
        updateBoard(DISPLAY, OFF_WHITE, WHITE, GREEN, BLACK, board, piecePos, selected_piece_buffer, move_set, GRAY_DOT)
        
        pygame.display.update()

main()