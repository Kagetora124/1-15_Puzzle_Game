from random import randint
print("Welcome!" + "\n" + "Let's play a game!")
Grids = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,0]]
#functions

#Prints grid
def GridPrinter():
    count = 0
    count1 = 0
    GridLine = ""
    while(count != 4):
        GridLine = ""
        count1 = 0
        while(count1 != 4):
            if(Grids[count][count1] != 0):
                GridLine += str(Grids[count][count1]) + "\t"
            else:
                GridLine += "\t"
            count1 += 1
        count += 1
        print(GridLine)

#Checks if player won
def HasPlayerWon():
    count = 0
    count1 = 0
    CorrectionNumber = 0
    GotItRytCheck = 0
    while(count < 4):
        count1 = 0
        while(count1 < 4):
            CorrectionNumber += 1
            if(Grids[count][count1] == CorrectionNumber):
                GotItRytCheck += 1
                count1 += 1
            else:
                count1 = 4
                count = 4
        count += 1
    if(GotItRytCheck >= 15):
        return(1)
    else:
        return(0)

#Finds the position of a value in array
def Finder(findingNumber):
    count = -1
    count1 = 0
    Found = bool = False
    while(count != 4 and Found != True):
        count += 1
        count1 = 0
        while(count1 != 4 and Found != True):
            if(Grids[count][count1] == findingNumber):
                Found = True
            else:
                count1 += 1
    if(Found == True):
        return(count,count1)
    else:
        return("","")

#Interchanges values
def InterChanger():
        Grids[ZeroPosP][ZeroPosC] = Grids[FirstNo][SecondNo]
        Grids[FirstNo][SecondNo] = 0

#Randomizer
Random1 = 0
ZeroPosP = 0
ZeroPosC = 0
temp = 0
count = 1000
while(count != 0):
    (ZeroPosP,ZeroPosC) = Finder(0)
    Random1 = randint(0,3)
    if(Random1 == 0):
        if(ZeroPosC - 1 != -1):
            FirstNo = ZeroPosP
            SecondNo = ZeroPosC - 1
            InterChanger()
            count -= 1
    elif(Random1 == 1):
        if(ZeroPosC + 1 != 4):
            FirstNo = ZeroPosP
            SecondNo = ZeroPosC + 1
            InterChanger()
            count -= 1
    elif(Random1 == 2):
        if(ZeroPosP - 1 != -1):
            FirstNo = ZeroPosP - 1
            SecondNo = ZeroPosC
            InterChanger()
            count -= 1
    elif(Random1 == 3):
        if(ZeroPosP + 1 != 4):
            FirstNo = ZeroPosP + 1
            SecondNo = ZeroPosC
            InterChanger()
            count -= 1

#Movement
GotItRyt = bool = False
FirstNo = 0
SecondNo = 0
ZeroPosP = 0
ZeroPosC = 0
HasPlayerOneI = 0
Chances = 0
while(GotItRyt != True):
    GridPrinter()
    m = input("Movement(a,s,w,d): ")
    (ZeroPosP,ZeroPosC) = Finder(0)
    if(m == "a"):
        if(ZeroPosC - 1 != -1):
            FirstNo = ZeroPosP
            SecondNo = ZeroPosC - 1
            InterChanger()
            Chances += 1
    elif(m == "d"):
        if(ZeroPosC + 1 != 4):
            FirstNo = ZeroPosP
            SecondNo = ZeroPosC + 1
            InterChanger()
            Chances += 1
    elif(m == "w"):
        if(ZeroPosP - 1 != -1):
            FirstNo = ZeroPosP - 1
            SecondNo = ZeroPosC
            InterChanger()
            Chances += 1
    elif(m == "s"):
        if(ZeroPosP + 1 != 4):
            FirstNo = ZeroPosP + 1
            SecondNo = ZeroPosC
            InterChanger()
            Chances += 1
    HasPlayerOneI = HasPlayerWon()
    if(HasPlayerOneI == 1):
        GotItRyt = True

print("You Won with " + str(Chances) + " moves!" + "\n" + "Thank You!")
