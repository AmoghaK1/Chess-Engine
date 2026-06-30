def board():
    w, h = 8, 8
    for x in range(w):
        for y in range(h):
            print('_', end="  ")
        print()

def main():
    board()

main()
