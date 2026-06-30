import pygame, sys
from modules.logic_functions import spaceOccupied
from modules.logic_functions import playerTurn, calculatePlayableMoves
 
def movePiece(board, selected_piece_buffer, piecePos, move_set):
    for i in range(0,64):
        click = board[i].collidepoint(pygame.mouse.get_pos()) #checks entire board array to find which coordinate was clicked
        if click == 1 and len(selected_piece_buffer) != 0: #if selected buffer is not empty means some piece is stored
            if(spaceOccupied(board[i], piecePos) == False):
                if(board[i] in move_set):
                    selected_piece_buffer.append(board[i]) #adds 2 coordinates to the buffer at 0 and 1 index
                    if len(selected_piece_buffer) == 2:
                        print(selected_piece_buffer)
                        for piece in piecePos:
                            if(piecePos.get(piece)[3]) == selected_piece_buffer[0]:
                                piecePos.get(piece)[1] = selected_piece_buffer[1][0];
                                piecePos.get(piece)[2] = selected_piece_buffer[1][1];
                                piecePos.get(piece)[3] = selected_piece_buffer[1];
                                selected_piece_buffer.clear()
                                return 'complete'
                else:
                    print("can't move there")
                   

def selectNewPiece(piecePos, selected_piece_buffer, turn_counter):
    for piece in piecePos:
        click = piecePos.get(piece)[3].collidepoint(pygame.mouse.get_pos())
        if click == 1:
            if len(selected_piece_buffer) == 0: #if buffer is empty add the clicked piece to buffer
                if(piecePos.get(piece)[0][0:1] == playerTurn(turn_counter)):
                    move_set = calculatePlayableMoves(piecePos.get(piece))  #function call to check playable moves and display them
                    selected_piece_buffer.append(piecePos.get(piece)[3])
                    # print("SNP buffer", selected_piece_buffer)
                    return move_set
                else:
                    print("not your turn")
                    