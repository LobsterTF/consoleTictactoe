# tictactoe
spaces = [" ", " ", " "," ", " ", " "," ", " ", " "]
spaceCoords = ["a1","b1","c1","a2","b2","c2","a3","b3","c3"]
playerX = True

def main():
    global playerX
    print(" ")
    printBoard()
    if (checkWin("x")):
        print("X player wins!")
        end = input()
    elif (checkWin("o")):
        print("O player wins!")    
        end = input()
    elif (not checkTie()):
        print("Game tie!")  
        end = input()
        
    else:
        if (playerX):
            print("Input play, player X (format is column then row (ex: a1))")
            play = input()
            player = "x"
            playerX = False
            
        else:
            print("Input play, player O (format is column then row (ex: a1))")
            play = input()
            player = "o"
            playerX = True
        makePlay(player, play)
        main()
    
def printBoard():
    print(spaces[0], " | ", spaces[1], " | ", spaces[2], "1")
    print("-------------")
    print(spaces[3], " | ", spaces[4], " | ", spaces[5], "2")
    print("-------------")    
    print(spaces[6], " | ", spaces[7], " | ", spaces[8], "3")
    print("a     b     c")    
    
def checkWin(player):
    for row in range(3):
        if (spaces[(row * 3)] == player and spaces[(row * 3) + 1] == player and spaces[(row * 3) + 2] == player):
            return True
    for col in range(3):
        if (spaces[(col)] == player and spaces[(col) + 3] == player and spaces[(col) + 6] == player):
            return True    
    if (spaces[0] == player and spaces[4] == player and spaces[8] == player):
        return True
    if (spaces[2] == player and spaces[4] == player and spaces[6] == player):
        return True    

def checkTie():
    for i in range(9):
        if (spaces[i] == " "):
            return True

def makePlay(player, space):
    for i in range(9):
        if (spaceCoords[i] == space):
            if (spaces[i] == " "):
                spaces[i] = player
    
main()
