import pygame, sys
turn_counter = 0
move_set = []

def spaceOccupied(temp_coordinate, piecePos):
    for piece in piecePos:
        if(temp_coordinate == piecePos.get(piece)[3]):
            return True
    return False

def incrementTurn(status):
    if status == 'complete':
        global turn_counter
        turn_counter+=1
        return turn_counter
    else:
        return turn_counter

def playerTurn(turn_counter):     
    if turn_counter % 2 == 0:
        return 'w'
    else:
        return 'b'

def clearMoveSet(status):
    if status == 'complete':
        global move_set
        move_set.clear()
    
def calculatePlayableMoves(pieceData):
    global move_set
    
    print(f'clicked: {pieceData}')
    match pieceData[0][0:2]:
        case 'wp':
            temp_loc = pieceData[3].copy()
            temp_loc[1] = temp_loc[1] - 75
            move_set.append(temp_loc)
            return move_set
        
        case 'bp':
            temp_loc = pieceData[3].copy()
            temp_loc[1] = temp_loc[1] + 75
            move_set.append(temp_loc)
            return move_set






        


        


